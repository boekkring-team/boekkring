# Story 16.15: GDPR processing register and processor agreements

Status: review

GitHub issue: #19 · Epic 16: Legal and regulatory compliance (NL/EU) · Priority: M · Sprint: 0

## Story

As a team lead, I want a register of processing activities and signed data processing agreements with every processor, so that personal data use is lawful and documented.

## Acceptance Criteria

1. Register lists purposes, legal bases, retention per data type
2. DPAs with payment, hosting, email, search and analytics providers; DPIA screening done

## Tasks / Subtasks

- [x] Kickoff filled in below and posted as a comment in issue #19 (no confirmation needed, ADR-0004)
- [x] TEST tool: acceptance tests written and locked (`scripts/test-lock.sh lock`) before any code
- [x] AC1: Register lists purposes, legal bases, retention per data type
  - [x] TEST tool: acceptance test that proves AC1
  - [x] IMPL tool: implementation until that test passes
- [x] AC2: DPAs with payment, hosting, email, search and analytics providers; DPIA screening done
  - [x] TEST tool: acceptance test that proves AC2
  - [x] IMPL tool: implementation until that test passes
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
- Commands are in `AGENTS.md` section 5 (filled in by story 1.2).
- Prepared from `epics.md` by the SM for sprint 0. The developer may refine tasks in the kickoff.

## Kickoff

**Developer:** @ysohret   **Implementation tool:** claude-code   **Test tool:** codex

### Goal in my own words
After this story the team has one place that says which personal data Boekkring uses, why, on which legal basis and for how long. It also has a list of every outside company that handles that data with the state of its data processing agreement (DPA), and a written check of whether we need a full DPIA. Story 16.16 takes its retention periods from here.

### Acceptance criteria → how I will prove each one
| AC | My understanding | Test that proves it |
|---|---|---|
| AC1 | `docs/legal/processing-register.md` has one row per type of personal data, each with purpose, data subjects, legal basis (GDPR Art. 6), recipients and retention (period + start event) | Test parses the table: no empty cell or TBD, every legal basis is one of the six in Art. 6(1), every retention has a period and a start event, tax records are 7 years, and every data-model table that holds personal data is covered by a row |
| AC2, DPAs | `docs/legal/processors.md` has a row for payment, hosting, email, search and analytics (plus error tracking, ADR-0002), each with provider, role, data, location, DPA link, status, date and owner | Test checks that all categories exist, that status is one of `concluded`, `not concluded`, `provider not chosen` or `not needed`, that `concluded` has a date and signer role, and that `not needed` has a reason |
| AC2, DPIA | `docs/legal/dpia-screening.md` checks the planned processing against GDPR Art. 35(3) and the 17 types on the Dutch regulator's (AP) list, with a reason for each and one conclusion | Test checks that all 17 types and the three Art. 35(3) cases have an answer and a reason, and that there is one conclusion, a date and review triggers |

Tests can prove that the documents are complete, not that they are legally correct. That stays with the lawyer (story 16.1).

### Browser test plan (written by the TEST tool)
- UI: no. This story adds documents only, so no browser screenshots are needed.
- Processing register: exact headings and ordered table columns; no blank, em-dash, TBD, TODO or unknown required values (except the literal em dash in non-personal coverage rows); all six Art. 6(1) bases use the required format; retention has a positive period and explicit start event, with the exact suffix `; proposed, lawyer to confirm` (for example, `30 days from account closure; proposed, lawyer to confirm`) or an explicit lawyer-confirmed statement; tax records have exactly 7 years from an event and no marker; the sole-trader TIN row has `TIN` as a whole word and says `lawyer` in Purpose; all current model tables appear exactly once with the fixed expected classification, with personal data types linked using `; ` and no stale table names.
- Processor register: every required category appears once; allowed statuses only; concluded rows have a real calendar ISO date, signer role and nonempty DPA link; provider-not-chosen rows use the exact specified empty-state values; not-needed reason is in DPA link; search is covered by the hosting DPA; concluded Stripe/Hetzner rows remain valid and no DPA must be concluded.
- DPIA screening: each exact AP type and the three GDPR Article 35(3) criteria appears once with yes/no and a reason; conclusion and review triggers are nonempty single lines and the date is a real calendar date.

### Out of scope
- Deletion jobs (16.16), breach procedure (16.17), privacy statement and legal pages (15.1), cookie consent (15.2)
- Data export and account deletion (3.12, 3.13, 14.18)
- Choosing the email provider (1.10) or the analytics tool (15.9, open decision 35)
- Legal review and sign-off (16.1). `compliance.md` only gets a link to the new files
- Signing agreements: a person who may sign for Boekkring does that, not an AI tool

### What I read before starting
- [x] Changes on main since my last story (`scripts/start-story.sh` output): ce1876b (story 1.2, application skeleton; AGENTS.md section 5 commands)
- [x] Epic for this story (`epics.md`, Story 16.15); no PRD exists yet
- [x] Architecture / ADRs that apply (`architecture-draft.md`, `data-model.md`, ADR-0002, ADR-0003, ADR-0004)
- [x] Design screen(s): none
- [x] Stories this one depends on: 1.1 (done, ADR-0002 accepted)

### Questions for PO / TL
1. **Can this story close before every DPA is concluded?** AC2 asks for DPAs with all providers, but the email provider (1.10) and analytics tool (open decision 35) are not chosen, and the company structure (open decision 44) is open. **Default:** close it with the true status of each DPA, and add a separate launch-blocking story for the open ones. If the answer is no, this story stays open until the last DPA is concluded.
   Answer (@ysohret, 2026-12-30): Yes. Close this story with the true status of each DPA, and track the open ones in a separate story that must be done before launch.
2. **Who may accept DPAs for Boekkring, and do Stripe and Hetzner accounts exist?** Hetzner's DPA is accepted in the customer account. Stripe's is part of its Services Agreement. **Default:** both are recorded as `not concluded` until someone confirms.
   Answer (@ysohret, 2026-12-30): The Stripe and Hetzner accounts exist. Who may accept DPAs is not decided yet, because the company structure is still open. Record both as "not concluded" until someone confirms they were accepted.
3. **Retention periods (open decision 34).** **Default:** I propose a period for each data type, marked "proposed, lawyer to confirm". Only the 7 years for tax records is fixed.
   Answer (@ysohret, 2026-12-30): Agreed, use the proposed periods, marked "proposed, lawyer to confirm".
4. **Search.** ADR-0002 uses our own PostgreSQL, so there is no search provider. **Default:** recorded as `not needed`, covered by the hosting DPA.
   Answer (@ysohret, 2026-12-30): Agreed, "not needed", covered by the hosting DPA.
5. **Tax number of sole traders (for the lawyer).** The data model stores a TIN for DAC7. For a sole trader this may be the BSN, which has stricter rules in Dutch law. **Default:** the register gives it its own row and flags it.
   Answer (@ysohret, 2026-12-30): Agreed, give it its own row and flag it for the lawyer.

For questions 3 to 5 I use the default unless someone objects here before the PR.

**Note:** Regulation (EU) 2026/2835 reportedly exempts organisations under 1,000 people from most of the register duty from 18 January 2027 ([source](https://pitch.law/academy/news/2026-12-omnibus-iv-gdpr-records-exemption), official text not checked). We still need the register for 16.16 and the privacy statement. The DPA and DPIA duties are not reported as changed.

## Dev Agent Record

### Agent Model Used

IMPL: claude-code. TEST: codex.

### Debug Log References

- The acceptance tests failed before the documents existed (3 failures, "Missing required document") and pass now (6 of 6).
- `scripts/test-lock.sh lock` cannot start in the Codex sandbox on Windows. Codex ran it outside the sandbox, with permission from @ysohret for this story only (`test-lock.sh` and `verify-story.sh`).

### Completion Notes List

- AC1: `docs/legal/processing-register.md` lists purpose, legal basis and retention per data type, and maps every table of the data model.
- After a review, the register also covers author and publisher names, the book lookup cache, transfers outside the EU, planned security measures and a rule for data that is still needed. Codex changed its expected table classification for this (`authors`, `edition_authors`, `publishers` and `lookup_cache` are personal) and locked the test again.
- AC2: `docs/legal/processors.md` shows the true status of each DPA. None is concluded yet (kickoff answers 1 and 2). `docs/legal/dpia-screening.md` holds the screening.
- The screening concludes that a full DPIA is needed before the message filter (story 12.13, key `12-13-contact-detail-filter`) goes live. No story covers that DPIA yet.
- All periods except the 7 years for tax records are proposals for the lawyer (story 16.1).
- Still needed: a launch-blocking story for the open DPAs (kickoff answer 1).
- Open points and gaps between the sources are listed at the end of the register.

### File List

- `docs/legal/processing-register.md` (new)
- `docs/legal/processors.md` (new)
- `docs/legal/dpia-screening.md` (new)
- `docs/legal/compliance.md` (row 8: links to the new files)
- `tests/process/test_gdpr_records.py` (new, written by the TEST tool)
- `_bmad-output/test-evidence/16-15-gdpr-records-dpa/report.md` (new, written by the TEST tool)
- `_bmad-output/implementation-artifacts/16-15-gdpr-records-dpa.md` (this file)

## Change Log

- 2026-12-29: Story file created for sprint 0 (ready-for-dev).
- 2026-12-30: Kickoff, acceptance tests (codex) and the three legal documents (claude-code) added.
- 2026-12-30: Register corrected after a review; test classification changed and locked again by codex; status review.
- 2026-12-30: Findings of the test reviews fixed (unsupported sentence in the register, outdated note in this file, ambiguous story number 12.13).
