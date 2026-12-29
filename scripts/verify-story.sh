#!/usr/bin/env bash
# The ONLY way to make a change committable. Run by the TEST tool after it has verified
# the story. Commits are refused unless this script passed on exactly the content you
# are committing.
#
#   scripts/verify-story.sh --tester codex
#
# Checks, in order:
#   1. you are on a story/fix/chore/process branch, not main
#   2. story branches: kickoff signed off by the PO/TL (not by you)
#   3. tests unchanged since the TEST tool locked them (code changes only)
#   4. lint, type-check, unit tests and browser tests at all viewports pass
#   5. the TEST tool's evidence report exists, says PASS, names the tester, and for UI
#      changes has a screenshot per viewport
# Then it stages everything and records the verified content hash in .git/boekkring-verified.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"; cd "$root"
source scripts/checks.env

tester=""
while [[ $# -gt 0 ]]; do case "$1" in --tester) tester="${2:-}"; shift 2 ;; *) echo "unknown option $1" >&2; exit 2 ;; esac; done
[[ -n "$tester" && "$tester" != "none" ]] || { echo "usage: scripts/verify-story.sh --tester <claude-code|codex|cursor|copilot|gemini>" >&2; exit 2; }

fail() { echo "✗ $*" >&2; rm -f .git/boekkring-verified; exit 1; }
lc() { printf '%s' "$1" | tr '[:upper:]' '[:lower:]'; }   # bash 3.2 (macOS) has no ${x,,}
ok() { echo "✓ $*"; }

branch="$(git rev-parse --abbrev-ref HEAD)"
[[ "$branch" =~ ^(story|fix|chore|process)/ ]] || fail "Work on a story/, fix/, chore/ or process/ branch, not '$branch'."
slug="${branch#*/}"
git fetch -q origin main || true

changed="$( { git diff --name-only origin/main...HEAD; git diff --name-only; git diff --name-only --cached; git ls-files --others --exclude-standard; } | sort -u )"
code_changed="$(echo "$changed" | grep -E "$CODE_PATHS" | grep -vE "$TEST_PATHS" || true)"

# 2. kickoff
if [[ "$branch" == story/* ]]; then
  story="_bmad-output/implementation-artifacts/$slug.md"
  [[ -f "$story" ]] || fail "Story file $story not found."
  signer="$(grep -oiE '^- \[x\] Understanding confirmed by PO/TL: @[A-Za-z0-9-]+' "$story" | sed -E 's/.*@//' | head -1 || true)"
  [[ -n "$signer" ]] || fail "Kickoff not signed off in $story. The PO/TL confirms in the issue; record it as: - [x] Understanding confirmed by PO/TL: @login, date, link"
  me="$(git config user.github 2>/dev/null || git config user.name)"
  [[ "$(lc "$signer")" != "$(lc "$me")" ]] || fail "You signed your own kickoff. The PO/TL must confirm it."
  ok "Kickoff confirmed by @$signer"
fi

# 3. test lock
if [[ -n "$code_changed" ]]; then scripts/test-lock.sh verify; else ok "No production code changed (docs/config only)."; fi

# 4. automated checks
run() { local name="$1" cmd="$2"
  if [[ -z "$cmd" ]]; then
    if [[ -n "$code_changed" && "$slug" != 1-* ]]; then fail "$name command is not configured in scripts/checks.env (story 1.15)."; fi
    echo "– $name: not configured yet (allowed for sprint 0 / docs-only changes)"; return; fi
  echo "→ $name: $cmd"; bash -c "$cmd" || fail "$name failed."; ok "$name passed"; }
run "Lint" "$LINT_CMD"; run "Type-check" "$TYPECHECK_CMD"; run "Unit tests" "$UNIT_CMD"
VIEWPORTS="$VIEWPORTS" run "Browser tests (${VIEWPORTS})" "$E2E_CMD"

# 5. evidence from the TEST tool
ev="_bmad-output/test-evidence/$slug/report.md"
[[ -f "$ev" ]] || fail "Missing $ev. The TEST tool writes it after testing in the browser (docs/team/browser-testing.md)."
grep -qiE '^Result:\s*PASS\s*$' "$ev" || fail "$ev does not say 'Result: PASS'."
grep -qiE "^Tester:\s*${tester}\s*$" "$ev" || fail "$ev must say 'Tester: $tester'."
impl="$(grep -oiE '^Implementer:\s*\S+' "$ev" | awk '{print tolower($2)}' || true)"
[[ -n "$impl" ]] || fail "$ev must say 'Implementer: <tool>'."
[[ "$impl" != "$(lc "$tester")" ]] || fail "Implementer and tester are the same tool ($impl). Use a different tool for testing."
if grep -qiE '^UI:\s*yes' "$ev"; then
  for vp in $VIEWPORTS; do n="${vp%%:*}"
    ls "_bmad-output/test-evidence/$slug/"*"-$n.png" >/dev/null 2>&1 || fail "UI change: no screenshot for viewport '$n' (…-$n.png) in the evidence folder."
  done
  ok "Screenshots present for every viewport"
fi
ok "Evidence report: PASS by $tester, implemented by $impl"

# stamp exactly this content
git add -A
tree="$(git write-tree)"
printf 'tree=%s\ntester=%s\nimplementer=%s\nbranch=%s\nat=%s\n' "$tree" "$tester" "$impl" "$branch" "$(date -u +%FT%TZ)" > .git/boekkring-verified
echo
echo "✓ Verified. Everything is staged. Commit now WITHOUT changing anything:"
echo "    git commit -m \"feat(scope): what changed [${slug%%-*}-$(echo "$slug" | cut -d- -f2)]\""
echo "  The hooks add the AI-Impl, AI-Test and Verified-Tree trailers. Any change after this needs a new verification."
