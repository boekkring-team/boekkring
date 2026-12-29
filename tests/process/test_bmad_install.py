import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
import unittest
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
VERSION = "6.12.4"
SKILL_ROOTS = (Path(".claude/skills"), Path(".agents/skills"))
REQUIRED_SKILLS = {
    "bmad-help",
    "bmad-build",
    "bmad-code-review",
    "bmad-retrospective",
    "bmad-correct-course",
    "bmad-prd",
    "bmad-ux",
    "bmad-architecture",
    "bmad-create-epics-and-stories",
    "bmad-sprint-planning",
    "bmad-testarch-atdd",
    "bmad-testarch-trace",
}
GUIDE = "docs/team/bmad-rehberi.md"
AI_GUIDE = "docs/team/ai-tools.md"
TEAM_GUIDE = "docs/team/ekip-rehberi.md"
INSTALL_DOCS = ("README.md", AI_GUIDE, GUIDE, TEAM_GUIDE, "docs/team/ekip-rehberi.html")
BUILD_OVERRIDE = "_bmad/custom/bmad-build.toml"
SPRINT_OVERRIDE = "_bmad/custom/bmad-sprint-planning.toml"
SPRINT_STATUS = "_bmad-output/implementation-artifacts/sprint-status.yaml"
IGNORED_PATHS = (
    "_bmad/config.user.toml",
    "_bmad/custom/config.user.toml",
    "_bmad/custom/bmad-build.user.toml",
    "_bmad/render/bmad-build/x/workflow.md",
)
OBSOLETE_COMMANDS = {"bmad-create-story", "bmad-dev-story", "bmad-sprint-status"}

CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.*?)(?<!`)\1(?!`)", re.DOTALL)
CODE_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n(.*?)^ {0,3}\1[ \t]*$", re.M | re.S)
INSTALL_COMMAND = re.compile(
    r"(?<![\w/.-])npx[ \t]+(?:[^\n`;&|<>]*?[ \t]+)?[\"']?"
    r"(bmad-method(?:@[^\s\"'`;&|<>]+)?)[\"']?"
    r"[ \t]+(?:[^\n`;&|<>]*?[ \t]+)?install(?=$|[\s\"'`;&|<>),.])"
)
INSTALL_MENTION = re.compile(
    r"\bbmad(?:['’]\w+)?[ \t]+(?:install\w*|kur\w*)\b"
    r"|\b(?:install\w*|kur\w*)[ \t]+(?:the[ \t]+)?bmad\b",
    re.IGNORECASE,
)
REQUIREMENT = re.compile(
    r"\b(?:requir\w*|prerequisite\w*|need\w*|must|gerek\w*|zorunlu\w*|"
    r"şart\w*|olmalı\w*|çalışmaz)\b",
    re.IGNORECASE,
)
OPTIONAL = re.compile(
    r"\b(?:optional|not[ \t]+(?:required|needed)|(?:gerekli|zorunlu|şart)[ \t]+değil|isteğe bağlı)\b",
    re.IGNORECASE,
)
PROHIBITION = re.compile(
    r"\b(?:never|do not|don't|must not|may not|cannot|forbid\w*|"
    r"prohibit\w*|disallowed|read[- ]only|hands off|asla|yasak\w*|"
    r"çalıştırma(?:yın)?|kullanma(?:yın)?|dokunma(?:yın)?|değiştirme(?:yin)?)\b",
    re.IGNORECASE,
)


def git(*args, **kwargs):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, **kwargs)


def git_paths(output):
    return {Path(os.fsdecode(path)) for path in output.split(b"\0") if path}


def yaml_block(document, name):
    # BMAD and sprint status both emit top-level keys and block-style YAML.
    match = re.search(
        rf"^{name}:[ \t]*(?:#[^\n]*)?\n(.*?)(?=^[\w-]+:|\Z)",
        document,
        re.M | re.S,
    )
    return match[1] if match else ""


def file_contents(path):
    absolute = ROOT / path
    if absolute.is_symlink():
        return os.fsencode(os.readlink(absolute))
    return absolute.read_bytes()


def first_word(code):
    words = code.split(maxsplit=1)
    return words[0].removeprefix("/") if words else ""


class BmadInstallTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result = git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
        if result.returncode != 0:
            raise RuntimeError(os.fsdecode(result.stderr).strip())
        cls.committable = git_paths(result.stdout)

    def assert_committable_file(self, path):
        self.assertTrue((ROOT / path).is_file() or (ROOT / path).is_symlink(), f"Missing {path}")
        self.assertTrue(Path(path) in self.committable, f"{path} must be committable")

    def ignored_paths(self, paths):
        result = git(
            "check-ignore", "--no-index", "-z", "--stdin",
            input=b"".join(os.fsencode(path) + b"\0" for path in paths),
        )
        self.assertIn(result.returncode, {0, 1}, os.fsdecode(result.stderr))
        return git_paths(result.stdout)

    def test_manifest_pins_installation_modules_and_tools(self):
        path = "_bmad/_config/manifest.yaml"
        self.assert_committable_file(path)
        manifest = (ROOT / path).read_text(encoding="utf-8")

        installation = yaml_block(manifest, "installation")
        versions = re.findall(r"(?m)^[ \t]+version:[ \t]*(\S+)", installation)
        self.assertEqual([value.strip("\"'") for value in versions], [VERSION])

        modules = {}
        for entry in re.split(r"(?m)^[ \t]*-[ \t]+", yaml_block(manifest, "modules")):
            name = re.match(r"name:[ \t]*(\S+)", entry)
            if name:
                version = re.search(r"(?m)^[ \t]+version:[ \t]*(\S+)", entry)
                modules[name[1].strip("\"'")] = version[1].strip("\"'") if version else None
        self.assertIn("tea", modules)
        for name in ("core", "bmm"):
            with self.subTest(module=name):
                self.assertEqual(modules.get(name), VERSION)

        ides = re.findall(r"(?m)^[ \t]*-[ \t]+([^\n#]+)", yaml_block(manifest, "ides"))
        self.assertCountEqual([ide.strip().strip("\"'") for ide in ides], ["claude-code", "codex"])

    def skill_folders(self, root):
        self.assertTrue((ROOT / root).is_dir(), f"Missing BMAD skill directory {root}")
        return {
            entry.name for entry in (ROOT / root).iterdir()
            if entry.is_dir() and entry.name != "__pycache__"
        }

    def test_tool_skill_folders_and_committable_contents_match(self):
        claude, codex = SKILL_ROOTS
        self.assertSetEqual(self.skill_folders(claude), self.skill_folders(codex))
        for root in SKILL_ROOTS:
            for name in sorted(self.skill_folders(root)):
                with self.subTest(tool=root, skill=name):
                    self.assert_committable_file(root / name / "SKILL.md")

        claude_files = {path.relative_to(claude) for path in self.committable if claude in path.parents}
        codex_files = {path.relative_to(codex) for path in self.committable if codex in path.parents}
        self.assertSetEqual(claude_files, codex_files)
        for relative in sorted(claude_files):
            with self.subTest(file=relative):
                self.assert_committable_file(claude / relative)
                self.assert_committable_file(codex / relative)
                self.assertTrue(
                    file_contents(claude / relative) == file_contents(codex / relative),
                    f"Skill file contents differ between tools for {relative}",
                )

    def test_no_skill_files_on_disk_are_ignored(self):
        for root in SKILL_ROOTS:
            with self.subTest(tool=root):
                directory = ROOT / root
                self.assertTrue(directory.is_dir(), f"Missing BMAD skill directory {root}")
                paths = [
                    path.relative_to(ROOT)
                    for path in directory.rglob("*")
                    if (path.is_file() or path.is_symlink())
                    and "__pycache__" not in path.relative_to(directory).parts
                ]
                self.assertSetEqual(
                    self.ignored_paths(paths), set(), "Files inside tool skills are ignored",
                )

    def test_required_skills_have_committable_entrypoints_in_both_tools(self):
        for root in SKILL_ROOTS:
            with self.subTest(tool=root):
                missing = REQUIRED_SKILLS - self.skill_folders(root)
                self.assertFalse(missing, f"Missing skills in {root}: {sorted(missing)}")
                for name in sorted(REQUIRED_SKILLS):
                    self.assert_committable_file(root / name / "SKILL.md")

    def test_personal_and_generated_paths_are_ignored(self):
        paths = {Path(path) for path in IGNORED_PATHS}
        self.assertSetEqual(self.ignored_paths(sorted(paths)), paths)
        self.assertSetEqual(paths & self.committable, set(), "Personal or generated files are committable")

    def test_committable_bmad_files_do_not_embed_local_absolute_paths(self):
        local_paths = {os.fsencode(ROOT), os.fsencode(Path.home()), os.fsencode(Path.home().resolve())}
        for path in sorted(self.committable):
            if path.parts[0] in {"_bmad", ".claude", ".agents"}:
                with self.subTest(file=path):
                    self.assert_committable_file(path)
                    content = file_contents(path)
                    self.assertFalse(any(value in content for value in local_paths), f"Local absolute path embedded in {path}")

    def test_bmad_guide_commands_match_installed_skills(self):
        guide = (ROOT / GUIDE).read_text(encoding="utf-8")
        inline = CODE_FENCE.sub("", guide)
        commands = {first_word(match[2]) for match in CODE_SPAN.finditer(inline)}
        commands = {
            name for name in commands
            if name.startswith("bmad-") and name != "bmad-method"
            and not name.startswith("bmad-method@") and not re.search(r"[*?\[\]{}<>…]|\.\.\.", name)
        }
        fenced = {first_word(line) for block in CODE_FENCE.finditer(guide) for line in block[2].splitlines()}
        slash_commands = set(re.findall(r"(?<![\w./-])/(bmad-[\w-]+)(?![\w/.-])", guide))
        obsolete = OBSOLETE_COMMANDS & (commands | fenced | slash_commands)
        with self.subTest(obsolete_commands=True):
            self.assertFalse(obsolete, f"Obsolete commands in {GUIDE}: {sorted(obsolete)}")
        for root in SKILL_ROOTS:
            with self.subTest(tool=root):
                missing = commands - self.skill_folders(root)
                self.assertFalse(missing, f"Commands in {GUIDE} missing from {root}: {sorted(missing)}")

    def test_all_documented_bmad_install_commands_are_pinned(self):
        for doc in INSTALL_DOCS:
            with self.subTest(document=doc):
                document = (ROOT / doc).read_text(encoding="utf-8")
                if doc.endswith(".html"):
                    document = unescape(re.sub(r"<[^>]*>", "", document))
                document = re.sub(r"\\\n[ \t]*", " ", document)
                packages = INSTALL_COMMAND.findall(document)
                if doc.endswith(".md") and INSTALL_MENTION.search(document):
                    self.assertTrue(packages, f"{doc} mentions BMAD installation without an install command")
                unpinned = [package for package in packages if package != f"bmad-method@{VERSION}"]
                self.assertFalse(unpinned, f"Expected bmad-method@{VERSION} in {doc}, found {unpinned}")

    def test_ai_and_team_guides_document_uv_requirement(self):
        for doc in (AI_GUIDE, TEAM_GUIDE):
            with self.subTest(document=doc):
                document = (ROOT / doc).read_text(encoding="utf-8")
                contexts = (
                    sentence for sentence in re.split(r"(?<=[.!?])\s+|\n[ \t]*\n", document)
                    if re.search(r"\buv\b", sentence)
                )
                self.assertTrue(
                    any(REQUIREMENT.search(context) and not OPTIONAL.search(context) for context in contexts),
                    f"{doc} must say that uv is required",
                )

    def load_workflow_override(self, path):
        self.assert_committable_file(path)
        try:
            with (ROOT / path).open("rb") as stream:
                workflow = tomllib.load(stream).get("workflow")
        except tomllib.TOMLDecodeError as error:
            self.fail(f"Invalid TOML in {path}: {error}")
        self.assertIsInstance(workflow, dict, f"{path} must define [workflow]")
        return workflow

    def workflow_facts(self, workflow):
        facts = workflow.get("persistent_facts")
        self.assertIsInstance(facts, list, "[workflow].persistent_facts must be a list")
        self.assertTrue(facts, "[workflow].persistent_facts must contain rules")
        self.assertTrue(all(isinstance(fact, str) for fact in facts), "persistent_facts must contain strings")
        return facts

    def assert_forbids(self, facts, target, action=None):
        sentences = re.split(r"(?<=[.!?])\s+|\n", "\n".join(facts).replace("`", ""))
        matching = [sentence for sentence in sentences if re.search(target, sentence, re.IGNORECASE)]
        if action:
            matching = [sentence for sentence in matching if re.search(action, sentence, re.IGNORECASE)]
        self.assertTrue(any(PROHIBITION.search(sentence) for sentence in matching), f"Expected a prohibition for {target}")

    def test_build_override_forbids_committing_and_editing_sprint_status(self):
        facts = self.workflow_facts(self.load_workflow_override(BUILD_OVERRIDE))
        self.assert_forbids(facts, r"\bgit\s+commit\b")
        self.assert_forbids(
            facts,
            r"\bsprint-status\.yaml\b",
            r"\b(?:edit\w*|modif\w*|chang\w*|updat\w*|touch\w*|writ\w*|alter\w*|"
            r"overwrit\w*|regenerat\w*|read[- ]only|hands off|değiştir\w*|düzenle\w*|dokun\w*)\b",
        )

    def test_sprint_planning_override_forbids_generating_sprint_status(self):
        workflow = self.load_workflow_override(SPRINT_OVERRIDE)
        rules = []
        for field in ("persistent_facts", "activation_steps_prepend", "activation_steps_append"):
            entries = workflow.get(field, [])
            self.assertIsInstance(entries, list, f"[workflow].{field} must be a list")
            rules.extend(entry for entry in entries if isinstance(entry, str))
        self.assert_forbids(rules, r"\bsprint_plan\.py\s+generate\b")

    def test_uv_resolver_merges_build_persistent_facts(self):
        uv = shutil.which("uv")
        if uv is None:
            self.skipTest("uv is unavailable")

        resolver = "_bmad/scripts/resolve_customization.py"
        self.assert_committable_file(resolver)
        team_facts = self.workflow_facts(self.load_workflow_override(BUILD_OVERRIDE))
        result = subprocess.run(
            [
                uv, "run", "--offline", "--no-cache", "--no-python-downloads",
                "--no-project", "--python", sys.executable, resolver,
                "--skill", ".claude/skills/bmad-build", "--project-root", ".", "--key", "workflow",
            ],
            cwd=ROOT,
            capture_output=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        try:
            resolved = json.loads(result.stdout)
        except json.JSONDecodeError as error:
            self.fail(f"BMAD resolver did not return JSON: {error}")
        self.assertIsInstance(resolved, dict)
        self.assertIsInstance(resolved.get("workflow"), dict)
        merged_facts = self.workflow_facts(resolved["workflow"])
        self.assertFalse(set(team_facts) - set(merged_facts), "BMAD resolver dropped team persistent facts")

    def test_sprint_status_matches_origin_main_and_has_274_story_keys(self):
        self.assert_committable_file(SPRINT_STATUS)
        original = git("show", f"origin/main:{SPRINT_STATUS}")
        self.assertEqual(original.returncode, 0, os.fsdecode(original.stderr))
        current = (ROOT / SPRINT_STATUS).read_bytes()
        self.assertTrue(current == original.stdout, "sprint-status.yaml differs from origin/main")
        staged = git("diff", "--cached", "--exit-code", "origin/main", "--", SPRINT_STATUS)
        self.assertEqual(staged.returncode, 0, "Staged sprint-status.yaml differs from origin/main")
        status = yaml_block(current.decode("utf-8"), "development_status")
        keys = re.findall(r"(?m)^[ \t]+(\d+-\d+-[a-z0-9-]+):", status)
        self.assertEqual(len(keys), 274)
        self.assertEqual(len(set(keys)), 274, "Duplicate story keys in sprint-status.yaml")
