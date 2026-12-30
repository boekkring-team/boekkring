# Story 2.1: Implement the design tokens

Status: ready-for-dev

GitHub issue: #15 · Epic 2: Design system and app shell · Priority: M · Sprint: 0

## Story

As a developer, I want colours, type, radius and spacing as shared tokens, so that screens match the canvas.

## Acceptance Criteria

1. Tokens match the Style guide board
2. Text colours meet 4.5:1 contrast
3. Figtree for all UI text; Lora only on cover placeholders
4. Cream background #FBF6EF, sage buttons #4F7F66 (white text), deep green #3E6B55 for links and active states, orange accent #E8923A
5. Pill buttons (radius 999), cards radius 18, fields radius 12

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #15 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Tokens match the Style guide board
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: Text colours meet 4.5:1 contrast
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC3: Figtree for all UI text; Lora only on cover placeholders
  - [ ] TEST tool: acceptance test that proves AC3
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC4: Cream background #FBF6EF, sage buttons #4F7F66 (white text), deep green #3E6B55 for links and active states, orange accent #E8923A
  - [ ] TEST tool: acceptance test that proves AC4
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC5: Pill buttons (radius 999), cards radius 18, fields radius 12
  - [ ] TEST tool: acceptance test that proves AC5
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/2-1-design-tokens/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #15`

## Dev Notes

### Depends on
- 1.2 — Create the application skeleton (`1-2-project-skeleton`, sprint 0)
- 1.15 — Configure the verify-before-commit gate (`1-15-verification-gate`, sprint 0): without it `scripts/verify-story.sh` refuses this story's code

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: —)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 2)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: StyleGuide
- Legal: `docs/legal/compliance.md` where the story touches personal data, money or sellers
- Rules: `AGENTS.md` (sections 2–4)

### PO decisions that touch this story
- #42 Logo ve marka onayı (tasarımdaki renk ve yazı tipleri öneri) — needed by Sprint 0 — open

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
