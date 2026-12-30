# AGENTS.md — instructions for every AI coding agent

This file is the single source of truth for AI agents working in this repo
(Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI, and others).
`CLAUDE.md` only imports this file. Do not create tool-specific copies of these rules.

## 1. Project

**Boekkring** is a marketplace where registered second-hand book vendors (KVK + BTW id
required) sell to readers in the Netherlands. One login for everyone; a user opens a
bookshop from the profile menu. Source of truth for scope:
`docs/product/boekkring-mvp-brief.md` → BMAD PRD and epics in `_bmad-output/planning-artifacts/`.

## 2. How work flows (BMAD + GitHub)

Every change belongs to a **story** in `_bmad-output/implementation-artifacts/`.
One story = one branch = one pull request. Never implement work that has no story.

### 2.1 Start protocol (no code before step 4 is done)

1. The human runs `scripts/start-story.sh <key>`. It pulls the latest `main`, shows
   what changed since their last story, checks the story is `ready-for-dev` and
   creates the branch. If you are asked to start a story and this has not been run,
   run it or ask the human to.
2. **Read before acting:** the story file; its epic; the PRD section; the
   architecture and every ADR in `docs/adr/`; the design screen linked in the story;
   the story files it depends on; and the commits listed by `start-story.sh`.
3. **Kickoff:** fill the *Kickoff* section of the story file
   (`docs/team/story-kickoff-template.md`): goal in your own words, each acceptance
   criterion mapped to the test that will prove it, out of scope, open questions.
   Ambiguity is a question, never an assumption.
4. **Show the kickoff to the human you work for** and start when they say so. They post it,
   with the questions, as a comment on the GitHub issue. Nobody else has to confirm it
   (ADR-0004): the approval that counts is the pull-request review (2.4). If a question
   decides what to build, do not build that part until it is answered in the issue.

### 2.2 Two tools, two roles — the coding tool never tests its own code

Each story uses two **different** AI tools, chosen in the kickoff. The human tells you
your role; if they did not, ask before doing anything.

| Role | Does | Must not |
|---|---|---|
| **TEST** | 1) Before any code: writes the acceptance tests (unit/integration and browser tests at every viewport) from the acceptance criteria (BMAD TEA `atdd` if installed) and a browser test plan, then runs `scripts/test-lock.sh lock`. 2) After implementation: runs every test, then opens the app **in its own browser** (Playwright MCP) and tests it like a user at all six viewports, following `docs/team/browser-testing.md`; saves screenshots and `report.md` in `_bmad-output/test-evidence/<key>/`; on any failure writes `Result: FAIL` and hands back to IMPL. 3) When everything passes: `scripts/verify-story.sh --tester <tool>`. | Change production code |
| **IMPL** | Writes production code until the locked tests pass (BMAD dev workflow); follows the linked design screen and `docs/ux/responsive.md`; updates tasks, *Dev Agent Record*, *File List* | Create, change or delete test files (`scripts/test-lock.sh verify` catches it). If a test looks wrong, stop and tell the human; the TEST tool decides |

### 2.3 Nothing is committed before it is verified

- **Do not run `git commit` until `scripts/verify-story.sh` has passed** on exactly the
  current content. The pre-commit hook refuses otherwise; never use `--no-verify`
  (CI detects it through the `Verified-Tree` trailer and rejects the PR).
- Red (failing) tests are **not** committed. They stay in the working tree until the
  implementation makes them pass and the TEST tool has verified the story.
- One verification = one commit. Any later change (review feedback, a fix) goes
  through the same loop: IMPL changes → TEST re-tests → verify → commit.
- The hooks add three trailers to every commit: `AI-Impl: <tool>`, `AI-Test: <tool>`,
  `Verified-Tree: <hash>`. Tool names: `claude-code`, `codex`, `cursor`, `copilot`,
  `gemini` (`AI-Impl: none` if a human wrote the code; `AI-Test` is never `none`).

### 2.4 Finish

1. Story file `Status: review`, verified, committed, pushed; open the PR with the
   template filled in (screenshots from the evidence folder for UI changes).
2. CI re-runs everything and checks the trailers, the evidence and that the story file has a kickoff.
3. One human teammate, anyone except the author, reviews and approves; then squash merge.
   No other approval is needed.
4. If `main` moved on, update the branch with a **merge** (`git merge origin/main` or
   GitHub's "Update with merge commit"), never a rebase: rebased commits no longer
   match their `Verified-Tree` and CI rejects them.
5. Do not push again only to set `Status: done`; the sync workflow does that on `main`.

## 3. Hard rules for agents

- **Do not edit `_bmad-output/implementation-artifacts/sprint-status.yaml`** on a
  feature branch. It is regenerated on `main` by `scripts/sync_sprint_status.py`.
  Set the status inside your own story file instead.
- Do not edit another developer's story file unless the story says so.
- Do not push to `main`, force-push shared branches, or rewrite published history.
- Do not change `AGENTS.md`, `.github/`, CI or branch rules in a story PR;
  those changes get their own PR labelled `process`.
- Never commit secrets, `.env` files, real customer data, IBANs, KVK/BTW numbers of
  real companies, or API keys. Use `.env.example` with placeholder values.
- Do not invent build/test commands. If section 5 says TBD, ask the human.
- Do not add a dependency without saying why in the PR description.
- Keep diffs focused on the story. Unrelated refactors go in a separate story.

## 4. Domain rules that code must respect

These come from the MVP brief; tests should encode them.

- **Condition is computed, never chosen.** Grades: Like New, Very Good, Good,
  Acceptable. "No visible flaws" is exclusive and gives Like New. Otherwise the worst
  ticked item decides, and **any 3 or more ticked items drop the grade one level**
  (never below Acceptable). The dust-jacket item only exists for hardcovers. The free
  text note never changes the grade. Checklist rules are versioned; each listing keeps
  the rule version it was graded with.
- **One book page per edition (ISBN).** An existing ISBN always joins the existing page.
- **Book lookup order:** Boekkring DB → ISBNdb → Google Books / Open Library → manual form
  (manual books are flagged for admin duplicate review). Save external results to the DB.
- **Offer order on a book page:** best grade first, then lowest total price
  (price + shipping). A toggle switches to lowest total price first.
- **Money:** store amounts as integer cents. Commission defaults to 10% and is
  configurable (default + optional per-shop rate); store the rate used on each order.
- **Disputes and payouts:** 30-day dispute window; payout released 30 days after delivery.
- **Sellers:** businesses only. KVK = 8 digits. BTW id = `NL` + 9 digits + `B` + 2 digits.
  Changing KVK, BTW id or IBAN after approval puts the shop back in review and pauses payouts.
- **Admin actions are logged** (who, what, when, before, after) and the log is append-only.
- **Legal rules (NL/EU)**, see `docs/legal/compliance.md`; never weaken them without a
  lawyer-approved change to that file:
  - Every offer and shop page shows the seller is a business, with its legal details.
  - Buyers can withdraw within 14 days after receipt (separate from problem reports);
    refunds within 14 days incl. standard shipping.
  - Every restriction of a listing, shop or account sends a statement of reasons with
    an appeal link; shop termination needs ≥ 30 days' notice; seller-terms changes ≥ 15 days.
  - Ranking uses only the documented parameters (`algorithms.md`); no hidden paid ranking.
  - Prices shown incl. VAT; no "was" price without the lowest price of the prior 30 days.
  - Invoices follow the seller's VAT scheme (margin scheme shows no VAT; books 9%).
  - Personal data only for documented purposes; retention enforced; no tracking cookies
    without consent.

## 5. Commands

> Stack: ADR-0002. Setup (Node and pnpm versions): README, "Run locally".

| Task | Command |
|---|---|
| Install | `pnpm install --frozen-lockfile` |
| Run locally | `pnpm dev` |
| Lint + format | `pnpm lint && pnpm format:check` |
| Type-check | `pnpm typecheck` |
| Unit tests | `pnpm test` |
| E2E tests (all viewports) | `pnpm test:e2e` |
| Verify before commit | `scripts/verify-story.sh --tester <tool>` (reads `scripts/checks.env`) |

## 6. Conventions

- Branch: `story/<epic>-<story>-<short-slug>` (e.g. `story/2-3-condition-grading`),
  `fix/<short-slug>`, `chore/<short-slug>`.
- Commits: Conventional Commits with the story key; the hooks add the trailers:
  ```
  feat(listing): compute grade from checklist [2-3]

  AI-Impl: claude-code
  AI-Test: codex
  Verified-Tree: 4b825dc6…
  ```
- Language: code, comments, commit messages and story files in English.
- Architecture decisions: add an ADR in `docs/adr/` (copy the template).
- UI: follow `docs/ux/design-reference.md` (tokens, components, the design canvas)
  and `docs/ux/responsive.md` (360–1440 px; phone designs where they exist).
- Data and logic: follow `docs/architecture/` (data model, algorithms, flows) and the
  BMAD architecture document once it exists.
