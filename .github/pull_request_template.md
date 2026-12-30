## Story

Closes #<!-- issue number -->
Story file: `_bmad-output/implementation-artifacts/<!-- e.g. 2-3-condition-grading.md -->`

## What changed

<!-- 2–5 bullets. What a reviewer needs to know. -->

## How to test

<!-- Steps or commands. Include test data if needed. -->

## Screenshots (UI changes)

<!-- Before / after. Delete if not a UI change. -->

## Checklist

- [ ] Branched from an up-to-date `main`
- [ ] All acceptance criteria in the story are met
- [ ] BMAD code-review run as self-review; findings fixed or explained below
- [ ] Story file updated (tasks, Dev Agent Record, File List, `Status: review`)
- [ ] `sprint-status.yaml` NOT edited in this PR
- [ ] No secrets, real customer data or unexplained new dependencies

## AI tools and verification

| Role | Tool |
|---|---|
| Implementation (`AI-Impl`) | <!-- e.g. claude-code --> |
| Tests + browser testing (`AI-Test`) | <!-- e.g. codex — must differ --> |

Evidence: `_bmad-output/test-evidence/<story-key>/report.md` · Result: PASS

- [ ] Kickoff filled in in the story file and posted in the issue; no open question left
- [ ] Tests written by the TEST tool before implementation and locked; IMPL tool did not change them
- [ ] TEST tool tested in its browser at xs/sm/md/lg/xl/xxl; screenshots attached below for UI changes
- [ ] Every commit was made after `scripts/verify-story.sh` (no `--no-verify`)

<!-- Anything the reviewer should look at more closely? -->

## Notes for the reviewer

<!-- Open questions, trade-offs, follow-up stories. -->
