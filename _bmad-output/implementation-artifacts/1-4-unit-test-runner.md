# Story 1.4: Add the unit test runner

Status: review

GitHub issue: #4 · Epic 1: Foundation and developer setup · Priority: M · Sprint: 0

## Story

As a developer, I want unit tests that run locally and in CI, so that the test tool can write failing tests first.

## Acceptance Criteria

1. One sample unit test runs locally and in CI
2. Coverage report is printed in CI

## Tasks / Subtasks

- [x] Kickoff filled in below and posted as a comment in issue #4 (no confirmation needed, ADR-0004)
- [x] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [x] AC1: One sample unit test runs locally and in CI
  - [x] TEST tool: acceptance test that proves AC1
  - [x] IMPL tool: implementation until that test passes
- [x] AC2: Coverage report is printed in CI
  - [x] TEST tool: acceptance test that proves AC2
  - [x] IMPL tool: implementation until that test passes
- [x] TEST tool: all tests run, evidence in `_bmad-output/test-evidence/1-4-unit-test-runner/report.md`, then `scripts/verify-story.sh --tester <tool>`
- [ ] Story `Status: review`, commit, push, PR with `Closes #4`

## Dev Notes

### Depends on
- 1.2 — Create the application skeleton (`1-2-project-skeleton`, sprint 0)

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

- Vitest leaves fully covered files out of the coverage table when an AI tool runs it, so `page.tsx` was missing. Fixed with `skipFull: false` in `vitest.config.mts`.
- `tests/process` has 23 `FileNotFoundError` errors on the developer's Windows PC. The same 23 occur on an untouched copy of `main` (ce1876b); not caused by this story.

### Completion Notes List

- Local part done: `pnpm test` fails when there are no tests; `pnpm test:coverage` prints a table with every file in `src/`. No minimum percentage.
- New dev dependency `@vitest/coverage-v8` 5.1.2 (same version as Vitest), needed to measure coverage.
- CI: PR #66 (merged) installs Node, pnpm and the dependencies. This story sets `UNIT_CMD="pnpm test:coverage"` in `scripts/checks.env`, so the "Build and test" job and `verify-story.sh` run the unit test and print the coverage table. The CI part of AC1 and AC2 is proven by this story's own PR run.

### File List

- New (TEST tool): `src/app/page.test.tsx`, `tests/test_unit_runner.py`
- Changed: `package.json`, `pnpm-lock.yaml`, `vitest.config.mts`, `scripts/checks.env` (`UNIT_CMD` only), this story file

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-30: Kickoff drafted; status in-progress.
- 2026-12-30: Tests locked; local test runner and coverage implemented. CI part open.
- 2026-12-30: PR #66 merged into the branch; `UNIT_CMD` set.

## Kickoff

**Developer:** @MustafaKiran   **Implementation tool:** claude-code   **Test tool:** codex

### Goal in my own words
After this story, a developer can run one real unit test with `pnpm test`, and CI runs the
same test on every pull request and prints how much of the code is covered. From then on,
the TEST tool can write failing unit tests first, and a failing unit test makes CI fail.

### Acceptance criteria → how I will prove each one
| AC | My understanding | Test that proves it |
|---|---|---|
| AC1 | One small unit test of the existing home page (`src/app/page.tsx`) passes with `pnpm test` and in the CI job "Build and test". With no tests, or with a failing test, the command fails | Acceptance test: `pnpm test` exits 0 and reports at least 1 test; in a temporary copy, a deliberately failing test makes it exit non-zero, and so does removing all tests. For CI: a link to the PR's CI run whose log shows the test |
| AC2 | The CI log shows a coverage table for `src/`. No minimum percentage yet | Acceptance test: the command in `UNIT_CMD` exits 0 and prints a coverage table that lists `page.tsx`. For CI: the same table in the log of the PR's CI run |

### Planned changes
- TEST tool: the sample test in `src/app/`, and the acceptance tests in `tests/`.
- IMPL tool: remove `passWithNoTests` from `vitest.config.mts`, add coverage settings and a
  `test:coverage` script, and set `UNIT_CMD` in `scripts/checks.env`.
- New dev dependency: `@vitest/coverage-v8`, the same version as Vitest. Vitest needs it to
  measure coverage.
- CI needs Node, pnpm and an install step before it can run any of this: see question 1.

### Browser test plan (written by the TEST tool)
- AC1 and AC2 are command-line checks. Run `pnpm test` and expect the home page
  sample to pass. In isolated copies, expect a failed assertion and an empty suite
  each to exit non-zero. Run `pnpm test:coverage` and expect a numeric coverage
  row for `page.tsx`. CI checks await question 1.
- After implementation, smoke-test the unchanged local home page with Playwright MCP
  at xs 360, sm 390, md 768, lg 1024, xl 1280 and xxl 1440. Expect one Boekkring
  heading and the Dutch introduction without clipping or horizontal scrolling.
- Reload twice and expect no duplicate content. Disable JavaScript and check that
  the text still renders. Zoom to 200% at xl and check wrapping. Tab through the
  page and check for focus traps. The placeholder has no form or action controls.
- Save `home-<size>.png` for each width and `report.md` under
  `_bmad-output/test-evidence/1-4-unit-test-runner/`. Browser automation belongs to 1.5.

### Out of scope
- Lint and type-check in CI (1.3), browser tests (1.5), the complete verification gate (1.15)
- A minimum coverage percentage
- Tests for features that do not exist yet

### What I read before starting
- [ ] Changes on main since my last story (`scripts/start-story.sh` output)
- [ ] Epic for this story (`epics.md`, Story 1.4); no PRD exists yet
- [ ] Architecture / ADRs that apply (ADR-0002, ADR-0003, ADR-0004)
- [x] Design screen(s): none
- [ ] Stories this one depends on: 1.2 (merged in PR #30)

### Questions for PO / TL
1. **CI file.** Both criteria need Node, pnpm and `pnpm install` in `.github/workflows/ci.yml`,
   but AGENTS.md §3 keeps `.github/` changes out of story PRs. Stories 1.3 and 1.5 need the
   same setup. **Proposal:** one small `process/` PR adds it first, for all three stories.
   Who opens it: @aademey (1.3) or me? I hold back the CI part, including `UNIT_CMD`, until
   this is answered: setting `UNIT_CMD` before CI has pnpm would make CI fail.
   **Answer (2026-12-30):** @MustafaKiran opened it as PR #66; @ysohret approved it and it is merged.
2. **`scripts/checks.env`.** Story 1.15 fills this file, but CI takes its commands from it.
   **Default:** this story sets only `UNIT_CMD`; 1.15 checks all commands together.

For question 2 I use the default unless someone objects in the issue.
