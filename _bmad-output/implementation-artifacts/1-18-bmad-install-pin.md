# Story 1.18: Install and pin BMAD with all team tools

Status: ready-for-dev

GitHub issue: #14 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a team lead, I want BMAD (BMM + Test Architect) installed once for all AI tools and pinned to one version, so that everyone runs the same workflows.

## Acceptance Criteria

1. _bmad/ and tool folders committed
2. Command table in docs/team/bmad-rehberi.md matches the installed version

## Tasks / Subtasks

- [ ] Kickoff filled in below and confirmed by the PO/TL in issue #14
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: _bmad/ and tool folders committed
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: Command table in docs/team/bmad-rehberi.md matches the installed version
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-18-bmad-install-pin/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #14`

## Dev Notes

### Depends on
- None

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: Process)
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
