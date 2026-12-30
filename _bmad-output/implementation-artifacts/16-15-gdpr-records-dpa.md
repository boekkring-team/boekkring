# Story 16.15: GDPR processing register and processor agreements

Status: ready-for-dev

GitHub issue: #19 · Epic 16: Legal and regulatory compliance (NL/EU) · Priority: M · Sprint: 0

## Story

As a team lead, I want a register of processing activities and signed data processing agreements with every processor, so that personal data use is lawful and documented.

## Acceptance Criteria

1. Register lists purposes, legal bases, retention per data type
2. DPAs with payment, hosting, email, search and analytics providers; DPIA screening done

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #19 (no confirmation needed, ADR-0004)
- [ ] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [ ] AC1: Register lists purposes, legal bases, retention per data type
  - [ ] TEST tool: acceptance test that proves AC1
  - [ ] IMPL tool: implementation until that test passes
- [ ] AC2: DPAs with payment, hosting, email, search and analytics providers; DPIA screening done
  - [ ] TEST tool: acceptance test that proves AC2
  - [ ] IMPL tool: implementation until that test passes
- [ ] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/16-15-gdpr-records-dpa/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #19`

## Dev Notes

### Depends on
- 1.1 — Decide the tech stack (ADR-0002) (`1-1-decide-tech-stack`, sprint 0)

### Sources to read first
- MVP brief: `docs/product/boekkring-mvp-brief.md` (brief section: GDPR (AVG))
- Epic and story list: `_bmad-output/planning-artifacts/epics.md` (Epic 16)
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
