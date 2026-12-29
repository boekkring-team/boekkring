#!/usr/bin/env bash
# Create one GitHub issue per story from docs/product/backlog.csv (run by the SM/owner).
#
#   scripts/create_issues.sh --sprint 0                       # only one sprint (recommended)
#   scripts/create_issues.sh                                  # every story, sprint 0 first
#   PROJECT="Boekkring" scripts/create_issues.sh --sprint 0   # also add them to the Project
#   DRY_RUN=1 scripts/create_issues.sh --sprint 0             # print, create nothing
#
# Issues are created in sprint order, so sprint 0 gets the lowest numbers (#1, #2, ...).
# Each issue gets the labels story, epic-N, its priority (M/S/C) and sprint-N (or phase-2).
# Needs the GitHub CLI: `gh auth login`; with PROJECT also `gh auth refresh -s project`.
# Safe to run again: stories that already have an issue are skipped.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
only_sprint=""
[[ "${1:-}" == "--sprint" ]] && only_sprint="${2:?sprint number}"
dry="${DRY_RUN:-}"

label() { # name colour description
  [[ -n "$dry" ]] && return 0
  gh label create "$1" --color "$2" --description "$3" --force >/dev/null
}
if [[ -z "$dry" ]]; then
  gh auth status >/dev/null 2>&1 || { echo "✗ Run gh auth login first." >&2; exit 1; }
fi

# Every label the backlog and the board use, created before any issue needs it.
label story 0E8A16 "One BMAD story = one issue = one PR"
label M B60205 "Must: MVP"; label S FBCA04 "Should"; label C C5DEF5 "Could"
label bug D73A4A "Something does not work as the story says"
label process 5319E7 "Rules, CI, AGENTS.md, BMAD setup"
label blocked B60205 "Waiting on something outside this story"
label needs-po FBCA04 "Waiting for a PO decision or kickoff confirmation"
label ready 0E8A16 "PO checked the Definition of Ready"
label phase-2 EDEDED "After the MVP"
python3 - <<'PY' | while IFS=$'\t' read -r kind name; do
import csv
rows = list(csv.DictReader(open("docs/product/backlog.csv", encoding="utf-8")))
for e in sorted({r["epic"] for r in rows}, key=lambda x: int(x.split("-")[1])):
    print(f"epic\t{e}")
for s in sorted({r["sprint"] for r in rows if r["sprint"]}, key=int):
    print(f"sprint\tsprint-{s}")
PY
  if [[ "$kind" == epic ]]; then label "$name" BFD4C8 "Epic ${name#epic-}"; else label "$name" 1D76DB "Planned for ${name/-/ }"; fi
done

python3 - "$only_sprint" <<'PY' | while IFS=$'\t' read -r key title labels body_file; do
import csv, sys, tempfile
only = sys.argv[1]
rows = list(csv.DictReader(open("docs/product/backlog.csv", encoding="utf-8")))
rows.sort(key=lambda r: int(r["sprint"]) if r["sprint"] else 999)   # stable: backlog order inside a sprint
for r in rows:
    if only and r["sprint"] != only:
        continue
    ac = "\n".join(f"- [ ] {a}" for a in r["acceptance_criteria"].split(" | "))
    body = (f"**Story key:** `{r['key']}`\n\n{r['story']}\n\n### Acceptance criteria\n{ac}\n\n"
            f"**Screen:** {r['screen'] or '—'} · **Brief:** {r['brief'] or '—'} · **Depends on:** {r['depends_on'] or '—'} · "
            f"**Planned sprint:** {r['sprint'] or 'phase 2'}\n\n"
            f"Branch: `story/{r['key']}` · Start with `scripts/start-story.sh {r['key']}`. "
            f"The SM adds the full story file at the start of the sprint, before work starts.")
    f = tempfile.NamedTemporaryFile("w", delete=False, suffix=".md", encoding="utf-8"); f.write(body); f.close()
    sprint_label = f"sprint-{r['sprint']}" if r["sprint"] else "phase-2"
    labels = ",".join(["story", r["epic"], r["priority"], sprint_label])
    print("\t".join([r["key"], r["title"], labels, f.name]))
PY
  if [[ -n "$dry" ]]; then echo "would create  $title  [$labels]"; rm -f "$body_file"; continue; fi
  if gh issue list --state all --search "\"$key\" in:body" --json number --jq 'length' </dev/null | grep -qv '^0$'; then
    echo "skip  $key (exists)"; rm -f "$body_file"; continue
  fi
  args=(--title "$title" --label "$labels" --body-file "$body_file")
  [[ -n "${PROJECT:-}" ]] && args+=(--project "$PROJECT")
  url="$(gh issue create "${args[@]}" </dev/null)" && echo "created  ${url##*/}  $title"
  rm -f "$body_file"
done
