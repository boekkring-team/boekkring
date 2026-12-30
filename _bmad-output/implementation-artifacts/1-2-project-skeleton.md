# Story 1.2: Create the application skeleton

Status: ready-for-dev

GitHub issue: #2 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a developer, I want the app to start locally with one documented command, so that everyone runs the same thing.

## Acceptance Criteria

1. Given a fresh clone, When I run the install and run commands, Then a placeholder home page loads
2. README lists the steps
3. AGENTS.md section 5 lists the real install, run, lint, type-check and test commands, and they run (moved from story 1.1, see issue #1)

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #2 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Given a fresh clone, When I run the install and run commands, Then a placeholder home page loads
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: README lists the steps
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC3: AGENTS.md section 5 lists the real install, run, lint, type-check and test commands, and they run
  - [ ] TEST tool: acceptance test that proves AC3
  - [ ] IMPL tool: fill AGENTS.md §5 from the planned commands in ADR-0002
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-2-project-skeleton/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #2`

## Dev Notes

### Depends on
- 1.1 — Decide the tech stack (ADR-0002) (`1-1-decide-tech-stack`, sprint 0)

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: —)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 1)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: — (no UI screen)
- Legal: `docs/legal/compliance.md` where the story touches personal data, money or sellers
- Rules: `AGENTS.md` (sections 2–4)

### PO decisions that touch this story
- None

### Notes
- Commands in `AGENTS.md` section 5 are TBD until story 1.1 is merged. Do not invent them; ask the TL.
- Prepared from `epics.md` by the SM for sprint 0. The developer may refine tasks in the kickoff.

## Dev Agent Record

### Agent Model Used

### Debug Log References

### Completion Notes List

### File List

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
