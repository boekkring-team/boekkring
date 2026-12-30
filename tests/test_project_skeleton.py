"""Acceptance tests for story 1.2's documented application skeleton.

README commands may be written as a Markdown list item with an optional bold
label (for example, ``- **Install:** `pnpm install``), or in a fenced code
block as ``Install: pnpm install``. Labels are Install/Install dependencies
and Run/Start/Run command; the command may be inline code in a list item or
plain text after the label in a fenced block.
"""

import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlparse
from urllib.error import URLError
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
URL = "http://127.0.0.1:3000/"
URL_HOSTS = {"localhost", "127.0.0.1"}
RUN_LOCALLY = re.compile(r"^#{1,6} Run locally\s*$", re.M)


def readme_command(section, labels):
    label_pattern = "|".join(re.escape(label) for label in labels)
    list_item = re.search(
        rf"(?im)^\s*[-*+]\s+(?:\*\*(?:{label_pattern}):\*\*|(?:{label_pattern}):)\s*`([^`]+)`\s*$",
        section,
    )
    if list_item:
        return list_item.group(1)
    for block in re.findall(r"(?ms)^```[^\n]*\n(.*?)^```\s*$", section):
        fenced = re.search(rf"(?im)^\s*(?:{label_pattern})\s*:\s*(\S.*)\s*$", block)
        if fenced:
            return fenced.group(1).strip().strip("`")
    return None


def readme_url(section):
    match = re.search(r"https?://(?:localhost|127\.0\.0\.1):\d+/", section, re.I)
    return match.group(0) if match else None


def markdown_table_value(document, task):
    for line in document.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0].lower() == task.lower():
            match = re.search(r"`([^`]+)`", cells[1])
            return match.group(1) if match else cells[1]
    return None


def run_locally_section(readme):
    match = RUN_LOCALLY.search(readme)
    if not match:
        return ""
    tail = readme[match.end():]
    next_heading = re.search(r"^#{1,6} \S", tail, re.M)
    return tail[:next_heading.start()] if next_heading else tail


def copy_working_tree(destination):
    ignored = shutil.ignore_patterns(
        ".git", "node_modules", ".next", "out", "dist", "build", "coverage",
        "playwright-report", "test-results", "__pycache__", ".pytest_cache",
    )
    for child in ROOT.iterdir():
        if child.name in {".git", "node_modules", ".next", "out", "dist", "build", "coverage", "playwright-report", "test-results", "__pycache__", ".pytest_cache"}:
            continue
        target = destination / child.name
        if child.is_dir():
            shutil.copytree(child, target, ignore=ignored)
        elif child.is_file():
            shutil.copy2(child, target)


def windows_long_path(path):
    """Return an extended-length Windows path, leaving other paths unchanged."""
    path = os.fspath(path)
    if os.name != "nt":
        return path
    path = os.path.abspath(path)
    if path.startswith("\\\\?\\"):
        return path
    if path.startswith("\\\\"):
        return "\\\\?\\UNC\\" + path[2:]
    return "\\\\?\\" + path


def remove_tree(path):
    """Remove a tree, retrying transient Windows file-handle failures."""
    target = windows_long_path(path)
    for attempt in range(5):
        try:
            shutil.rmtree(target)
            return
        except OSError:
            if attempt == 4:
                raise
            time.sleep(1)


@contextmanager
def temporary_directory(prefix):
    """Create a temporary directory with cleanup that supports Windows long paths."""
    path = Path(tempfile.mkdtemp(prefix=prefix))
    try:
        yield path
    finally:
        # Preserve a test assertion/command failure if cleanup also fails.
        active_exception = sys.exc_info()[0] is not None
        try:
            remove_tree(path)
        except OSError:
            if not active_exception:
                raise


class ProjectSkeletonAcceptanceTests(unittest.TestCase):
    def test_ac1_fresh_copy_installs_runs_and_serves_placeholder_home(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = run_locally_section(readme)
        install = readme_command(section, ("Install", "Install dependencies"))
        run = readme_command(section, ("Run", "Start", "Run command"))
        self.assertIsNotNone(install, "Run locally must document the install command")
        self.assertIsNotNone(run, "Run locally must document the run command")
        documented_url = readme_url(section)
        self.assertIsNotNone(documented_url, "Run locally must document its local URL")
        parsed_url = urlparse(documented_url)
        ac1_url = urlparse(URL)
        self.assertIn(parsed_url.hostname, URL_HOSTS)
        self.assertEqual((parsed_url.port, parsed_url.path), (ac1_url.port, ac1_url.path),
                         "README local URL must match the AC1 port and path")

        import socket
        with socket.socket() as probe:
            probe.settimeout(3)
            try:
                probe.connect(("127.0.0.1", 3000))
            except ConnectionRefusedError:
                pass
            except OSError as error:
                self.fail(f"Could not determine whether port 3000 is available: {error}")
            else:
                self.fail("Port 3000 is already in use; stop its listener before AC1")

        with temporary_directory(prefix="boekkring-skeleton-") as temporary:
            project = temporary / "fresh-clone"
            project.mkdir()
            copy_working_tree(project)
            subprocess.run(install, cwd=project, shell=True, check=True, timeout=600)
            creation_flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
            server = subprocess.Popen(
                run, cwd=project, shell=True,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                start_new_session=os.name != "nt", creationflags=creation_flags,
            )
            try:
                deadline = time.monotonic() + 90
                response = None
                while time.monotonic() < deadline:
                    if server.poll() is not None:
                        self.fail(f"Run command exited early with status {server.returncode}")
                    try:
                        response = urlopen(URL, timeout=2)
                        break
                    except (URLError, TimeoutError, OSError):
                        time.sleep(1)
                self.assertIsNotNone(response, "server did not become ready within 90 seconds")
                with response:
                    self.assertEqual(response.status, 200)
                    html = response.read().decode("utf-8", errors="replace")
                self.assertRegex(html, r"(?is)<h1\b[^>]*>[^<]*Boekkring[^<]*</h1>")
            finally:
                if server.poll() is None:
                    if os.name == "nt":
                        try:
                            server.send_signal(signal.CTRL_BREAK_EVENT)
                            server.wait(timeout=15)
                        except subprocess.TimeoutExpired:
                            subprocess.run(
                                ["taskkill", "/PID", str(server.pid), "/T", "/F"],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                check=False, timeout=15,
                            )
                            try:
                                server.wait(timeout=15)
                            except subprocess.TimeoutExpired:
                                self.fail("server process did not exit after taskkill")
                    else:
                        try:
                            os.killpg(server.pid, signal.SIGTERM)
                            server.wait(timeout=10)
                        except subprocess.TimeoutExpired:
                            os.killpg(server.pid, signal.SIGKILL)
                            server.wait(timeout=10)

    def test_ac2_readme_documents_versions_commands_and_local_url(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = run_locally_section(readme)
        self.assertTrue(section, "README must have a Run locally section")
        for label in ("Node", "pnpm"):
            self.assertRegex(section, rf"(?i)\b{label}\b[^\n]*\d+", f"missing {label} version")
        self.assertTrue(readme_command(section, ("Install", "Install dependencies")))
        self.assertTrue(readme_command(section, ("Run", "Start", "Run command")))
        url = readme_url(section)
        self.assertIsNotNone(url)
        parsed = urlparse(url)
        self.assertIn(parsed.hostname, URL_HOSTS)
        self.assertEqual(parsed.port, 3000, "README URL must use the AC1 port")

    def test_ac3_agents_commands_are_documented_consistent_and_successful(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = run_locally_section(readme)
        section5_match = re.search(r"^## 5\. Commands\s*$([\s\S]*?)(?=^## 6\.)", agents, re.M)
        self.assertIsNotNone(section5_match, "AGENTS.md section 5 was not found")
        section5 = section5_match.group(1)
        self.assertNotIn("TBD", section5, "AGENTS.md section 5 must not contain TBD")

        labels = ("Install", "Run locally", "Lint + format", "Type-check", "Unit tests", "E2E tests (all viewports)")
        commands = {label: markdown_table_value(section5, label) for label in labels}
        for label, command in commands.items():
            self.assertTrue(command, f"AGENTS.md section 5 is missing {label}")
        install = readme_command(section, ("Install", "Install dependencies"))
        run = readme_command(section, ("Run", "Start", "Run command"))
        self.assertIsNotNone(install)
        self.assertIsNotNone(run)
        self.assertEqual(commands["Install"], install)
        self.assertEqual(commands["Run locally"], run)

        with temporary_directory(prefix="boekkring-commands-") as temporary:
            project = temporary / "clean-copy"
            project.mkdir()
            copy_working_tree(project)
            subprocess.run(commands["Install"], cwd=project, shell=True, check=True, timeout=600)
            for label in labels[2:]:
                with self.subTest(command=label):
                    subprocess.run(commands[label], cwd=project, shell=True, check=True, timeout=600)


if __name__ == "__main__":
    unittest.main()
