# ADR-0001: Team workflow — BMAD stories, GitHub flow, one rules file for all AI tools

- Status: Accepted
- Date: 2026-11-30

## Context

Five developers build Boekkring in parallel. Each uses a different AI coding tool
(Claude Code, OpenAI Codex, Cursor…). We want a reviewable history, no surprise
changes on `main`, and AI tools that follow the same rules.

## Decision

- Planning and stories follow the BMAD Method; all BMAD artifacts are committed.
- GitHub flow: short-lived branches from `main`, one story per PR, squash merge.
- `main` is protected by a ruleset: PR required, 1 approval from someone other than the
  author, CI green, branch up to date, no bypass.
- `AGENTS.md` is the only rules file for AI agents; `CLAUDE.md` imports it.
- `sprint-status.yaml` is derived from story files by `scripts/sync_sprint_status.py`
  on `main`, never edited on feature branches.
- Who is working on what is tracked by GitHub issue assignment and the Project board.

## Consequences

- No merge conflicts on the shared status file; one extra auto-PR after merges.
- Process changes need their own PR approved by an owner (CODEOWNERS). All five
  developers are owners, so any teammate except the author can approve (ADR-0004).
- A slightly slower merge path (review + CI) in exchange for a trustworthy `main`.
