import csv
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from collections import Counter, defaultdict
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from html import unescape
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parents[2]
BACKLOG = Path("docs/product/backlog.csv")
EPICS = Path("_bmad-output/planning-artifacts/epics.md")
SPRINT_PLAN = Path("docs/product/sprint-plan.md")
STORIES = Path("_bmad-output/implementation-artifacts")
GUIDE = Path("docs/team/ekip-rehberi")
GATE = "1-15-verification-gate"
DOCS_ONLY = {"16-1-compliance-register", "16-15-gdpr-records-dpa"}
KNOWN_DUPLICATES = {
    "12.13": {"12-13-contact-detail-filter", "12-13-dispute-grade-fix"},
    "14.26": {"14-26-admin-roles", "14-26-hide-listing"},
}


@dataclass(frozen=True)
class Story:
    sprint: Optional[int]
    dependencies: frozenset[str]
    criteria: tuple[str, ...] = ()


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def story_number(key):
    return ".".join(key.split("-", 2)[:2])


def capture(pattern, text, source):
    match = re.search(pattern, text, re.MULTILINE)
    if match is None:
        raise AssertionError(f"{source}: expected {pattern}")
    return match[1]


def sprint_number(value):
    return None if value.strip().lower() in ("", "—", "phase 2") else int(value)


def dependencies(value):
    if value.strip() in ("", "—", "None"):
        return frozenset()
    return frozenset(re.split(r"[,\s]+", value.strip()))


def criteria(items):
    result = []
    for item in items:
        item = " ".join(item.split())
        # A crossed-out criterion retained in a story is a historical note.
        if re.fullmatch(r"~~.+?~~(?: Moved to story .+)?", item):
            continue
        item = re.sub(r" \(moved from story \d+\.\d+, see issue #\d+\)$", "", item)
        result.append(re.sub(r"`([^`]+)`", r"\1", item))
    return tuple(result)


def numbered_criteria(text):
    return criteria(re.split(r"(?m)^\d+\.[ \t]+", text)[1:])


def markdown_rows(text, first_column):
    def cells(line):
        return [cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", line[1:-1])]

    lines = iter(text.splitlines())
    for line in lines:
        line = line.strip()
        if line.startswith("|") and line.endswith("|") and cells(line)[0] == first_column:
            headers = cells(line)
            break
    else:
        raise AssertionError(f"Missing Markdown table starting with {first_column!r}")
    next(lines)  # The header separator.
    for line in lines:
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|")):
            break
        values = cells(line)
        if len(values) != len(headers):
            raise AssertionError(f"Expected columns {headers}, got {values}")
        yield dict(zip(headers, values))


def sprint_plan_stories(text):
    sections = re.split(r"(?m)^## (.+)\n", text)
    for heading, section in zip(sections[1::2], sections[2::2]):
        match = re.fullmatch(r"Sprint (\d+)", heading)
        if match is None and not heading.startswith("After the MVP"):
            continue
        sprint = int(match[1]) if match else None
        for row in markdown_rows(section, "Story"):
            yield row["Story"].strip("`"), Story(sprint, dependencies(row.get("Depends on", "")))


def epics_stories(text):
    for block in re.split(r"(?m)^### Story ", text)[1:]:
        metadata = re.search(r"(?m)^_Key: `([^`]+)`(.*)_$", block)
        if metadata is None:
            raise AssertionError(f"{EPICS}: no key metadata for {block.splitlines()[0]}")
        key = metadata[1]
        fields = dict(field.split(": ", 1) for field in metadata[2].split(" · ")[1:])
        if not block.startswith(story_number(key) + ":"):
            raise AssertionError(f"{EPICS}: heading number does not match {key}")
        acceptance = capture(r"\*\*Acceptance Criteria:\*\*([\s\S]*)", block[:metadata.start()], key)
        yield key, Story(sprint_number(fields.get("Sprint", "")), dependencies(fields.get("Depends on", "")),
                         numbered_criteria(acceptance))


def counts_in_guide(text):
    counts = {}
    for entry in text.split("·"):
        match = re.fullmatch(r"Sprint (\d+)(?:\s*[-–—]\s*(\d+))?\s*:\s*(\d+)(?:['’]\w+)?",
                             entry.strip())
        if match is None:
            raise AssertionError(f"Invalid sprint count in team guide: {entry!r}")
        first, last, count = match.groups()
        for sprint in range(int(first), int(last or first) + 1):
            if sprint in counts:
                raise AssertionError(f"Sprint {sprint} is listed twice in the team guide")
            counts[sprint] = int(count)
    return counts


class SprintPlanTests(unittest.TestCase):
    maxDiff = None

    @classmethod
    def setUpClass(cls):
        cls.backlog = {}
        cls.keys_by_number = defaultdict(set)
        cls.priorities = Counter()
        with (ROOT / BACKLOG).open(encoding="utf-8", newline="") as file:
            for row in csv.DictReader(file):
                key = row["key"]
                number = story_number(key)
                if key in cls.backlog or not row["title"].startswith(f"[{number}] "):
                    raise AssertionError(f"{BACKLOG}: duplicate key or mismatched story number for {key}")
                cls.backlog[key] = Story(sprint_number(row["sprint"]), dependencies(row["depends_on"]),
                                         criteria(row["acceptance_criteria"].split(" | ")))
                cls.keys_by_number[number].add(key)
                cls.priorities[row["priority"]] += 1
        cls.sprint_counts = Counter(story.sprint for story in cls.backlog.values() if story.sprint is not None)

    def assert_matches_backlog(self, stories, source, *, compare_criteria):
        actual = {}
        for key, story in stories:
            self.assertNotIn(key, actual, f"{source}: duplicate story key {key}")
            actual[key] = story
        self.assertSetEqual(set(actual), set(self.backlog), str(source))
        for key, story in actual.items():
            with self.subTest(source=str(source), story=key):
                expected = self.backlog[key]
                self.assertEqual(story.sprint, expected.sprint, "Sprint differs from backlog")
                if compare_criteria or story.sprint is not None:
                    self.assertEqual(story.dependencies, expected.dependencies, "Dependencies differ from backlog")
                if compare_criteria:
                    self.assertEqual(story.criteria, expected.criteria, "Acceptance criteria differ from backlog")

    def test_epics_match_backlog(self):
        self.assert_matches_backlog(epics_stories(read(EPICS)), EPICS, compare_criteria=True)

    def test_sprint_plan_matches_backlog(self):
        self.assert_matches_backlog(sprint_plan_stories(read(SPRINT_PLAN)), SPRINT_PLAN, compare_criteria=False)

    def test_gate_has_a_story_file(self):
        self.assertTrue((ROOT / STORIES / f"{GATE}.md").is_file(), f"Missing implementation story {GATE}")

    def test_story_files_match_backlog_and_have_unique_issues(self):
        issues = {}
        for path in sorted((ROOT / STORIES).glob("[0-9]*-[0-9]*-*.md")):
            key = path.stem
            with self.subTest(story=key):
                self.assertIn(key, self.backlog)
                text = read(path)
                heading_number = capture(r"^# Story (\d+\.\d+):", text, path.name)
                self.assertEqual(heading_number, story_number(key))
                metadata = capture(r"^GitHub issue: (.+)$", text, path.name)
                issue = int(capture(r"^#([1-9]\d*)(?=\s|$)", metadata, path.name))
                self.assertNotIn(issue, issues, f"GitHub issue #{issue} also belongs to {issues.get(issue)}")
                issues[issue] = key
                sprint = capture(r"· Sprint: ([^·]+)", metadata, path.name)
                depends = capture(r"^### Depends on[ \t]*\n([\s\S]*?)(?=^#{1,3} |\Z)", text, path.name)
                numbers = []
                for line in depends.splitlines():
                    if line.strip() and line.strip() != "- None":
                        number = capture(r"^\s*-\s+(\d+\.\d+)\b", line, path.name)
                        if match := re.search(r"`(\d+-\d+-[^`]+)`", line):
                            self.assertIn(match[1], self.keys_by_number.get(number, set()), line)
                        numbers.append(number)
                acceptance = capture(r"^## Acceptance Criteria[ \t]*\n([\s\S]*?)(?=^#{1,2} |\Z)", text, path.name)
                expected = self.backlog[key]
                self.assertEqual(sprint_number(sprint), expected.sprint, "Sprint differs from backlog")
                self.assertEqual(frozenset(numbers), expected.dependencies, "Dependencies differ from backlog")
                self.assertEqual(numbered_criteria(acceptance), expected.criteria, "Acceptance criteria differ from backlog")

    def test_only_known_story_numbers_are_duplicated(self):
        for number, keys in self.keys_by_number.items():
            if len(keys) > 1:
                with self.subTest(number=number):
                    self.assertSetEqual(keys, KNOWN_DUPLICATES.get(number, set()), "Unexpected duplicate story number")

    def test_dependencies_exist_and_are_planned_no_later(self):
        for key, story in self.backlog.items():
            for number in sorted(story.dependencies):
                with self.subTest(story=key, dependency=number):
                    self.assertIn(number, self.keys_by_number, "Prerequisite is missing from backlog")
                    if story.sprint is not None:
                        for prerequisite in sorted(self.keys_by_number[number]):
                            sprint = self.backlog[prerequisite].sprint
                            self.assertIsNotNone(sprint, f"Prerequisite {prerequisite} has no sprint")
                            self.assertLessEqual(sprint, story.sprint, f"Prerequisite {prerequisite} is planned later")

    def dependency_order(self):
        # Keep both candidates of an ambiguous number so neither can hide a cycle.
        graph = {
            key: {candidate for number in story.dependencies for candidate in self.keys_by_number.get(number, ())}
            for key, story in self.backlog.items()
        }
        return tuple(TopologicalSorter(graph).static_order())

    def test_dependencies_have_no_cycles(self):
        try:
            self.dependency_order()
        except CycleError as error:
            self.fail("Dependency cycle: " + " -> ".join(error.args[1]))

    def test_code_stories_cannot_run_before_the_verification_gate(self):
        self.assertIn(GATE, self.backlog)
        gate_sprint = self.backlog[GATE].sprint
        self.assertIsNotNone(gate_sprint, "The verification gate must be planned")
        after_gate = {GATE}
        for key in self.dependency_order():
            story = self.backlog[key]
            for number in story.dependencies:
                candidates = self.keys_by_number.get(number)
                if candidates and candidates <= after_gate:
                    after_gate.add(key)
                    break
        blockers = defaultdict(list)
        for key, story in self.backlog.items():
            if key.startswith("1-") or key in DOCS_ONLY or story.sprint is None:
                continue
            if story.sprint <= gate_sprint and key not in after_gate:
                blockers[story.sprint].append(key)
        details = "\n".join(f"Sprint {sprint}: {', '.join(keys)}" for sprint, keys in sorted(blockers.items()))
        if blockers:
            self.fail(f"Stories need a dependency on {GATE} (sprint {gate_sprint}):\n{details}")

    def test_sprint_plan_counts_match_backlog(self):
        summary = read(SPRINT_PLAN).split("\n## ", 1)[0]
        counts = {}
        for row in markdown_rows(summary, "Sprint"):
            sprint = int(row["Sprint"])
            self.assertNotIn(sprint, counts, "Duplicate sprint in summary table")
            counts[sprint] = int(row["Stories"])
        self.assertEqual(counts, self.sprint_counts)
        self.assertEqual(int(capture(r"\bMVP: (\d+) stories", summary, SPRINT_PLAN)), self.priorities["M"])
        self.assertEqual(int(capture(r"\bAfter the MVP: (\d+) stories", summary, SPRINT_PLAN)),
                         len(self.backlog) - self.priorities["M"])
        for sprint, count in re.findall(r"sprint (\d+) is (\d+)\b", summary, re.IGNORECASE):
            self.assertEqual(int(count), self.sprint_counts[int(sprint)], f"Sprint {sprint} in the assumptions")

    def test_team_guide_counts_match_backlog(self):
        expected_totals = {
            "Toplam story (task)": len(self.backlog),
            "MVP story": self.priorities["M"],
            "MVP sonrası story": len(self.backlog) - self.priorities["M"],
            "Sprint": len(self.sprint_counts),
        }
        for extension in (".md", ".html"):
            with self.subTest(guide=extension):
                text = read(GUIDE.with_suffix(extension))
                if extension == ".md":
                    counts = {row["Ne"]: row["Sayı"] for row in markdown_rows(text, "Ne")}
                else:
                    table = capture(r"(<table\b[\s\S]*?</table>)", text, GUIDE.with_suffix(extension))
                    counts = {unescape(key): unescape(re.sub(r"<[^>]+>", "", value))
                              for key, value in re.findall(r"<tr>\s*<td>([^<]+)</td>\s*<td>([\s\S]*?)</td>\s*</tr>", table)}
                    text = unescape(re.sub(r"<[^>]+>", "", text))
                for label, expected in expected_totals.items():
                    self.assertIn(label, counts)
                    self.assertEqual(int(capture(r"^\**(\d+)", counts[label], label)), expected, label)
                self.assertIn("Sprint başına story", counts)
                self.assertEqual(counts_in_guide(counts["Sprint başına story"]), self.sprint_counts)
                for sprint, count in re.findall(r"Sprint (\d+)['’]\w+ (\d+) story['’]si\b", text):
                    self.assertEqual(int(count), self.sprint_counts[int(sprint)], f"Sprint {sprint} in the issue example")


class VerificationGateTests(unittest.TestCase):
    def test_production_change_requires_all_four_checks(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            env = {
                "PATH": os.environ.get("PATH", os.defpath),
                "LC_ALL": "C",
                "GIT_ALLOW_PROTOCOL": "file",
                "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_TERMINAL_PROMPT": "0",
            }

            def run(*command):
                return subprocess.run(command, cwd=repo, env=env, stdout=subprocess.PIPE,
                                      stderr=subprocess.STDOUT, encoding="utf-8", timeout=20)

            def git(*args):
                result = run("git", *args)
                self.assertEqual(result.returncode, 0, result.stdout)
                return result.stdout.strip()

            def write(path, content):
                target = repo / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")

            commands = {"LINT_CMD": "Lint", "TYPECHECK_CMD": "Type-check", "UNIT_CMD": "Unit tests",
                        "E2E_CMD": "Browser tests"}

            def configure_checks(empty=None):
                settings = [f'{name}="{"" if name == empty else "true"}"' for name in commands]
                settings += ['VIEWPORTS="xs:360x780"', "CODE_PATHS='^src/'", "TEST_PATHS='^tests/'"]
                write("scripts/checks.env", "\n".join(settings) + "\n")

            git("init", "-q", "--template=", "-b", "main")
            git("config", "user.name", "Process Test")
            git("config", "user.email", "process-test@example.invalid")
            (repo / "scripts").mkdir()
            for script in ("verify-story.sh", "test-lock.sh"):
                shutil.copy2(ROOT / "scripts" / script, repo / "scripts" / script)
            configure_checks()
            git("add", "--all")
            baseline = git("commit-tree", git("write-tree"), "-m", "Temporary baseline")
            git("update-ref", "refs/heads/main", baseline)
            git("remote", "add", "origin", ".")
            git("fetch", "-q", "origin", "main")

            slug = "2-999-gate-fixture"
            branch = f"story/{slug}"
            git("checkout", "-q", "-b", branch)
            write(STORIES / f"{slug}.md", "# Fixture story\n\n## Kickoff\n\nGate fixture.\n")
            write("_bmad-output/test-evidence/" + slug + "/report.md",
                  "Tester: codex\nImplementer: claude-code\nUI: no\nResult: PASS\n")
            write("tests/test_fixture.py", "# Fixture test\n")
            locked = run("/bin/bash", "scripts/test-lock.sh", "lock")
            self.assertEqual(locked.returncode, 0, locked.stdout)
            write("src/fixture.txt", "Production change\n")

            stamp = repo / ".git/boekkring-verified"
            verify = ("/bin/bash", "scripts/verify-story.sh", "--tester", "codex")
            for command, label in commands.items():
                with self.subTest(empty_check=command):
                    configure_checks(empty=command)
                    result = run(*verify)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertRegex(result.stdout, re.escape(label) + r"[^\n]*command is not configured")
                    self.assertFalse(stamp.exists(), "Rejection must not leave verification evidence")

            configure_checks()
            result = run(*verify)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("Evidence report: PASS by codex", result.stdout)
            self.assertIn("src/fixture.txt", git("diff", "--cached", "--name-only").splitlines())
            verified = dict(line.split("=", 1) for line in stamp.read_text(encoding="utf-8").splitlines())
            self.assertEqual(verified["tree"], git("write-tree"))
            self.assertEqual(verified["branch"], branch)
