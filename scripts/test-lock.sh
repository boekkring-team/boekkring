#!/usr/bin/env bash
# Freeze the tests the TEST tool wrote, so the IMPLEMENTATION tool cannot change them.
#
#   scripts/test-lock.sh lock     # TEST tool, after writing or changing tests
#   scripts/test-lock.sh verify   # run by verify-story.sh and the pre-commit hook
#   scripts/test-lock.sh status   # show which test files changed since the lock
#
# The lock lives in .git/ (never committed). It stores a hash of every test file that
# differs from main, including new, untracked ones.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"; cd "$root"
source scripts/checks.env
lock=".git/boekkring-test-lock"

# sha256sum is not on every macOS PATH; shasum -a 256 is.
sha256() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi; }

snapshot() {
  { git diff --name-only origin/main -- . 2>/dev/null; git ls-files --others --exclude-standard; } \
    | sort -u | grep -E "$TEST_PATHS" | while read -r f; do
        if [[ -f "$f" ]]; then echo "$(sha256 "$f" | cut -c1-64)  $f"; else echo "deleted  $f"; fi
      done
}

case "${1:-}" in
  lock)
    snapshot > "$lock"
    echo "✓ Locked $(wc -l < "$lock" | tr -d ' ') test file(s). Only the TEST tool may change them; run 'lock' again after it does." ;;
  verify)
    [[ -f "$lock" ]] || { echo "✗ No test lock. The TEST tool must write the tests and run: scripts/test-lock.sh lock" >&2; exit 1; }
    if ! diff -q <(snapshot) "$lock" >/dev/null; then
      echo "✗ Test files changed after the TEST tool locked them:" >&2
      diff <(cat "$lock") <(snapshot) | grep -E '^[<>]' | sed 's/^/   /' >&2
      echo "  Only the TEST tool may change tests. Let it review the change and run: scripts/test-lock.sh lock" >&2
      exit 1
    fi
    echo "✓ Tests unchanged since the TEST tool locked them." ;;
  status)
    diff <(cat "$lock" 2>/dev/null) <(snapshot) || true ;;
  *) echo "usage: scripts/test-lock.sh lock|verify|status" >&2; exit 2 ;;
esac
