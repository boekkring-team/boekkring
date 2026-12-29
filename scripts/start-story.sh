#!/usr/bin/env bash
# Start work on a story the same way every time, whatever AI tool you use.
#
#   scripts/start-story.sh 2-3-condition-grading
#
# 1. Refuses to run with uncommitted changes.
# 2. Pulls the latest main (fast-forward only).
# 3. Shows everything merged into main since you last started a story,
#    plus any change to the rules (AGENTS.md, ADRs, PRD, architecture).
# 4. Checks the story file is ready (Status: ready-for-dev, kickoff confirmed).
# 5. Creates the branch story/<key> and installs the commit hooks.
# 6. With the GitHub CLI: finds the story's issue, stops if someone else already has it,
#    assigns it to you (your avatar appears on the board card) and remembers the issue
#    number, so every commit on this branch says "Refs: #<number>".
set -euo pipefail

key="${1:-}"
if [[ ! "$key" =~ ^[0-9]+-[0-9]+-[a-z0-9-]+$ ]]; then
  echo "usage: scripts/start-story.sh <epic>-<story>-<slug>   e.g. 2-3-condition-grading" >&2
  exit 2
fi

root="$(git rev-parse --show-toplevel)"
cd "$root"
story="_bmad-output/implementation-artifacts/$key.md"
marker=".git/boekkring-last-sync"

if [[ -n "$(git status --porcelain)" ]]; then
  echo "✗ You have uncommitted changes. Commit or stash them first." >&2
  exit 1
fi

echo "→ Fetching and updating main"
git fetch --prune origin
git switch main >/dev/null 2>&1
git pull --ff-only origin main

since="$(cat "$marker" 2>/dev/null || true)"
if [[ -z "$since" ]] || ! git cat-file -e "$since" 2>/dev/null; then
  since="$(git rev-list -n 1 --before='14 days ago' HEAD 2>/dev/null || true)"
  # Young repo: nothing older than 14 days, so show everything since the first commit.
  [[ -z "$since" ]] && since="$(git rev-list --max-parents=0 HEAD | tail -1)"
fi

echo
echo "════ What changed on main since your last story ════"
git --no-pager log --no-merges --format='  %h %ad %an: %s' --date=short "$since"..HEAD || true
echo
echo "════ Rule and design changes you must read ════"
git --no-pager diff --stat "$since"..HEAD -- AGENTS.md CONTRIBUTING.md docs/adr docs/ux \
  _bmad-output/planning-artifacts || true
echo
echo "════ Stories finished since then ════"
git --no-pager diff --name-only "$since"..HEAD -- '_bmad-output/implementation-artifacts/*.md' \
  | xargs -r grep -l -iE '^\**\s*status\**\s*:\**\s*done' 2>/dev/null | sed 's/^/  /' || true
git rev-parse HEAD > "$marker"

echo
if [[ ! -f "$story" ]]; then
  echo "✗ $story does not exist. Ask the SM: story files are written at the start of each sprint." >&2
  exit 1
fi
if ! grep -qiE '^\**\s*status\**\s*:\**\s*(ready-for-dev|in-progress)' "$story"; then
  echo "✗ Story is not ready-for-dev. It needs PO/TL sign-off first (Definition of Ready)." >&2
  exit 1
fi

git config core.hooksPath .githooks
if [[ -z "$(git config user.github || true)" ]]; then
  echo "✗ Tell git your GitHub login once: git config --global user.github <your-login>" >&2
  exit 1
fi
# Claim the issue: one story, one person. Others see the avatar on the board card.
issue=""
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  found="$(gh issue list --state open --search "\"$key\" in:body" --json number,assignees \
    --jq '.[0] | select(. != null) | "\(.number) \([.assignees[].login] | join(","))"' 2>/dev/null || true)"
  issue="${found%% *}"; owners="${found#* }"; [[ "$found" == "$issue" ]] && owners=""
  me="$(git config user.github)"
  if [[ -z "$issue" ]]; then
    echo "! No open GitHub issue found for $key. Ask the SM (scripts/create_issues.sh)." >&2
  elif [[ -n "$owners" && ",$owners," != *",$me,"* ]]; then
    echo "✗ Issue #$issue ($key) is already assigned to: $owners. Pick another card." >&2
    exit 1
  else
    gh issue edit "$issue" --add-assignee @me >/dev/null && echo "✓ Issue #$issue is now assigned to you (@$me)."
  fi
else
  echo "! GitHub CLI not logged in: assign the issue to yourself on GitHub (gh auth login to automate this)." >&2
fi

if git show-ref --verify --quiet "refs/heads/story/$key"; then
  git switch "story/$key"
else
  git switch -c "story/$key"
fi
[[ -n "$issue" ]] && git config "branch.story/$key.issue" "$issue"

cat <<EOF

✓ On branch story/$key, up to date with main.${issue:+ Issue: #$issue (move its card to In progress).}

Next (CONTRIBUTING.md › "Bir story'nin akışı"):
  1. Read the story, its epic, the PRD section, ADRs and the design screen it links.
  2. Fill the "Kickoff" section in $story; post your understanding and questions
     as a comment on the GitHub issue. No code until the PO/TL replies there that it
     is confirmed; then fill the Sign-off line with their @login, the date and the
     link to their comment.
  3. TEST tool: write the acceptance tests + browser test plan, then: scripts/test-lock.sh lock
  4. IMPL tool: write code until the tests pass. Never touch test files.
  5. TEST tool: run all tests, test in its browser like a user at all 6 viewports,
     write _bmad-output/test-evidence/$key/report.md, then:
     scripts/verify-story.sh --tester <test-tool>
  6. Only now: git commit. Nothing can be committed before step 5 passes.
EOF
