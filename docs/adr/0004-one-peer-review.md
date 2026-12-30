# ADR-0004: One review by a teammate is the only required approval

- Status: Accepted (by the approval of the pull request that adds this file)
- Date: 2026-12-29
- Proposed by: @mstfsrts

## Context

A story needed two human approvals: the PO or team lead confirmed the kickoff before any
code (ADR-0003), and a teammate approved the pull request. With five developers and one
team lead, the first approval made people wait and depended on one or two persons.

## Decision

- The only required human approval is **one pull-request review by any teammate who is
  not the author**. The PO and the team lead are not required.
- This also holds for process files and the automatic sprint-status PR. CODEOWNERS asks for
  an owner on process files; all five developers are in the `owners` team. Keep it that way,
  or remove the CODEOWNERS rule: otherwise process PRs need a specific person again.
- The developer still writes the kickoff and posts it in the issue, but does not wait for
  a confirmation. CI and `verify-story.sh` check that the section exists.
- A question that decides what to build still has to be answered before that part is built.
- Unchanged: different AI tools for code and tests, locked tests, evidence report,
  `Verified-Tree`, green CI, no self-approval.

## Consequences

- Stories start without waiting, and the team lead is no longer a bottleneck.
- A misunderstanding may only show up in review, after the code exists. Clear kickoffs and
  small stories limit the cost; the reviewer compares the kickoff with the criteria.
- Any teammate can approve changes to money, legal or privacy rules. The rule in
  `AGENTS.md` section 4 that these need a lawyer-approved change to
  `docs/legal/compliance.md` stays in force.
