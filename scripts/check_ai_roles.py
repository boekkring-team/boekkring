#!/usr/bin/env python3
"""CI gate: every commit in the PR was verified, and code and tests came from different AI tools.

For each non-merge commit in BASE..HEAD:
  1. has AI-Impl, AI-Test and Verified-Tree trailers;
  2. AI-Test is a real tool (not 'none') and differs from AI-Impl;
  3. Verified-Tree equals the commit's own tree, i.e. it was committed exactly as
     scripts/verify-story.sh left it (a commit made with --no-verify after changes fails here).
For story/fix branches, the evidence report of the TEST tool must exist, say PASS and
name the same tester and implementer as the last commit.

The trailers are written by local hooks; this check makes skipping them visible.
Usage: python3 scripts/check_ai_roles.py <base-ref> [<head-ref>] [--branch <name>]
"""
from __future__ import annotations

import os
import re
import subprocess
import sys


def git(*a: str) -> str:
    return subprocess.run(["git", *a], check=True, capture_output=True, text=True).stdout


def trailer(body: str, name: str) -> str | None:
    m = re.search(rf"^{name}:\s*(\S+)\s*$", body, re.IGNORECASE | re.MULTILINE)
    return m.group(1) if m else None


def main() -> int:
    args = sys.argv[1:]
    branch = ""
    if "--branch" in args:
        i = args.index("--branch"); branch = args[i + 1]; del args[i:i + 2]
    if not args:
        print(__doc__); return 2
    base, head = args[0], (args[1] if len(args) > 1 else "HEAD")
    errors: list[str] = []
    last = None
    shas = git("rev-list", "--no-merges", "--reverse", f"{base}..{head}").split()
    for sha in shas:
        body = git("log", "-1", "--format=%B", sha)
        tag = f'{sha[:8]} "{body.splitlines()[0] if body else ""}"'
        impl, test, tree = (trailer(body, n) for n in ("AI-Impl", "AI-Test", "Verified-Tree"))
        if not (impl and test and tree):
            errors.append(f"{tag}: missing AI-Impl / AI-Test / Verified-Tree (not verified before commit)"); continue
        impl, test = impl.lower(), test.lower()
        if test == "none":
            errors.append(f"{tag}: AI-Test is 'none'")
        if impl == test:
            errors.append(f"{tag}: the same tool ({impl}) implemented and tested")
        if git("rev-parse", f"{sha}^{{tree}}").strip() != tree:
            errors.append(f"{tag}: content differs from what was verified (Verified-Tree mismatch)")
        last = (impl, test)

    slug = branch.split("/", 1)[1] if "/" in branch else ""
    if branch.startswith(("story/", "fix/")) and last:
        ev = f"_bmad-output/test-evidence/{slug}/report.md"
        if not os.path.exists(ev):
            errors.append(f"missing evidence report {ev}")
        else:
            txt = open(ev, encoding="utf-8").read()
            if not re.search(r"^Result:\s*PASS\s*$", txt, re.I | re.M):
                errors.append(f"{ev} does not say Result: PASS")
            t, i = trailer(txt, "Tester"), trailer(txt, "Implementer")
            if (t or "").lower() != last[1] or (i or "").lower() != last[0]:
                errors.append(f"{ev} names tester={t} implementer={i}, commits say tester={last[1]} implementer={last[0]}")
    for e in errors:
        print(f"::error::{e}")
    print(f"checked {len(shas)} commit(s): {'OK' if not errors else str(len(errors)) + ' problem(s)'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
