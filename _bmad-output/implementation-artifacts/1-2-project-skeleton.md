# Story 1.2: Create the application skeleton

Status: review

GitHub issue: #2 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a developer, I want the app to start locally with one documented command, so that everyone runs the same thing.

## Acceptance Criteria

1. Given a fresh clone, When I run the install and run commands, Then a placeholder home page loads
2. README lists the steps
3. AGENTS.md section 5 lists the real install, run, lint, type-check and test commands, and they run (moved from story 1.1, see issue #1)

## Tasks / Subtasks

- [ ] Kickoff filled in below and posted as a comment in issue #2 (no confirmation needed, ADR-0004)
- [x] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [x] AC1: Given a fresh clone, When I run the install and run commands, Then a placeholder home page loads
  - [x] TEST tool: acceptance test that proves AC1
  - [x] IMPL tool: implementation until that test passes
- [x] AC2: README lists the steps
  - [x] TEST tool: acceptance test that proves AC2
  - [x] IMPL tool: implementation until that test passes
- [x] AC3: AGENTS.md section 5 lists the real install, run, lint, type-check and test commands, and they run
  - [x] TEST tool: acceptance test that proves AC3
  - [x] IMPL tool: fill AGENTS.md §5 from the planned commands in ADR-0002
- [x] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-2-project-skeleton/report.md`, then `scripts/verify-story.sh --tester <tool>`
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

IMPL: claude-code. TEST: codex.

### Debug Log References

- `next dev` writes its own block into AGENTS.md by default; switched off in `next.config.ts` (`agentRules`, `agentUpgrade`).
- Windows without long-path support cannot delete `node_modules` with a plain `shutil.rmtree`; the TEST tool fixed the test cleanup.

### Completion Notes List

- Next.js 16 App Router with strict TypeScript in `src/`; plain placeholder home page (`lang="nl"`, `h1` Boekkring). No database, i18n or design tokens.
- `pnpm test` and `pnpm test:e2e` pass with no tests yet (kickoff question 2); stories 1.4 and 1.5 add them.
- TypeScript stays on 6.0 and ESLint on 9: `eslint-config-next` and its plugins do not support TypeScript 7 and ESLint 10 yet.
- `scripts/checks.env` is unchanged (story 1.15), so `verify-story.sh` does not run these commands itself yet.
- AGENTS.md §5 changed under the exception in kickoff question 3.

### File List

- New: `.nvmrc`, `.prettierignore`, `.prettierrc.json`, `eslint.config.mjs`, `next.config.ts`, `package.json`, `playwright.config.ts`, `pnpm-lock.yaml`, `tsconfig.json`, `vitest.config.mts`
- New: `src/app/globals.css`, `src/app/layout.tsx`, `src/app/page.tsx`
- New (TEST tool): `tests/test_project_skeleton.py`, `_bmad-output/test-evidence/1-2-project-skeleton/`
- Changed: `.gitignore`, `AGENTS.md` (section 5 only), `README.md`, this story file

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-30: Kickoff, acceptance tests and application skeleton; status review.

## Kickoff

**Developer:** @ysohret   **Implementation tool:** claude-code   **Test tool:** codex

> Based on ADR-0002, accepted in PR #25 (Next.js 16, TypeScript, pnpm).

### Goal in my own words
After this story, anyone can clone the repo, follow the README, and see a placeholder
Boekkring home page in their browser. Everyone runs, lints, type-checks and tests the app
with the same commands, which are listed in AGENTS.md §5, so later stories build on a real app.

### Acceptance criteria → how I will prove each one
| AC | My understanding | Test that proves it |
|---|---|---|
| AC1 | On a clean clone, the install command and the single run command work without secrets or a database; `/` returns HTTP 200 with the placeholder | Smoke test: copy the files to an empty directory, run exactly the README commands, request `/`, check status 200 and an `h1` with "Boekkring". Plus a browser check at the 6 viewports |
| AC2 | README has a "Run locally" section with the prerequisites (Node and pnpm versions), install, run, and the local URL | Test checks that the section exists and lists the same commands the AC1 test runs |
| AC3 | AGENTS.md §5 has no TBD left, and every command in it exits successfully on a clean clone | Test reads the commands from the §5 table, compares them with the README, and runs each one |

### Browser test plan (written by the TEST tool)
- At each viewport below, open `http://localhost:3000/`, wait for the page to settle, and
  confirm the page loads without an error, the document title identifies Boekkring, and
  the visible page has one `h1` containing “Boekkring”. Capture a screenshot at each size.
- Viewports: 360×780, 390×844, 768×1024, 1024×768, 1280×800, and 1440×900.
- Edge cases: (1) reload `/` directly rather than navigating from another page; (2) at
  1280 px viewport width, set browser zoom to 200% and check the heading remains visible
  without horizontal scrolling; (3) use only the keyboard to reach and activate any
  interactive controls, confirming visible focus and that the page remains usable.

### Out of scope
- Running lint and type-check in CI (1.3); a sample unit test, coverage and CI (1.4); a browser smoke test in CI (1.5)
- Database and migrations (1.6), config and secrets (1.8), Mailpit (1.10), staging deploy (1.12), i18n (1.14)
- `scripts/checks.env` and the CI build-test job (1.15)
- Design tokens and real page layout (epic 2): the home page is a plain placeholder

### What I read before starting
- [x] Changes on main since my last story (`scripts/start-story.sh` output): #20 to #26
- [x] Epic for this story (`epics.md`, Story 1.2); no PRD exists yet
- [x] Architecture / ADRs that apply (`architecture-draft.md`, ADR-0002, ADR-0003, ADR-0004)
- [x] Design screen(s): none
- [x] Stories this one depends on: 1.1 (merged in PR #25)

### Questions for PO / TL
1. **Run command.** ADR-0002 plans `docker compose up -d db mailpit && pnpm db:migrate && pnpm dev`,
   but the database comes in 1.6 and Mailpit in 1.10. **Default:** in 1.2 the run command is
   `pnpm dev`; 1.6 and 1.10 extend it.
2. **Lint and test commands.** AC3 wants them to run now, while 1.3 to 1.5 add the runners.
   **Default:** 1.2 installs ESLint, Prettier, Vitest and Playwright with minimal config, so
   `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test` and `pnpm test:e2e` all run.
   The last two pass with no tests yet; 1.4 and 1.5 add the real tests and CI.
3. **AGENTS.md.** AC3 asks this story to change AGENTS.md §5, but AGENTS.md §3 says such
   changes get their own `process` PR. **Answer (@ysohret, 2026-12-30):** the 1.2 PR may
   change §5, as an exception for this story only. The PR reviewer confirms it.

For questions 1 and 2 I use the default unless someone objects here before the PR.
