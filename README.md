# Boekkring

Marketplace for second-hand book vendors in the Netherlands. Readers compare copies
from independent booksellers on one book page; every copy's condition is graded by the
same checklist.

## Start here

| You want to… | Read |
|---|---|
| Understand the product | `docs/product/boekkring-mvp-brief.md`, `docs/product/user-stories.md` |
| See the screens | `docs/ux/design-reference.md` (73 boards), `docs/ux/responsive.md` |
| Learn BMAD and your role | `docs/team/bmad-rehberi.md`, `docs/team/roller-ve-gorevler.md` |
| See flows, data model, algorithms | `docs/architecture/` |
| Test like a user in the browser | `docs/team/browser-testing.md` |
| Decisions the PO still owes | `docs/product/open-decisions.md` |
| Check every brief requirement is covered | `docs/product/traceability.md` |
| Legal duties (NL/EU) and where they are built | `docs/legal/compliance.md` |
| See all stories and sprints | `_bmad-output/planning-artifacts/epics.md`, `docs/product/sprint-plan.md` |
| Know how we work (humans) | `CONTRIBUTING.md` |
| Know the rules (AI agents) | `AGENTS.md` |
| Set up GitHub (owner, once) | `docs/team/github-setup.md` |
| Set up your AI tool | `docs/team/ai-tools.md` |
| See why we decided something | `docs/adr/` |

## Run locally

You need:

- Node.js 26 (active LTS, pinned in `.nvmrc`)
- pnpm 12.31.0 (pinned in `package.json`). Install it once with `npm install -g pnpm@12.31.0`

Then, in the repository folder:

- **Install:** `pnpm install --frozen-lockfile`
- **Run:** `pnpm dev`

Open <http://localhost:3000/>: you see the placeholder home page. Stop the app with Ctrl+C.
You need no database, `.env` file or secrets yet. The lint, type-check and test commands are
in `AGENTS.md` section 5.

## Repository layout

```
AGENTS.md                      rules for every AI coding agent (single source)
CLAUDE.md                      imports AGENTS.md for Claude Code
CONTRIBUTING.md                team workflow (Turkish)
_bmad/                         BMAD 6.12.4 install (never edit by hand; team rules in `_bmad/custom/`)
_bmad-output/
  planning-artifacts/          PRD, architecture, UX spec, epics.md
  implementation-artifacts/    story files + sprint-status.yaml (auto-synced)
  test-evidence/<story>/       TEST tool's report.md + screenshots per viewport
docs/
  product/                     brief, user stories, traceability, open decisions, sprint plan, backlog.csv, original PDF
  legal/                       compliance register (NL/EU law → stories), for lawyer review
  ux/                          screen reference, tokens, responsive rules
  architecture/                flows, data model, algorithms, architecture draft (Architect input)
  team/                        BMAD guide, roles, GitHub setup, AI tools, browser testing, kickoff template
  adr/                         architecture decision records
src/app/                       the Next.js app (placeholder home page)
scripts/
  start-story.sh               pull main, show what changed, check readiness, create branch
  test-lock.sh                 TEST tool locks its tests; IMPL tool can't change them
  verify-story.sh              the only way to make a change committable
  checks.env                   lint / type-check / unit / browser-test commands (story 1.15)
  check_ai_roles.py            CI: verified commits, different AI tools, evidence
  sync_sprint_status.py        story files → sprint-status.yaml
  create_issues.sh             backlog.csv → GitHub issues
.githooks/                     pre-commit, prepare-commit-msg, commit-msg, post-commit
.github/                       PR/issue templates, CODEOWNERS, CI, sprint-status sync
```

## First steps for the team

0. Everyone: read the team guide `docs/team/ekip-rehberi.md` (Turkish; also as `ekip-rehberi.html` and `.pdf`).
1. Owner: follow `docs/team/github-setup.md`.
2. BMAD is already installed and pinned (story 1.18); do not install it yourself. To repeat
   the same install: `npx bmad-method@6.12.4 install --modules bmm,tea --tools claude-code,codex`.
   Everyone: install `uv` (the BMAD skills need it), then `git config --global user.github <login>`
   and set up Playwright MCP in their AI tools (`docs/team/browser-testing.md`).
3. PM/Architect (BMAD): PRD from the brief → architecture (decide ADR-0002) → review
   and enrich the ready-made `epics.md` → readiness check (`bmad-sprint-planning`; never let it
   generate the sprint file, see `docs/team/bmad-rehberi.md`).
4. Owner/SM: `PROJECT="Boekkring" scripts/create_issues.sh --sprint 0` to open the first sprint's issues
   (with every label) and add them to the Project board.
5. Everyone: pick a story, follow `CONTRIBUTING.md`.
