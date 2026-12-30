# Story 5.5: KVK and BTW id validators

Status: ready-for-dev

GitHub issue: #17 · Epic 5: Seller onboarding · Priority: M · Sprint: 0

## Story

As a developer, I want validators for KVK (8 digits) and Dutch BTW id (NL + 9 digits + B + 2 digits), so that errors are caught early.

## Acceptance Criteria

1. Clear error messages from the Onboarding board
2. Unit tests for valid and invalid formats

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #17 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Clear error messages from the Onboarding board
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: Unit tests for valid and invalid formats
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/5-5-kvk-btw-validators/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #17`

## Dev Notes

### Depends on
- 1.2 — Create the application skeleton (`1-2-project-skeleton`, sprint 0)
- 1.15 — Configure the verify-before-commit gate (`1-15-verification-gate`, sprint 0): without it `scripts/verify-story.sh` refuses this story's code

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: S-02)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 5)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: Onboarding
- Legal: `docs/legal/compliance.md` where the story touches personal data, money or sellers
- Rules: `AGENTS.md` (sections 2–4)

### PO decisions that touch this story
- None

### Notes
- Commands: `AGENTS.md` section 5 (filled in by story 1.2). Do not invent others; ask the TL.
- Prepared from `epics.md` by the SM for sprint 0. The developer may refine tasks in the kickoff.

## Dev Agent Record

### Agent Model Used

### Debug Log References

### Completion Notes List

### File List

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-30: Depends on 1.15 as well (verification gate).
