import os
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = Path("_bmad-output/implementation-artifacts")
SLUG = "1-99-peer-approval"
BRANCH = f"story/{SLUG}"
AUTHOR = "fixture-author"
STORY = ARTIFACTS / f"{SLUG}.md"
OTHER_STORY = ARTIFACTS / "1-98-other-story.md"
SPRINT_STATUS = ARTIFACTS / "sprint-status.yaml"
REPORT = Path("_bmad-output/test-evidence") / SLUG / "report.md"
STAMP = Path(".git/boekkring-verified")
KICKOFF = "## Kickoff\n\nGoal and acceptance criteria.\n"
NO_KICKOFF = "## Summary\n\nThe heading would be `## Kickoff`.\n\n### Kickoff\n"
WRONG_KICKOFF = KICKOFF.replace("## Kickoff", "## Kickoffness")
PASS_REPORT = "Result: PASS\nTester: codex\nImplementer: claude-code\nUI: no\n"
SIGN_OFF = "Understanding confirmed by PO/TL"
LEGACY_APPROVAL = f"- [x] {SIGN_OFF}: @fixture-peer, 2026-12-29, https://example.invalid/comment\n"
SIGN_OFF_CASES = {
    "absent": "",
    "unticked": LEGACY_APPROVAL.replace("[x]", "[ ]"),
    "ticked by the author": LEGACY_APPROVAL.replace("fixture-peer", AUTHOR.upper()),
    "ticked by a teammate": LEGACY_APPROVAL,
}

# Only allow local Git transport and ignore both system and personal configuration.
OFFLINE_GIT = {
    "PATH": os.environ.get("PATH", os.defpath),
    "LC_ALL": "C",
    "GIT_ALLOW_PROTOCOL": "file",
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_OPTIONAL_LOCKS": "0",
    "GIT_TERMINAL_PROMPT": "0",
}


def run(command, cwd, env=OFFLINE_GIT):
    return subprocess.run(command, cwd=cwd, env=env, capture_output=True, timeout=20)


def output(result):
    return (result.stdout + result.stderr).decode("utf-8", errors="replace")


def process_steps(workflow):
    # Read the block-style steps used by this workflow without a YAML dependency.
    process = re.search(r"(?ms)^  process:[^\n]*\n(.*?)(?=^  [\w-]+:|\Z)", workflow)
    if process is None:
        raise AssertionError("ci.yml has no process job")
    for step in re.split(r"(?m)^      - ", process[1])[1:]:
        shell = re.search(r"(?m)^        run:[ \t]*(.*)\n((?: {10}[^\n]*\n|\n)*)", step)
        if shell is None:
            continue
        command = textwrap.dedent(shell[2]) if shell[1].strip().startswith("|") else shell[1]
        env = re.search(r"(?m)^        env:[ \t]*\n((?: {10}[^\n]*\n)*)", step)
        variables = dict(re.findall(r"(?m)^ {10}(\w+):[ \t]*(.+)$", env[1])) if env else {}
        yield command, variables


class TemporaryRepoTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        directory = Path(temp.name)
        self.repo = directory / "checkout"
        self.repo.mkdir()
        self.env = {
            **OFFLINE_GIT,
            "GIT_CONFIG_COUNT": "2",
            "GIT_CONFIG_KEY_0": "user.name",
            "GIT_CONFIG_VALUE_0": AUTHOR,
            "GIT_CONFIG_KEY_1": "user.email",
            "GIT_CONFIG_VALUE_1": "fixture@example.invalid",
        }

        origin = directory / "origin.git"
        self.git("init", "-q", "--bare", "--template=", str(origin))
        self.git("init", "-q", "--template=", "-b", "main")
        self.git("remote", "add", "origin", str(origin))
        (self.repo / "scripts").mkdir()
        for script in ("verify-story.sh", "test-lock.sh", "check_ai_roles.py"):
            shutil.copy2(ROOT / "scripts" / script, self.repo / "scripts" / script)
        # Use the real gates with a sprint-0 config that runs no project commands.
        self.write("scripts/checks.env", textwrap.dedent("""\
            LINT_CMD=""
            TYPECHECK_CMD=""
            UNIT_CMD=""
            E2E_CMD=""
            VIEWPORTS="xs:360x780"
            CODE_PATHS='^src/'
            TEST_PATHS='^tests/'
            """))
        self.write(STORY, "# Fixture story\n\n" + KICKOFF + LEGACY_APPROVAL)
        self.write(OTHER_STORY, "# Another story\n")
        self.write(SPRINT_STATUS, "development_status: {}\n")
        self.commit_fixture(initial=True)
        self.git("push", "-q", "origin", "main")
        self.git("checkout", "-q", "-b", BRANCH)

    def git(self, *args):
        result = run(["git", *args], self.repo, self.env)
        self.assertEqual(result.returncode, 0, output(result))
        return result.stdout.decode("utf-8").strip()

    def write(self, path, content):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def commit_fixture(self, *, initial=False, trailers=False, verified=True):
        self.git("add", "-A")
        tree = self.git("write-tree")
        message = "Fixture change"
        if trailers:
            stamp = tree if verified else "0" * len(tree)
            message += f"\n\nAI-Impl: claude-code\nAI-Test: codex\nVerified-Tree: {stamp}"
        parents = [] if initial else ["-p", self.git("rev-parse", "HEAD")]
        commit = self.git("commit-tree", tree, *parents, "-m", message)
        self.git("update-ref", "HEAD", commit)

    def assert_rejected(self, result, reason):
        self.assertNotEqual(result.returncode, 0, output(result))
        self.assertRegex(output(result), reason)


class LocalVerificationTests(TemporaryRepoTests):
    def verify(self):
        return run(["/bin/bash", "scripts/verify-story.sh", "--tester", "codex"], self.repo, self.env)

    def assert_verified(self, result):
        self.assertEqual(result.returncode, 0, output(result))
        stamp = dict(line.split("=", 1) for line in (self.repo / STAMP).read_text().splitlines())
        self.assertEqual(stamp["tree"], self.git("write-tree"))
        self.assertEqual(stamp["tester"], "codex")
        self.assertEqual(stamp["implementer"], "claude-code")

    def test_kickoff_passes_regardless_of_legacy_sign_off(self):
        self.write(REPORT, PASS_REPORT)
        for case, sign_off in SIGN_OFF_CASES.items():
            with self.subTest(sign_off=case):
                self.write(STORY, KICKOFF + sign_off)
                self.assert_verified(self.verify())

    def test_missing_kickoff_heading_fails_even_with_legacy_sign_off(self):
        self.write(STORY, NO_KICKOFF + LEGACY_APPROVAL)
        self.write(REPORT, PASS_REPORT)
        self.assert_rejected(self.verify(), r"(?i)kickoff")

    def test_kickoff_prefix_is_not_a_valid_heading(self):
        self.write(STORY, WRONG_KICKOFF)
        self.write(REPORT, PASS_REPORT)
        self.assert_rejected(self.verify(), r"(?i)##\s+kickoff")

    def test_missing_story_file_fails(self):
        (self.repo / STORY).unlink()
        self.write(REPORT, PASS_REPORT)
        self.assert_rejected(self.verify(), r"(?i)story file")

    def test_evidence_requirements_are_enforced(self):
        self.write(STORY, KICKOFF + LEGACY_APPROVAL)
        cases = (
            ("same tool", PASS_REPORT.replace("claude-code", "codex"), r"(?i)same tool|different tool"),
            ("failed result", PASS_REPORT.replace("PASS", "FAIL"), r"Result:\s*PASS"),
            ("tester mismatch", PASS_REPORT.replace("Tester: codex", "Tester: cursor"), r"Tester:\s*codex"),
            ("missing report", None, r"(?i)missing.*report\.md|report\.md.*(?:missing|not found)"),
        )
        for case, report, reason in cases:
            with self.subTest(evidence=case):
                if report is None:
                    (self.repo / REPORT).unlink()
                else:
                    self.write(REPORT, report)
                self.assert_rejected(self.verify(), reason)
                self.assertFalse((self.repo / STAMP).exists())

    def test_production_change_requires_intact_test_lock(self):
        self.write(STORY, KICKOFF + LEGACY_APPROVAL)
        self.write(REPORT, PASS_REPORT)
        self.write("src/fixture.py", "VALUE = 1\n")
        test = "tests/test_fixture.py"
        self.write(test, "# Original acceptance test\n")
        self.assert_rejected(self.verify(), r"(?i)no test lock")
        lock = run(["/bin/bash", "scripts/test-lock.sh", "lock"], self.repo, self.env)
        self.assertEqual(lock.returncode, 0, output(lock))
        self.assert_verified(self.verify())
        self.write(test, "# Modified after the lock\n")
        self.assert_rejected(self.verify(), r"(?i)test files changed")

    def test_main_is_refused(self):
        self.git("checkout", "-q", "main")
        self.assert_rejected(self.verify(), r"(?i)branch.*main|main.*branch")


class WorkflowTests(TemporaryRepoTests):
    @classmethod
    def setUpClass(cls):
        cls.workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        cls.steps = list(process_steps(cls.workflow))

    def run_step(self, selects, *, branch=BRANCH):
        matches = [(shell, env) for shell, env in self.steps if selects(shell)]
        self.assertEqual(len(matches), 1, "Expected one matching run step in the process job")
        command, variables = matches[0]
        context = {
            "github.head_ref": branch,
            "github.base_ref": "main",
            "github.event.pull_request.head.ref": branch,
            "github.event.pull_request.base.ref": "main",
            "github.event.pull_request.user.login": AUTHOR,
        }

        def substitute(value):
            return re.sub(r"\$\{\{\s*([^}]+?)\s*\}\}", lambda match: context[match[1]], value)

        env = {**self.env, "GITHUB_HEAD_REF": branch, "GITHUB_BASE_REF": "main"}
        env.update({key: substitute(value.strip("\"'")) for key, value in variables.items()})
        return run(["/bin/bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", substitute(command)], self.repo, env)

    def story_step(self, *, branch=BRANCH):
        return self.run_step(lambda shell: "story/" in shell and "implementation-artifacts" in shell, branch=branch)

    def test_kickoff_passes_without_a_valid_legacy_approval(self):
        for case in ("absent", "unticked", "ticked by the author"):
            with self.subTest(sign_off=case):
                self.write(STORY, KICKOFF + SIGN_OFF_CASES[case])
                self.commit_fixture()
                result = self.story_step()
                self.assertEqual(result.returncode, 0, output(result))

    def test_story_step_requires_kickoff_heading(self):
        self.write(STORY, NO_KICKOFF)
        self.commit_fixture()
        self.assert_rejected(
            self.story_step(), r"(?i)##\s+kickoff|kickoff.{0,30}(?:heading|section)"
            r"|(?:heading|section).{0,30}kickoff|(?:missing|no)\s+(?:(?:a|the)\s+)?kickoff",
        )

    def test_story_step_rejects_a_heading_starting_with_kickoff(self):
        self.write(STORY, WRONG_KICKOFF)
        self.commit_fixture()
        self.assert_rejected(self.story_step(), r"(?i)##\s+kickoff")

    def test_story_step_requires_a_change_to_its_story(self):
        self.write("README.md", "An unrelated change.\n")
        self.commit_fixture()
        self.assert_rejected(self.story_step(), r"(?i)story file")

    def test_story_step_rejects_changes_to_another_story_too(self):
        self.write(STORY, KICKOFF + LEGACY_APPROVAL)
        self.write(OTHER_STORY, KICKOFF)
        self.commit_fixture()
        self.assert_rejected(self.story_step(), re.escape(OTHER_STORY.name))

    def test_story_step_skips_non_story_branches(self):
        result = self.story_step(branch="process/peer-approval")
        self.assertEqual(result.returncode, 0, output(result))

    def test_sprint_status_protection_remains_in_ci(self):
        self.write(SPRINT_STATUS, "development_status: {fixture: review}\n")
        self.commit_fixture()
        result = self.run_step(lambda shell: "sprint-status.yaml" in shell)
        self.assert_rejected(result, r"sprint-status\.yaml")

    def test_ci_checks_verified_tree_trailers(self):
        self.write(REPORT, PASS_REPORT)
        self.commit_fixture(trailers=True)
        result = self.run_step(lambda shell: "check_ai_roles.py" in shell)
        self.assertEqual(result.returncode, 0, output(result))
        self.write(STORY, KICKOFF)
        self.commit_fixture(trailers=True, verified=False)
        self.assert_rejected(self.run_step(lambda shell: "check_ai_roles.py" in shell), r"Verified-Tree")


class RepositoryPolicyTests(unittest.TestCase):
    def test_required_check_names(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        names = {name.strip("\"'") for name in re.findall(r"(?m)^    name:[ \t]*(.+?)\s*$", workflow)}
        self.assertTrue({"Process checks", "Build and test"} <= names, names)

    def test_guides_and_start_instructions_drop_the_old_gate(self):
        paths = (
            "scripts/start-story.sh", "AGENTS.md", "CONTRIBUTING.md",
            ".github/pull_request_template.md", "docs/team/story-kickoff-template.md",
            "docs/team/roller-ve-gorevler.md", "docs/team/bmad-rehberi.md",
            "docs/team/ekip-rehberi.md", "docs/team/ekip-rehberi.html",
            "docs/architecture/flows.md", "_bmad/custom/bmad-build.toml",
        )
        po_tl = r"\bpo\s*/\s*tl\b"
        old_gate = re.compile(
            rf"\bwait\b.{{0,25}}\b(?:until|for)\b.{{0,50}}{po_tl}"
            rf"|\bno code until\b.{{0,60}}{po_tl}\s+(?:repl\w*|confirm\w*|approv\w*)"
            rf"|\bneeds?\s+{po_tl}\s+sign[- ]off"
            rf"|\bkickoff\s+confirm\w*\s+by\s+(?:the\s+)?{po_tl}"
            rf"|{po_tl}\s+(?:confirmed\s*\?|onay\w*\s+bekle\w*)"
            r"|\bonay\s+gelmeden\s+kod\s+yazılmaz\b"
            r"|\bkickoff\s+onay\w*\s+(?:bekle\w*|kontrol\s+eder)\b"
            r"|\bdo not start before\b.{0,60}\bkickoff\s+sign[- ]off",
            re.IGNORECASE,
        )
        for path in paths:
            with self.subTest(path=path):
                body = (ROOT / path).read_text(encoding="utf-8")
                if path.endswith(".html"):
                    body = unescape(re.sub(r"<[^>]*>", " ", body))
                normalized = " ".join(body.split())
                self.assertFalse(SIGN_OFF.casefold() in normalized.casefold(),
                                 f"{path} still includes the legacy sign-off line")
                obsolete = old_gate.search(normalized)
                if obsolete:
                    self.fail(f"{path} still describes a kickoff gate: {obsolete[0]!r}")

    def test_core_guides_require_a_peer_approval(self):
        approval = r"\b(?:approv\w*|onay\w*|sign[- ]off)\b"
        non_author = (
            r"\b(?:not|other than|except)\s+(?:the\s+)?(?:pr\s+)?author\b"
            r"|\b(?:non[- ]author|someone else|another teammate|another team member|did not author)\b"
            r"|\b(?:yazan|yazar\w*|sahib\w*|açan\w*)\s+(?:dışında|olmayan)\b"
        )
        one_peer = r"\b(?:1|one|single|bir)\b|\b(?:an?|any)\s+(?:human\s+)?(?:teammate|peer|team member|reviewer)\b"
        for path in ("AGENTS.md", "CONTRIBUTING.md", "docs/team/ekip-rehberi.md"):
            with self.subTest(path=path):
                body = (ROOT / path).read_text(encoding="utf-8")
                clauses = re.split(r"(?<=[.!?])\s+|\n\n+", body)
                self.assertTrue(
                    any(all(re.search(pattern, clause, re.I) for pattern in (approval, non_author, one_peer))
                        for clause in clauses),
                    f"{path} must document one PR approval from a teammate other than the author",
                )

    def test_adr_records_the_decision_and_supersedes_the_old_kickoff_rule(self):
        new_adr = ROOT / "docs/adr/0004-one-peer-review.md"
        old_adr = ROOT / "docs/adr/0003-separate-ai-for-code-and-tests.md"
        with self.subTest(adr="0004"):
            self.assertTrue(new_adr.is_file(), f"Missing {new_adr.relative_to(ROOT)}")
            self.assertRegex(new_adr.read_text(encoding="utf-8"), r"(?im)^\s*(?:-\s*)?\**Status\**\s*:\s*\**\w+")
        with self.subTest(adr="0003"):
            paragraphs = re.split(r"\n\s*\n", old_adr.read_text(encoding="utf-8"))
            self.assertTrue(
                any(re.search(r"(?i)kickoff", paragraph)
                    and re.search(r"(?i)adr[ -]0004|0004-one-peer-review\.md", paragraph)
                    for paragraph in paragraphs),
                "ADR-0003 must refer to ADR-0004 for the superseded kickoff rule",
            )

    def test_sprint_zero_stories_do_not_require_legacy_confirmation(self):
        exempt = {"1-1-decide-tech-stack.md", "1-18-bmad-install-pin.md"}
        for path in sorted((ROOT / ARTIFACTS).glob("[0-9]*-[0-9]*-*.md")):
            if path.name in exempt:
                continue
            story = path.read_text(encoding="utf-8")
            if not re.search(r"(?im)^GitHub issue:.*\bSprint:[ \t]*0[ \t]*$", story):
                continue
            with self.subTest(story=path.name):
                for task in re.findall(r"(?m)^[ \t]*[-*][ \t]+\[[ xX]\][^\n]*", story):
                    self.assertNotRegex(task, r"(?i)confirm\w*\s+by\s+(?:the\s+)?PO\s*/\s*TL"
                                        r"|PO\s*/\s*TL\s+(?:approv\w*|sign[- ]off|confirmation)")
