# Story 1.1: Decide the tech stack (ADR-0002)

Status: ready-for-dev

GitHub issue: #1 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a team lead, I want an accepted ADR for framework, database, search, payments and hosting, so that every AI tool and developer builds on the same choices.

## Acceptance Criteria

1. ADR-0002 is Accepted and merged
2. AGENTS.md section 5 lists the real install, run, lint, type-check and test commands
3. Payment provider is Stripe Connect with embedded onboarding (PO 14 Dec)

## Tasks / Subtasks

- [ ] Kickoff filled in below and confirmed by the PO/TL in issue #1
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: ADR-0002 is Accepted and merged
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: AGENTS.md section 5 lists the real install, run, lint, type-check and test commands
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC3: Payment provider is Stripe Connect with embedded onboarding (PO 14 Dec)
  - [ ] TEST tool: acceptance test that proves AC3
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-1-decide-tech-stack/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #1`

## Dev Notes

### Depends on
- None

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: —)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 1)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: — (no UI screen)
- Legal: `docs/legal/compliance.md` where the story touches personal data, money or sellers
- Rules: `AGENTS.md` (sections 2–4)

### PO decisions that touch this story
- #1 Ödeme sağlayıcı: Mollie Connect mi, Stripe Connect mi? — needed by Sprint 0 — **answered:** Stripe Connect, embedded onboarding (PO, 14 Aralık)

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
