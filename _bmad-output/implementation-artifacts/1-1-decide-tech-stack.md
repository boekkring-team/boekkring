# Story 1.1: Decide the tech stack (ADR-0002)

Status: review

GitHub issue: #1 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a team lead, I want an accepted ADR for framework, database, search, payments and hosting, so that every AI tool and developer builds on the same choices.

## Acceptance Criteria

1. ADR-0002 is Accepted and merged
2. ~~AGENTS.md section 5 lists the real install, run, lint, type-check and test commands~~ Moved to story 1.2 (kickoff answer 2)
3. Payment provider is Stripe Connect with embedded onboarding (PO 14 Dec)

## Tasks / Subtasks

- [x] Kickoff filled in below and confirmed by the PO/TL in issue #1
- [x] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code — N/A: docs-only, reviewed instead
- [x] AC1: ADR-0002 is Accepted and merged (Accepted in this PR; merged when the PR is merged)
  - [x] TEST tool: acceptance test that proves AC1 — N/A: docs-only, reviewed instead
  - [x] IMPL tool: `docs/adr/0002-tech-stack.md` set to Accepted with deciders and date
- [x] AC2: moved to story 1.2 (kickoff answer 2)
  - [x] TEST tool: acceptance test that proves AC2 — N/A: moved to story 1.2
  - [x] IMPL tool: ADR-0002 keeps the planned commands table for story 1.2
- [x] AC3: Payment provider is Stripe Connect with embedded onboarding (PO 14 Dec)
  - [x] TEST tool: acceptance test that proves AC3 — N/A: docs-only, reviewed instead
  - [x] IMPL tool: Payments row in ADR-0002
- [ ] TEST tool: review the ADR against the ACs, evidence in `_bmad-output/test-evidence/1-1-decide-tech-stack/report.md`, then `scripts/verify-story.sh --tester codex`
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

## Kickoff

**Developer:** @Abdulkadir-odaci   **Implementation tool:** claude-code   **Test tool:** codex

### Goal in my own words
After this story everyone knows which framework, database, ORM, search, job runner,
payment integration and hosting we use, and why. Story 1.2 can then create the skeleton
without anyone guessing.

### Acceptance criteria → how I will prove each one
| AC | My understanding | Proof (docs-only story: reviewed by the TEST tool) |
|---|---|---|
| AC1 | ADR-0002 has Status: Accepted, deciders and date, and is merged to main | The ADR file and the merged PR |
| AC2 | Moved to story 1.2 (answer 2) | Story 1.2 fills AGENTS.md §5 with the real commands |
| AC3 | Payments: Stripe Connect with embedded onboarding | Payments row in ADR-0002 |

### Browser test plan (written by the TEST tool)
- Not applicable: no UI and no running app in this story. The TEST tool reviews the ADR
  against the acceptance criteria and records the result in
  `_bmad-output/test-evidence/1-1-decide-tech-stack/report.md`.

### Out of scope
- Creating the app skeleton, `package.json` or CI commands (stories 1.2, 1.3–1.5, 1.15).
- AGENTS.md §5 commands (moved to story 1.2).
- Choosing the email provider (story 1.10) and error tracking details (story 1.9).
- Setting up the Hetzner server and Coolify (staging deploy story).

### What I read before starting
- [x] Changes on main since my last story (`scripts/start-story.sh` output)
- [x] Epic 1 and the MVP brief
- [x] `docs/architecture/architecture-draft.md`, ADR-0001, ADR-0003
- [x] Design screen(s): none (no UI)
- [x] Stories this one depends on: none

### Questions for PO / TL
1. Do you accept the proposed stack (Next.js + TypeScript, PostgreSQL, Prisma, pg-boss,
   Better Auth, Stripe Connect embedded, Hetzner Cloud + Coolify)? Anything you want changed?
2. AC2 asks for the *real* commands in AGENTS.md §5, but they only work once story 1.2
   creates `package.json`. Should 1.1 add them as planned commands, or should AC2 move to 1.2?
3. Hosting: Hetzner Cloud (Germany): one CX23 with Coolify for development and staging
   (~€6/month), then a managed database for production. Acceptable?
4. ORM: Drizzle or Prisma?

### Answers (agreed in issue #1; the PR reviewer confirms answers 2 and 4)
1. Stack accepted (@ysohret, @mstfsrts, @MustafaKiran confirmed in #1).
2. AC2 moves to story 1.2: the real commands go into AGENTS.md §5 when 1.2 creates
   `package.json`. AGENTS.md says not to invent commands, so 1.1 does not list commands
   that cannot run yet. ADR-0002 keeps the planned commands table.
3. Hetzner Cloud + Coolify accepted (@ysohret: "Acceptable" and "Confirmed" in #1).
4. Prisma (team choice). Search (`pg_trgm`, full-text) and money reports use raw SQL
   through `$queryRaw`.

### Sign-off
- [x] Understanding confirmed by PO/TL: @ysohret, 2026-12-29, https://github.com/boekkring-team/boekkring/issues/1#issuecomment-8200352683

## Dev Agent Record

### Agent Model Used
- IMPL: claude-code (Claude Opus 5.5)

### Debug Log References

### Completion Notes List
- ADR-0002 written and set to Accepted: Next.js 16 + TypeScript, PostgreSQL 16 + Prisma,
  PostgreSQL full-text + pg_trgm search, pg-boss jobs, Better Auth, Stripe Connect embedded
  onboarding, Vitest + Playwright, Hetzner Cloud + Coolify (phase 1), managed PostgreSQL
  for production (phase 2).
- AC2 moved to story 1.2 (kickoff answer 2); no commands added to AGENTS.md §5.
- Docs-only story: no production code and no tests to lock; the TEST tool reviews instead.

### File List
- `docs/adr/0002-tech-stack.md` (rewritten, Accepted)
- `_bmad-output/implementation-artifacts/1-1-decide-tech-stack.md` (kickoff, answers, status)
- `_bmad-output/test-evidence/1-1-decide-tech-stack/report.md` (written by the TEST tool)

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-29: Kickoff confirmed in #1; ADR-0002 Accepted; AC2 moved to 1.2; Status: review.
