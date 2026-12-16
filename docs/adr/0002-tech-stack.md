# ADR-0002: Tech stack

- Status: **Proposed — to decide with the BMAD architect workflow**
- Date: 2026-11-30

## Context

Needs from the brief: server-rendered, SEO-friendly catalog pages (book, author,
genre lists); typo-tolerant search with filters; marketplace payments with seller
payouts (iDEAL, card); image uploads; PDF packing slips; email notifications; an admin
area with an append-only audit log; Dutch first, Belgium in phase 2.

## Options to evaluate

| Area | Options |
|---|---|
| Web framework | Next.js (TypeScript) · Laravel · Django |
| Database | PostgreSQL |
| Search | PostgreSQL trigram/full-text · Meilisearch · Typesense |
| Payments + payouts | Stripe Connect with embedded onboarding (decided by the PO, 14 Dec) |
| Book data | ISBNdb (primary), Google Books, Open Library |
| Hosting | To decide |

## Decision

TBD. When accepted, fill in `AGENTS.md` §5 (commands) and the `build-test` CI job in
the same PR.
