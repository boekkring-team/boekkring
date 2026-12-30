# ADR-0002: Tech stack

- Status: **Accepted**
- Date: 2026-12-29
- Deciders: @ysohret, @mstfsrts, @MustafaKiran (kickoff confirmed in issue #1); PO for payments (Stripe Connect, decided 14 Dec)

## Context

Needs from the brief and `docs/architecture/architecture-draft.md`:

- Server-rendered, SEO-friendly catalog pages (book, author, genre lists); LCP < 2.5 s
  on a mid-range phone (360–1440 px).
- Typo-tolerant search with filters (genre, language, grade, price).
- Marketplace payments with seller payouts (iDEAL, card): **Stripe Connect with embedded
  onboarding** (PO, 14 Dec, open decision #1 and #54).
- Image uploads (covers, up to 6 photos per listing), PDF packing slips, email.
- Admin area with an append-only audit log; reliable timers (reservations, 30-day
  payout and dispute windows) → a job runner.
- Dutch first (nl-NL, en), Belgium in phase 2; data in the EU (GDPR).
- Five developers who each use a different AI tool; the team knows **React**.
- Process rules: Playwright-based browser tests at six viewports (ADR-0003, story 1.16).

### Options considered

| Option | For | Against |
|---|---|---|
| **Next.js + TypeScript** | React (team skill); server rendering for SEO; one language front to back; Stripe ships React components for Connect embedded onboarding; large ecosystem that AI tools know well | Framework moves fast (pin versions); server/client component split must be learned |
| React SPA (Vite) + separate API | Simple mental model | Pages render in the browser: weak SEO and slower LCP on phones; two apps to deploy |
| Laravel (PHP) | Batteries included (queues, mail, auth) | New language for a React team; React only via Inertia |
| Django (Python) | Admin, ORM, mature | New language for a React team; React needs a separate setup |

## Decision

A **modular monolith in Next.js + TypeScript** with PostgreSQL, deployed in the EU.

| Area | Choice | Notes |
|---|---|---|
| Language / runtime | TypeScript (strict), Node.js active LTS | Pin the Node version in `.nvmrc` and `package.json#engines` |
| Web framework | Next.js 16 (App Router), React Server Components; client components only for interactive islands | Pin the minor version; upgrade in its own `chore/` PR |
| Package manager | pnpm | Lockfile committed |
| Database | PostgreSQL 16 | Integer cents for money (AGENTS.md §4) |
| ORM / migrations | Prisma ORM + Prisma Migrate (SQL migration files in the repo) | Easiest for the team to learn: readable `schema.prisma`, typed client, Prisma Studio to browse data. Search (`pg_trgm`, full-text) and money reports use raw SQL via `$queryRaw` (team choice in #1) |
| Search | PostgreSQL full-text + `pg_trgm` for typo tolerance | Move to Meilisearch/Typesense only if relevance or speed is not enough (own ADR) |
| Jobs / timers | pg-boss (queue in PostgreSQL) in a separate worker process | Idempotent jobs: reservations, payout and dispute timers, imports, emails |
| Auth | Session cookies (HttpOnly, SameSite=Lax) with Better Auth; TOTP 2FA required for admins | No JWT in localStorage |
| Payments | Stripe Connect; embedded onboarding with `@stripe/connect-js` + `@stripe/react-connect-js`; iDEAL + card at checkout | Hosted onboarding as fallback link (#54); webhooks verified and idempotent |
| Files | S3-compatible object storage in the EU; images resized with `sharp`; served from a separate domain | Metadata stripped on upload |
| Email | Transactional provider with an EU region; Mailpit as dev inbox (story 1.10) | Provider chosen in story 1.10 |
| PDF | Packing slips rendered server-side (`@react-pdf/renderer`) | |
| i18n | next-intl; nl-NL default, en | Missing keys fail a test (story 1.14) |
| Unit tests | Vitest | |
| Browser tests | Playwright, six viewports xs–xxl (WebKit included, story 1.16) | Same engine as the Playwright MCP the TEST tools use |
| Lint / format / types | ESLint + Prettier; `tsc --noEmit` | |
| Errors / logs | Structured JSON logs (pino); Sentry with EU data region (story 1.9) | No personal data in logs |
| Hosting | Hetzner Cloud (Germany, EU company). Phase 1 (development, staging): one CX23 server (2 vCPU, 4 GB) with Coolify; web, worker and PostgreSQL in Docker; auto-deploy from `main`; Hetzner Object Storage for images. Phase 2 (production launch): separate production server and a managed PostgreSQL with automatic backups | Cheapest EU option (~€6/month in phase 1). App ships as a Docker image, so the host can change without code changes. Server upkeep (OS updates, backups) is a named team duty |
| CI | GitHub Actions (existing `ci.yml`): `Build and test` job runs the commands below | |

### Commands (to be wired up by story 1.2; copied into AGENTS.md §5 when they exist)

| Task | Command |
|---|---|
| Install | `pnpm install --frozen-lockfile` |
| Run locally | `docker compose up -d db mailpit && pnpm db:migrate && pnpm dev` |
| Lint + format | `pnpm lint && pnpm format:check` |
| Type-check | `pnpm typecheck` |
| Unit tests | `pnpm test` |
| E2E tests (all viewports) | `pnpm test:e2e` |

## Consequences

- One language and one deployable app: every developer and AI tool can work on any module.
- SEO and phone performance come from server rendering, not extra work.
- PostgreSQL does search and jobs at launch: fewer services to run and pay for; we must
  watch search quality and move to a search engine through its own ADR if needed.
- Next.js and React release often: versions are pinned and upgraded in separate PRs.
- Hosting on an EU provider (Hetzner) keeps data in the EU; Docker keeps us portable.
- Self-hosting in phase 1 means someone owns server updates and backups; production moves to a managed database before real customers arrive.
- Follow-up: story 1.2 creates the skeleton with these choices; story 1.15 fills
  `scripts/checks.env`; the `Build and test` CI job and AGENTS.md §5 get the real commands
  once they run.
