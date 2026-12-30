"""Story 1.4 local acceptance checks. Run with python tests/test_unit_runner.py."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_script(directory, script="test"):
    env = {**os.environ, "NO_COLOR": "1"}
    command = [shutil.which("pnpm.cmd" if os.name == "nt" else "pnpm") or "pnpm"]
    if directory != ROOT:
        # Reuse the installed runner without auto-installing in each fixture.
        env["PATH"] = str(ROOT / "node_modules/.bin") + os.pathsep + env["PATH"]
        command.append("--config.verify-deps-before-run=false")
    result = subprocess.run(
        [*command, script],
        cwd=directory,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        timeout=90,
    )
    return result.returncode, re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)


class UnitRunnerTests(unittest.TestCase):
    def isolated_project(self):
        # A child directory can resolve the installed dependencies from its parent.
        temp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(temp.cleanup)
        project = Path(temp.name)
        for name in ("package.json", "pnpm-lock.yaml", "tsconfig.json", "vitest.config.mts"):
            shutil.copyfile(ROOT / name, project / name)
        shutil.copytree(
            ROOT / "src", project / "src",
            ignore=shutil.ignore_patterns("*.test.*", "*.spec.*"),
        )
        return project

    def test_home_page_sample_passes(self):
        code, output = run_script(ROOT)
        self.assertEqual(code, 0, output)
        self.assertTrue((ROOT / "src/app/page.test.tsx").is_file())
        self.assertRegex(output, r"\bTests\s+[1-9]\d* passed", output)

    def test_failing_assertion_fails_command(self):
        project = self.isolated_project()
        (project / "src/failure.test.ts").write_text(
            'import { test, expect } from "vitest";\n'
            'test("intentional failure", () => expect(1).toBe(2));\n',
            encoding="utf-8",
        )
        code, output = run_script(project)
        self.assertIn("intentional failure", output)
        self.assertRegex(output, r"\bTests\s+1 failed", output)
        self.assertNotEqual(code, 0, output)

    def test_empty_suite_fails_command(self):
        code, output = run_script(self.isolated_project())
        self.assertIn("No test files found", output)
        self.assertNotEqual(code, 0, output)

    def test_coverage_reports_home_page(self):
        code, output = run_script(ROOT, "test:coverage")
        self.assertEqual(code, 0, output)
        self.assertRegex(output, r"File\s*\|\s*% Stmts", output)
        self.assertRegex(output, r"(?m)^\s*(?:.*[/\\])?page\.tsx\s*\|\s*\d+(?:\.\d+)?\s*\|", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
