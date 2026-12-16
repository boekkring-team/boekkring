# Architecture draft (input for the BMAD Architect)

Status: **draft**. The BMAD Architect (`bmad-agent-architect`, `bmad-architecture`)
turns this, the PRD, `data-model.md`, `algorithms.md` and `flows.md` into
`_bmad-output/planning-artifacts/architecture.md` and decides ADR-0002. Until then
nothing here is binding except the domain rules in `AGENTS.md` §4.

## Shape: a modular monolith

For 5 developers and an MVP, one deployable application with clear internal modules is
faster and safer than microservices. Modules talk through their public functions only,
never through each other's tables. That keeps a later split possible.

```mermaid
flowchart TB
    subgraph Web["Web app (server-rendered pages + small interactive parts)"]
        UI[Buyer pages] --- SUI[Seller area] --- AUI[Admin area]
    end
    subgraph Core["Application modules"]
        ACC[accounts] --- CAT[catalog]
        CAT --- LST[listings + grading]
        SHP[shops + onboarding] --- LST
        DSC[discovery + search] --- CAT
        CRT[cart + checkout] --- ORD[orders]
        ORD --- PAY[payments + ledger + payouts]
        ORD --- AFT[messages + disputes]
        ADM[admin + audit] --- SHP
    end
    subgraph Infra["Infrastructure"]
        DB[(Relational DB)]
        SE[(Search index)]
        FS[(File storage: covers, photos, PDFs)]
        Q[[Job runner: timers, payouts, imports, emails]]
    end
    subgraph Ext["External services"]
        PSP[Payment provider\nStripe Connect]
        BK[ISBNdb · Google Books · Open Library]
        ML[Email provider]
        CR[Carrier tracking pages]
    end
    Web --> Core
    Core --> DB & SE & FS & Q
    PAY <--> PSP
    CAT --> BK
    Q --> ML
    ORD -.links.-> CR
```

## Modules and the stories they own

| Module | Owns | Epics |
|---|---|---|
| accounts | users, auth, addresses, likes, data requests | 3, 9 (likes) |
| catalog | editions, authors, publishers, genres, lookup chain, covers | 4 |
| shops | shop, onboarding steps, shipping options, status machine | 5 |
| listings | listings, checklist versions, grading engine, photos, views | 6 |
| discovery | home lists, curated lists, imports, genre/author pages | 7 |
| search | index, query, filters | 8 |
| cart/checkout | cart, reservation, order creation | 10 |
| orders | order status machine, fulfilment, timers, emails | 11 |
| after-sales | messages, disputes, decisions | 12 |
| payments | payments, webhooks, refunds, ledger, payouts | 10, 13 |
| admin | admin tools, audit log, settings | 14 |

## Cross-cutting decisions to make (ADR each)

| Topic | Draft recommendation | Why |
|---|---|---|
| Rendering | Server-rendered pages with small interactive islands | SEO for book pages, fast on phones |
| Database | PostgreSQL | Relational data, transactions for reservations and ledger |
| Search | Start with PostgreSQL full-text + trigram; move to Meilisearch/Typesense if relevance or speed is not enough | One less service at launch |
| Jobs | One job runner with idempotent jobs (timers, payouts, imports, emails) | Order and payout timers are critical |
| Payments | Marketplace product of the provider (split / connected accounts) | Boekkring never holds card data; payouts to verified sellers |
| Files | Object storage with image resizing | Covers and up to 6 photos per listing |
| Auth | Session cookies (HttpOnly, SameSite), 2FA for admins | Simple and safe for a web app |
| i18n | nl-NL default, en | Dutch market |
| Hosting | EU region (GDPR) with staging + production | Data stays in the EU |
| Observability | Structured logs, error tracking, uptime and job alerts | Story 1.9, 15.8 |

## Security and privacy baseline

- OWASP top 10 checklist per epic; rate limits on auth, lookups and messaging.
- Webhooks verified by signature and processed idempotently.
- Encrypted TIN; no IBAN or ID documents stored (Stripe holds them); least-privilege DB user; `audit_log` has no update/delete rights.
- No personal data in logs or analytics; data export and deletion flows (B-08).
- Uploads: type and size checked, stripped of metadata, served from a separate domain.

## Non-functional targets

| Target | Value |
|---|---|
| Phone performance | Largest Contentful Paint < 2.5 s on mid-range phone, 4G |
| Viewports | 360–1440 px (`docs/ux/responsive.md`); admin ≥ 1024 px |
| Accessibility | WCAG 2.2 AA on buyer and seller flows |
| Availability | 99.5% monthly at launch |
| Data | Daily backups, tested restore (15.7) |
