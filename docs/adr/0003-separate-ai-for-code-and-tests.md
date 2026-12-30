# ADR-0003: Separate AI tools for code and tests; nothing is committed before it is verified

- Status: Accepted
- Date: 2026-11-30

## Context

When one model writes both the code and its tests, the tests tend to confirm what the
code does rather than what the story asks for: the same misunderstanding ends up in
both. The team uses several AI tools (Claude Code, Codex, Cursor…), so a second,
independent tool is always available.

## Decision

- Each story names an **implementation tool** and a different **test tool** in its kickoff.
- The test tool writes the acceptance tests **before** implementation (ATDD; BMAD TEA
  `atdd` when installed) and locks them (`scripts/test-lock.sh`); the implementation
  tool may not change them.
- After implementation the test tool runs all tests and **tests the app in its own
  browser like a user** at six viewports (360–1440 px), saving screenshots and a report
  in `_bmad-output/test-evidence/<key>/`.
- **Nothing is committed before verification.** `scripts/verify-story.sh` re-runs all
  checks and the evidence; only then does the pre-commit hook allow a commit of exactly
  that content. Red tests are never committed.
- Every commit carries `AI-Impl`, `AI-Test` and `Verified-Tree`; CI rejects commits
  whose tree differs from the verified one, and commits where both tools are the same.
- ~~No code is written before the PO/TL confirms the developer's understanding of the
  story (kickoff sign-off, checked locally and in CI).~~ Superseded by
  [ADR-0004](0004-one-peer-review.md).

## Consequences

- Tests reflect the PO's intent, not the implementation's behaviour; UI problems on
  phones are caught before review.
- Fewer, larger commits per story (one per verified state); history is squashed anyway.
- Local hooks can be skipped with `--no-verify`; CI catches it through `Verified-Tree`.
- The check depends on honest tool names; reviewers compare them with the evidence.
