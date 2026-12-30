# Story 1.15: Configure the verify-before-commit gate

Status: ready-for-dev

GitHub issue: #28 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a team lead, I want scripts/checks.env filled with the real lint, type-check, unit and browser test commands and the hooks active for everyone, so that nothing untested can be committed.

## Acceptance Criteria

1. verify-story.sh runs every configured check and refuses on failure
2. A commit without verification is refused locally and rejected in CI (Verified-Tree)
3. CI build-test job runs the same commands

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #28 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: verify-story.sh runs every configured check and refuses on failure
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: A commit without verification is refused locally and rejected in CI (Verified-Tree)
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC3: CI build-test job runs the same commands
  - [ ] TEST tool: acceptance test that proves AC3
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-15-verification-gate/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #28`

## Dev Notes

### Depends on
- 1.3 — Run lint and type-check in CI (`1-3-ci-lint-typecheck`, sprint 0)
- 1.4 — Add the unit test runner (`1-4-unit-test-runner`, sprint 0)
- 1.5 — Add the end-to-end browser test runner (`1-5-e2e-test-runner`, sprint 0)

### Blocks
- 2.1, 4.4, 5.5 in sprint 0 and every code story outside epic 1 from sprint 1 on: `scripts/verify-story.sh` refuses their code while a command in `scripts/checks.env` is empty.

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: —)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 1)
- Gate: `scripts/verify-story.sh`, `scripts/checks.env`, `scripts/check_ai_roles.py`, `.githooks/`, `.github/workflows/ci.yml`, `docs/team/browser-testing.md`
- Decisions: every ADR in `docs/adr/`, most of all ADR-0002 (tools), ADR-0003 and ADR-0004
- Rules: `AGENTS.md` (sections 2–5)

### PO decisions that touch this story
- None

### Notes
- Commands: `AGENTS.md` section 5 (filled in by story 1.2). Use those; do not invent others.
- 1.3, 1.4 and 1.5 may already have filled their own line in `scripts/checks.env`. This story checks that all four work together, locally and in CI, and that a failure of each one stops the commit.
- AC3 changes `.github/workflows/ci.yml`, while `AGENTS.md` section 3 keeps CI changes out of story PRs. Settle this in the kickoff before coding: a separate `process/` PR, or an exception for this story as in story 1.2.
- The full device matrix is story 1.16 (sprint 1); here the browser command runs at the six viewports in `scripts/checks.env`.
- Moved from sprint 1 to sprint 0 on 2026-12-30. The developer may refine tasks in the kickoff.

## Dev Agent Record

### Agent Model Used

### Debug Log References

### Completion Notes List

### File List

## Change Log

- 2026-12-30: Story file created for sprint 0 (ready-for-dev).
