# Story 4.4: ISBN validation and conversion

Status: ready-for-dev

GitHub issue: #16 · Epic 4: Catalog data and book lookup · Priority: M · Sprint: 0

## Story

As a developer, I want ISBN-10/13 validation and 10→13 conversion, so that lookups and duplicates use one format.

## Acceptance Criteria

1. Check digits validated; hyphens and spaces ignored
2. Unit tests with valid and invalid examples

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #16 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Check digits validated; hyphens and spaces ignored
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: Unit tests with valid and invalid examples
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/4-4-isbn-utils/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #16`

## Dev Notes

### Depends on
- 1.2 — Create the application skeleton (`1-2-project-skeleton`, sprint 0)
- 1.15 — Configure the verify-before-commit gate (`1-15-verification-gate`, sprint 0): without it `scripts/verify-story.sh` refuses this story's code

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: S-08)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 4)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: — (no UI screen)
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
