# Story 16.1: Compliance register and legal review

Status: ready-for-dev

GitHub issue: #18 · Epic 16: Legal and regulatory compliance (NL/EU) · Priority: M · Sprint: 0

## Story

As a team lead, I want docs/legal/compliance.md kept current and reviewed by a Dutch lawyer and accountant, so that we know which law each feature satisfies.

## Acceptance Criteria

1. Each law lists the stories that implement it
2. Lawyer and accountant sign-off recorded before launch

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #18 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Each law lists the stories that implement it
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: Lawyer and accountant sign-off recorded before launch
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/16-1-compliance-register/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #18`

## Dev Notes

### Depends on
- None

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: Legal)
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 16)
- Architecture: `docs/architecture/architecture-draft.md`, `data-model.md`, `algorithms.md`, `flows.md`
- Decisions: every ADR in `docs/adr/` (ADR-0002 tech stack is decided by story 1.1)
- UX: `docs/ux/design-reference.md`, `docs/ux/responsive.md` · design screen: — (no UI screen)
- Legal: `docs/legal/compliance.md` where the story touches personal data, money or sellers
- Rules: `AGENTS.md` (sections 2–4)

### PO decisions that touch this story
- #43 Hukukçu ve muhasebeci kim, ne zaman inceleyecek? (`docs/legal/compliance.md`) — needed by Sprint 0 — open
- #44 Boekkring'in şirket yapısı ve büyüklüğü (mikro/küçük işletme muafiyetleri buna bağlı) — needed by Sprint 0 — open
- #45 Bir anlaşmazlık çözüm kuruluşuna (Geschillencommissie vb.) gönüllü katılım — needed by Sprint 6 — open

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
