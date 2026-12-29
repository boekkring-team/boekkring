# Story 1.18: Install and pin BMAD with all team tools

Status: review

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

IMPL: claude-code (Claude Opus 5.6) · TEST: codex

### Debug Log References

### Completion Notes List

- 6.12.4 instead of 7.x: 7.x drops `epics.md` and `sprint-status.yaml`.
- `sprint_plan.py generate` renamed 203 of 274 story keys in a trial, so the team rules forbid it.
- This version has no create-story command; story files are written from `epics.md` and `backlog.csv`.

### File List

- `_bmad/`, `.claude/skills/`, `.agents/skills/` (installer output, BMAD 6.12.4)
- `_bmad/custom/bmad-build.toml`, `_bmad/custom/bmad-sprint-planning.toml`
- `.gitignore`, `README.md`, `scripts/start-story.sh`, `scripts/create_issues.sh`
- `docs/team/ai-tools.md`, `bmad-rehberi.md`, `roller-ve-gorevler.md`, `ekip-rehberi.md`, `.html`, `.pdf`
- `tests/process/test_bmad_install.py` (TEST tool)

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-29: BMAD 6.12.4 installed and pinned, team rules and docs updated (review).

## Kickoff

**Developer:** @mstfsrts   **Implementation tool:** claude-code   **Test tool:** codex

### Goal in my own words
BMAD is installed once, pinned to 6.12.4 (BMM + Test Architect) and committed, so that after `git pull` everyone has the same BMAD skills in Claude Code and Codex. 7.x is not used because it drops the `epics.md` + `sprint-status.yaml` layout that our stories, issues, scripts and CI rely on.

### Acceptance criteria → how I will prove each one
| AC | My understanding | Test that proves it |
|---|---|---|
| AC1 | `_bmad/`, `.claude/skills/` and `.agents/skills/` are tracked by git; no personal config is tracked | Test on tracked files: version 6.12.4, modules bmm + tea, same skill names in both tool folders, `_bmad/config.user.toml` ignored |
| AC2 | Every command in the table of `docs/team/bmad-rehberi.md` exists in the installed version | Test that reads the table and looks up each skill in the installed folders |

### Browser test plan (written by the TEST tool)
Not applicable: no UI in this story.

### Out of scope
Upgrade to BMAD 7, writing the PRD and architecture, the script that creates story files for later sprints (separate `process/` PR), changes to `AGENTS.md` or CI, product code.

### What I read before starting
- [x] Changes on main since my last story (`scripts/start-story.sh` output)
- [x] Epic for this story (there is no PRD yet)
- [x] ADR-0001, ADR-0003, `docs/team/bmad-rehberi.md`, `docs/team/ai-tools.md`
- [x] Stories this one depends on: none

### Questions for PO / TL
Asked in https://github.com/boekkring-team/boekkring/issues/14#issuecomment-8197790314
1. Pin BMAD to 6.12.4? Answer: decided by @mstfsrts on 2026-12-29: yes
2. Story-file script in a separate `process/` PR? Answer: decided by @mstfsrts on 2026-12-29: yes
3. Commit both tool folders (about 28 MB)? Answer: decided by @mstfsrts on 2026-12-29: yes

### Sign-off
Not signed off by the PO/TL. On 2026-12-29 @mstfsrts decided not to wait for the comment and
to bring this in as a `process/` PR (BMAD setup is a process change, see
`docs/team/bmad-rehberi.md`). The teammate who reviews the PR approves these choices.
- [ ] Understanding confirmed by PO/TL: @name, YYYY-MM-DD, <link to the confirming issue comment>
