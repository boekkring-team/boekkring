# Epic map

The full backlog now lives in BMAD's planning artifact:
**`_bmad-output/planning-artifacts/epics.md`** (17 epics, 274 small stories: 261 MVP).

| File | What it is |
|---|---|
| `_bmad-output/planning-artifacts/epics.md` | Every epic and story with acceptance criteria, screen, brief IDs and dependencies |
| `_bmad-output/implementation-artifacts/sprint-status.yaml` | BMAD status of every story (updated on `main` by `scripts/sync_sprint_status.py`) |
| `docs/product/sprint-plan.md` | Proposed order: sprints 0–7 for the MVP (8 in total) |
| `docs/product/backlog.csv` | Same stories as rows; `scripts/create_issues.sh` turns them into GitHub issues |

Every requirement in the brief is covered; see `traceability.md` (76 requirements, checked
by script). Later-phase items from the brief (bulk upload, Belgium, bol sync, carrier labels,
seller API, promoted listings, mobile app) are epic 17. Legal duties are epic 16, traced in
`docs/legal/compliance.md`.

## Sizing rule

A story is ready only if it fits in about **one day** and **one focused PR** (roughly
≤ 300 changed lines excluding tests). If the kickoff shows it is bigger, split it
before coding: the PO/TL adds the new stories to `epics.md`, `backlog.csv` and
`sprint-plan.md` together. Do not regenerate the plan with BMAD: that renames story keys.

## When the architecture is decided

Stories are written technology-neutral on purpose. After ADR-0002, the architect runs
BMAD `create-epics-and-stories` (or edits `epics.md`) to add technical notes. Keep
every story key as it is, so issues and branches keep matching. `sprint-status.yaml` is
updated by `scripts/sync_sprint_status.py` on `main`, not by BMAD.

## Change log: final UI/UX (1 December)

Stories were updated to match the final design (PO home mockup, one site header, separate list pages).

| Story | Change |
|---|---|
| 1.16 | Six viewports → 20-device matrix, in Chromium **and WebKit (Safari)**; adds overlap, WCAG 2.5.8 and iOS-zoom checks |
| 2.1, 2.4 | New tokens: Figtree/Lora, cream and sage, pill buttons; Dutch grade labels |
| 2.5 | Book card from the PO mockup: cheapest-copy grade, "vanaf" price, offer count |
| 2.6 | Header: Home · Boeken · Genres ▾ · Ontdekken ▾; hover dropdowns; menu never hides (2nd row < 760 px); container queries |
| 2.8 | Seller area keeps the site header + breadcrumb and shop tabs (no separate dark header) |
| 2.11 | Bottom nav: Home, Genres, Favorieten, Account; menu stays visible on phones |
| 2.13 | Was "mobile menu drawer" → now **shared account menu** (sidebar / pill tab row) |
| 3.7 | Profile dropdown on hover; visitors see Inloggen / Account aanmaken |
| 3.9, 3.11–3.13 | Account split: **Mijn profiel** (name, email, addresses) and a new **Instellingen** page |
| 5.18 | Shop header shows no KVK/btw; links to Verkopersinformatie |
| **5.20 (new)** | Seller information page (DSA art. 30, ACM) |
| 7.1, 7.2 | Home per PO mockup; every strip item and "Bekijk meer" opens its own list |
| 7.10 | One page per list (6 lists) with tabs |
| 7.12, 7.13 | Genres / Ontdekken dropdowns in the header; click opens the overview |
| **7.18, 7.19 (new)** | Genres overview page, Ontdekken overview page |
| 8.11 | Filters collapse into a button below 1024 px; bottom sheet on phones |
| 9.9, 9.10 | Header heart always opens Favorieten; Liked uses the account menu |
| 15.5, 16.2 | WCAG 2.5.8 + Safari check; seller legal details via the information page |

The sprint plan was regenerated from these stories (`docs/product/sprint-plan.md`): 262 stories, 249 MVP, still 10 sprints.
29 stories moved by one or two sprints because of the new dependencies; open decisions 47 and 48 were added.

## Change log: PO corrections (8 December)

| Story | Change |
|---|---|
| 5.1, 5.3 | Registration has **4 steps**: Winkelprofiel, Bedrijf en contact, Uitbetaalrekening, Controleren en versturen |
| 5.6 | Step 2 also asks a contact person, **email and phone**, stored for administrative use; admin sees them (16.2) |
| 5.8 | DAC7 is **no longer in the registration**: asked only at 30 sales or €2,000 a year (`SellerDac7`, Dashboard banner) |
| **5.21 (new)** | DAC7 threshold counter per seller per calendar year |
| 5.11, 5.12, 5.14, 5.16 | Shipping and returns moved to **Winkelinstellingen** (`ShopShipping`); listings go live only with a shipping option |
| 9.3 | Offer list: sort (Beste conditie, Laagste prijs, Laagste totaalprijs) and filters (condition, max price), also on mobile |
| 9.4 | "Wat de verkoper heeft aangevinkt" shows the copy's **full checklist** (✓ / –), grouped, with format and checklist version |
| 9.2 | Offer rows show the seller rating |
| 9.13 | Reviews moved to **MVP**: only after a **completed order** (`OrderReview`, Beoordelen in `Orders`) |
| **9.14, 9.15 (new)** | Reviews on the shop page with "Geverifieerde aankoop"; review moderation |

Boards removed: `OnbDac7`, `OnbShipping`. New boards: `SellerDac7`, `ShopShipping`, `OrderReview`.
Sprint plan regenerated: 265 stories, 253 MVP, still 10 sprints. Open decisions 49–52 added.

## Change log: PO corrections (14 December)

| Story | Change |
|---|---|
| 9.4, 6.14 | "Wat de verkoper heeft aangevinkt" shows only ticked items; sellers write a short description of the copy (max. 500 characters) |
| 5.6, 5.20, 16.2 | Seller email and phone are stored for Boekkring only and never shown to buyers |
| 12.1, 12.2, 12.3 | Messaging covers pre-sale questions and orders; buttons on Book, ShopPublic, SellerInfo, OrderDetail |
| **12.13, 12.14 (new)** | Contact details and payment links held back in messages; buyer messages page (`BuyerMessages`) |
| 16.12, 5.13 | Explicit trader declaration: two unticked checkboxes, logged with time and terms version |
| 5.10, 13.4, 5.17, 1.1 | Payouts via Stripe Connect embedded onboarding; no own IBAN or ID forms |
| **5.22 (new)** | Stripe requirements kept in sync (webhooks, dashboard banner) |
| **3.15, 3.16 (new)** | Permission model (deny by default, area × none/view/edit) and two-factor authentication |
| **5.23 (new)** | Shop team and permissions (`ShopTeam`) |
| **14.26, 14.27 (new)** | Admin roles, custom roles and staff (`AdminRoles`); read-only shop view with seller consent |

New boards: `BuyerMessages`, `ShopTeam`, `AdminRoles`. Open decisions 53–57 added; decisions 1, 50 and 52 answered.

15 December: **14.28 (new)** contact cards for admins on shops, orders and disputes (every view logged); buyers can add an optional phone number (3.1).

## Change log: team of five (15 December)

The team is **5 developers** (Mustafa Saritas, Mustafa Kiran, Abdulkadir, Ali, Yasin). Sprint capacity is now about 35 stories (7 per developer); sprint 0 stays small because most stories depend on the skeleton. The sprint plan was regenerated: 274 stories, 261 MVP, **8 sprints ≈ 16 weeks** (was 10 sprints ≈ 20 weeks). The "Gerekli" sprint of 16 open decisions moved earlier so that every decision is still due before its first story (none is due after sprint 7).

## Change log: process fixes found in an end-to-end test (15 December)

- `scripts/start-story.sh` now assigns the story's GitHub issue to you and stops if someone else already has it; the issue number is remembered for the branch.
- Commits on a story branch get the story key in the subject (`[5-10]`) and a `Refs: #<issue>` line automatically, so they show up on the issue.
- (Replaced on 29 December by ADR-0004.) Kickoff sign-off: the PO/TL confirms in a comment on the issue; the developer records it with the comment link (a local story file cannot be edited by the PO before the first commit).
- Branches that fall behind `main` are updated with a **merge**, not a rebase: a rebase changes every commit's content, so `Verified-Tree` no longer matches and CI rejects the PR.
- After merge, the sync workflow sets the story file from `review` to `done`; nobody pushes again after approval.
- `scripts/create_issues.sh` creates every label it needs (epic-1 … epic-17, M/S/C, sprint-N, phase-2, bug, process, blocked, needs-po, ready), opens issues in sprint order and can add them to the Project (`PROJECT=...`).

## Change log: verification gate moved to sprint 0 (30 December)

- `scripts/verify-story.sh` refuses code of every story outside epic 1 while a command in `scripts/checks.env` is empty. Story 1.15 fills that file but was planned in sprint 1, after the first stories that need it. **1.15 is now in sprint 0**, and 2.1, 4.4 and 5.5 also depend on 1.15. Sprint 0 has 20 stories, sprint 1 has 34.
- The criterion about the commands in `AGENTS.md` section 5 moved from 1.1 to 1.2 in `backlog.csv` and `epics.md` too (the story files changed in PR #26).
- `tests/process/test_sprint_plan.py` checks that the backlog, epics, sprint plan and story files agree and that no story is planned before something it needs.
