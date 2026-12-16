#!/usr/bin/env python3
"""Rebuild story statuses in sprint-status.yaml from the story files.

Why: five developers editing one shared YAML file on their branches means merge
conflicts on every PR. Instead each developer only sets `Status:` in their own
story file, and this script copies those statuses into sprint-status.yaml on main.

It edits the YAML line by line, so comments and ordering are kept.

A story file only reaches `main` through its merged PR, so on `main` a story that still says
`review` (or `in-progress`) is finished. `--finish-merged` (used by the sync workflow on
`main`) sets those story files to `done` first, so nobody has to push again after approval.

Usage:
  python3 scripts/sync_sprint_status.py                   # rewrite the file in place
  python3 scripts/sync_sprint_status.py --finish-merged   # on main: review/in-progress -> done, then sync
  python3 scripts/sync_sprint_status.py --check           # exit 1 if it would change
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARTIFACTS = ROOT / "_bmad-output" / "implementation-artifacts"
STATUS_FILE = ARTIFACTS / "sprint-status.yaml"

VALID = {"backlog", "ready-for-dev", "in-progress", "review", "done"}
STORY_FILE = re.compile(r"^\d+-\d+-[a-z0-9-]+\.md$")
STATUS_LINE = re.compile(r"^\s*\**\s*Status\s*\**\s*:\s*\**\s*([a-z-]+)", re.IGNORECASE | re.MULTILINE)
YAML_ENTRY = re.compile(r"^(?P<indent>\s+)(?P<key>[0-9a-z][\w-]*)\s*:\s*(?P<value>[a-z-]+)(?P<rest>\s*(#.*)?)$")


def finish_merged(folder: pathlib.Path) -> list[str]:
    """On main: a merged story file that says review or in-progress is done."""
    changed: list[str] = []
    for path in sorted(folder.glob("*.md")):
        if not STORY_FILE.match(path.name):
            continue
        text = path.read_text(encoding="utf-8")
        match = STATUS_LINE.search(text)
        if not match or match.group(1).lower() not in {"review", "in-progress"}:
            continue
        start, end = match.span(1)
        path.write_text(text[:start] + "done" + text[end:], encoding="utf-8")
        changed.append(f"{path.stem}: {match.group(1).lower()} -> done (story file)")
    return changed


def story_statuses(folder: pathlib.Path) -> dict[str, str]:
    found: dict[str, str] = {}
    for path in sorted(folder.glob("*.md")):
        if not STORY_FILE.match(path.name):
            continue
        match = STATUS_LINE.search(path.read_text(encoding="utf-8"))
        if not match:
            print(f"warning: no Status line in {path.name}", file=sys.stderr)
            continue
        status = match.group(1).lower()
        if status not in VALID:
            print(f"warning: unknown status '{status}' in {path.name}", file=sys.stderr)
            continue
        found[path.stem] = status
    return found


def sync(text: str, statuses: dict[str, str]) -> tuple[str, list[str]]:
    lines = text.splitlines(keepends=True)
    changes: list[str] = []
    seen: set[str] = set()
    epic_state: dict[str, set[str]] = {}

    for i, line in enumerate(lines):
        m = YAML_ENTRY.match(line.rstrip("\n"))
        if not m:
            continue
        key, value = m.group("key"), m.group("value")
        if key in statuses:
            seen.add(key)
            epic_state.setdefault(key.split("-")[0], set()).add(statuses[key])
            if value != statuses[key]:
                newline = "\n" if line.endswith("\n") else ""
                lines[i] = f"{m.group('indent')}{key}: {statuses[key]}{m.group('rest')}{newline}"
                changes.append(f"{key}: {value} -> {statuses[key]}")

    # An epic becomes in-progress as soon as one of its stories leaves backlog.
    for i, line in enumerate(lines):
        m = YAML_ENTRY.match(line.rstrip("\n"))
        if not m or not re.fullmatch(r"epic-\d+", m.group("key")):
            continue
        epic_no = m.group("key").split("-")[1]
        states = epic_state.get(epic_no, set())
        if m.group("value") == "backlog" and states - {"backlog"}:
            newline = "\n" if line.endswith("\n") else ""
            lines[i] = f"{m.group('indent')}{m.group('key')}: in-progress{m.group('rest')}{newline}"
            changes.append(f"{m.group('key')}: backlog -> in-progress")

    for key in sorted(set(statuses) - seen):
        print(f"warning: story file {key}.md has no entry in sprint-status.yaml "
              "(run BMAD sprint-planning to add it)", file=sys.stderr)

    out = "".join(lines)
    if changes:
        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        out = re.sub(r"^(last_updated\s*:\s*).*$", rf"\g<1>{stamp}", out, count=1, flags=re.MULTILINE)
    return out, changes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only report; exit 1 if out of sync")
    parser.add_argument("--finish-merged", action="store_true",
                        help="on main: mark merged story files (review/in-progress) as done first")
    parser.add_argument("--status-file", type=pathlib.Path, default=STATUS_FILE)
    parser.add_argument("--stories", type=pathlib.Path, default=ARTIFACTS)
    args = parser.parse_args()

    if not args.status_file.exists():
        print(f"{args.status_file} not found yet (run BMAD sprint-planning first). Nothing to do.")
        return 0

    if args.finish_merged and not args.check:
        for line in finish_merged(args.stories):
            print(line)

    original = args.status_file.read_text(encoding="utf-8")
    updated, changes = sync(original, story_statuses(args.stories))

    if not changes:
        print("sprint-status.yaml is in sync.")
        return 0
    print("\n".join(changes))
    if args.check:
        return 1
    args.status_file.write_text(updated, encoding="utf-8")
    print(f"Updated {args.status_file.relative_to(ROOT) if args.status_file.is_relative_to(ROOT) else args.status_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
