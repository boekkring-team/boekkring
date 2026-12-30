# Boekkring — Epics and stories

Generated from `docs/product/boekkring-mvp-brief.md` and the design canvas (https://claude.ai/artifact/MYyZtQ7AajBveigR64bfSj).
Every story is sized to about one day of work and one focused PR. BMAD `create-story` expands a story into its
story file just before development, using the architecture and the linked screen.

**274 stories** in 17 epics · 261 MVP (M) · 5 should-have (S) · 8 later phases (C).

## Epic list

| # | Epic | Stories | MVP |
|---|---|---|---|
| 1 | Foundation and developer setup | 18 | 18 |
| 2 | Design system and app shell | 13 | 13 |
| 3 | Accounts and authentication | 16 | 16 |
| 4 | Catalog data and book lookup | 14 | 14 |
| 5 | Seller onboarding | 23 | 23 |
| 6 | Listing and condition grading | 20 | 20 |
| 7 | Discovery: home, lists and genres | 19 | 18 |
| 8 | Search | 11 | 11 |
| 9 | Book page and likes | 15 | 15 |
| 10 | Cart, checkout and payment | 17 | 17 |
| 11 | Orders and fulfilment | 15 | 15 |
| 12 | Disputes and messaging | 15 | 15 |
| 13 | Payouts and seller money | 10 | 8 |
| 14 | Admin and compliance | 29 | 27 |
| 15 | Launch readiness | 11 | 11 |
| 16 | Legal and regulatory compliance (NL/EU) | 20 | 20 |
| 17 | Later phases (from the brief) | 8 | 0 |

## Epic 1: Foundation and developer setup

A running, tested, deployable empty app that every later story builds on.

### Story 1.1: Decide the tech stack (ADR-0002)

As a team lead,
I want an accepted ADR for framework, database, search, payments and hosting,
So that every AI tool and developer builds on the same choices.

**Acceptance Criteria:**

1. ADR-0002 is Accepted and merged
2. ~~AGENTS.md section 5 lists the real install, run, lint, type-check and test commands~~ Moved to story 1.2 (kickoff answer 2)
3. Payment provider is Stripe Connect with embedded onboarding (PO 14 Dec)

_Key: `1-1-decide-tech-stack` · Priority: M · Brief: — · Sprint: 0_

### Story 1.2: Create the application skeleton

As a developer,
I want the app to start locally with one documented command,
So that everyone runs the same thing.

**Acceptance Criteria:**

1. Given a fresh clone, When I run the install and run commands, Then a placeholder home page loads
2. README lists the steps
3. AGENTS.md section 5 lists the real install, run, lint, type-check and test commands, and they run (moved from story 1.1, see issue #1)

_Key: `1-2-project-skeleton` · Priority: M · Depends on: 1.1 · Sprint: 0_

### Story 1.3: Run lint and type-check in CI

As a developer,
I want CI to fail on lint or type errors,
So that style problems never reach review.

**Acceptance Criteria:**

1. The Build and test job runs lint and type-check on every PR
2. A deliberate lint error makes the job fail

_Key: `1-3-ci-lint-typecheck` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.4: Add the unit test runner

As a developer,
I want unit tests that run locally and in CI,
So that the test tool can write failing tests first.

**Acceptance Criteria:**

1. One sample unit test runs locally and in CI
2. Coverage report is printed in CI

_Key: `1-4-unit-test-runner` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.5: Add the end-to-end browser test runner

As a developer,
I want browser tests in CI,
So that acceptance criteria on screens can be proven.

**Acceptance Criteria:**

1. A smoke test opens the home page in CI
2. Screenshots of failures are kept as CI artifacts

_Key: `1-5-e2e-test-runner` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.6: Set up the database and migrations

As a developer,
I want versioned database migrations,
So that schema changes are reviewable.

**Acceptance Criteria:**

1. Migrations run on start-up in dev and in CI
2. An empty first migration exists

_Key: `1-6-database-migrations` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.7: Add a dev seed command with fake data

As a developer,
I want one command that fills a local database with fake books, shops and users,
So that every screen can be developed with data.

**Acceptance Criteria:**

1. Seed creates ≥ 50 editions, 5 shops, 200 listings, 3 users incl. 1 admin
2. No real people, companies, KVK numbers or IBANs are used

_Key: `1-7-dev-seed-data` · Priority: M · Depends on: 1.6 · Sprint: 1_

### Story 1.8: Load configuration and secrets safely

As a developer,
I want config from environment variables with a complete .env.example,
So that secrets never enter git.

**Acceptance Criteria:**

1. The app refuses to start when a required variable is missing and names it
2. .env.example lists every variable with a placeholder

_Key: `1-8-config-and-secrets` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.9: Add structured logging and error tracking

As a developer,
I want structured logs and captured exceptions,
So that problems are visible in staging.

**Acceptance Criteria:**

1. Each request logs method, path, status and duration
2. Unhandled errors are reported with a request id; no personal data in logs

_Key: `1-9-logging-error-tracking` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.10: Add the email service with a dev inbox

As a developer,
I want one email-sending interface with a local catcher in dev,
So that email stories can be tested without real sends.

**Acceptance Criteria:**

1. Emails sent in dev appear in the local inbox
2. Templates support nl-NL and en

_Key: `1-10-email-service` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.11: Add file storage for images

As a developer,
I want an upload service for covers, logos and copy photos,
So that uploads work the same in dev and staging.

**Acceptance Criteria:**

1. Images are size-checked (≤ 10 MB) and type-checked (JPG, PNG, WebP)
2. Stored files get unguessable names

_Key: `1-11-file-storage` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.12: Deploy main to staging automatically

As a team lead,
I want every merge to main deployed to staging,
So that the PO can check stories.

**Acceptance Criteria:**

1. A merge to main is live on staging within 15 minutes
2. Staging uses seeded fake data only

_Key: `1-12-staging-deploy` · Priority: M · Depends on: 1.3, 1.6 · Sprint: 1_

### Story 1.13: Money in integer cents with nl-NL formatting

As a developer,
I want one money helper used everywhere,
So that amounts never have rounding errors.

**Acceptance Criteria:**

1. Amounts are stored and calculated as integer cents
2. Formatting shows € 7,50 in nl-NL; unit tests cover rounding of 10% commission

_Key: `1-13-money-utilities` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.14: Set up translations (nl-NL default, en)

As a developer,
I want all UI text in translation files,
So that the site ships in Dutch and English.

**Acceptance Criteria:**

1. nl-NL is the default locale; en is selectable
2. A test fails when a key is missing in either language

_Key: `1-14-i18n-setup` · Priority: M · Depends on: 1.2 · Sprint: 0_

### Story 1.15: Configure the verify-before-commit gate

As a team lead,
I want scripts/checks.env filled with the real lint, type-check, unit and browser test commands and the hooks active for everyone,
So that nothing untested can be committed.

**Acceptance Criteria:**

1. verify-story.sh runs every configured check and refuses on failure
2. A commit without verification is refused locally and rejected in CI (Verified-Tree)
3. CI build-test job runs the same commands

_Key: `1-15-verification-gate` · Priority: M · Brief: ADR-0003 · Depends on: 1.3, 1.4, 1.5 · Sprint: 0_

### Story 1.16: Browser tests on a device matrix, incl. Safari (WebKit)

As a developer,
I want browser tests on 20 real device sizes (phones and tablets in portrait and landscape, laptops, desktops) in Chromium and WebKit, failing on sideways scrolling, clipped or overlapping text, too-small touch targets and inputs under 16 px on touch widths,
So that phone layout bugs never reach review.

**Acceptance Criteria:**

1. Device matrix from docs/ux/responsive.md runs in CI in Chromium and WebKit (Safari engine)
2. Fails on: page wider than the viewport, clipped or overlapping text, touch targets under WCAG 2.5.8, inputs < 16 px at ≤ 1024 px, sticky bars covering > 40% of a landscape phone
3. A deliberately too-wide element fails the check
4. Screenshots kept as CI artifacts

_Key: `1-16-viewport-test-matrix` · Priority: M · Brief: Responsive · Depends on: 1.5 · Sprint: 1_

### Story 1.17: Browser testing for every AI tool

As a developer,
I want Playwright MCP set up and documented for Claude Code, Codex, Cursor and Copilot,
So that every TEST tool can test the app like a user.

**Acceptance Criteria:**

1. docs/team/browser-testing.md has working setup steps per tool
2. Each developer has run one sample browser test and saved evidence

_Key: `1-17-browser-test-tooling` · Priority: M · Brief: ADR-0003 · Depends on: 1.2 · Sprint: 0_

### Story 1.18: Install and pin BMAD with all team tools

As a team lead,
I want BMAD (BMM + Test Architect) installed once for all AI tools and pinned to one version,
So that everyone runs the same workflows.

**Acceptance Criteria:**

1. _bmad/ and tool folders committed
2. Command table in docs/team/bmad-rehberi.md matches the installed version

_Key: `1-18-bmad-install-pin` · Priority: M · Brief: Process · Sprint: 0_

## Epic 2: Design system and app shell

Shared components from the style guide, so every screen looks and behaves the same.

### Story 2.1: Implement the design tokens

As a developer,
I want colours, type, radius and spacing as shared tokens,
So that screens match the canvas.

**Acceptance Criteria:**

1. Tokens match the Style guide board
2. Text colours meet 4.5:1 contrast
3. Figtree for all UI text; Lora only on cover placeholders
4. Cream background #FBF6EF, sage buttons #4F7F66 (white text), deep green #3E6B55 for links and active states, orange accent #E8923A
5. Pill buttons (radius 999), cards radius 18, fields radius 12

_Key: `2-1-design-tokens` · Priority: M · Screen: StyleGuide · Depends on: 1.2, 1.15 · Sprint: 0_

### Story 2.2: Button component

As a developer,
I want one Button with primary, dark, secondary, danger, small and disabled variants,
So that buttons are consistent.

**Acceptance Criteria:**

1. All variants from the Style guide render
2. Touch target ≥ 44px; visible focus ring

_Key: `2-2-button-component` · Priority: M · Screen: StyleGuide · Depends on: 2.1 · Sprint: 1_

### Story 2.3: Form field components

As a developer,
I want input, select, textarea, checkbox and radio with label, hint and error,
So that forms are accessible by default.

**Acceptance Criteria:**

1. Every control has a label; errors use aria-invalid and aria-describedby
2. Matches the Style guide form controls

_Key: `2-3-form-components` · Priority: M · Screen: StyleGuide · Depends on: 2.1 · Sprint: 1_

### Story 2.4: Grade and status chips

As a developer,
I want chips for the four grades and order/shop statuses,
So that status is never colour alone.

**Acceptance Criteria:**

1. Each chip shows its word
2. Colours match the Style guide
3. Dutch labels: Als nieuw, Zeer goed, Goed, Redelijk

_Key: `2-4-grade-status-chips` · Priority: M · Screen: StyleGuide · Depends on: 2.1 · Sprint: 1_

### Story 2.5: Book card component (PO mockup)

As a developer,
I want the horizontal book card from the PO mockup: cover, title, author, grade chip of the cheapest copy, 'vanaf' price, number of offers and a heart,
So that every list uses the same card.

**Acceptance Criteria:**

1. Cover placeholder shows title and author when no image
2. Card links to the book page; '{n} aanbiedingen →' links to the offers
3. 4 cards per row from 1180 px, 2 on tablets, a swipeable row on phones

_Key: `2-5-book-card` · Priority: M · Screen: Main · Depends on: 2.1 · Sprint: 1_

### Story 2.6: Buyer header

As a visitor,
I want one header on every buyer page: logo, Home, Boeken, Genres ▾, Ontdekken ▾, likes, profile, cart and search with field selector,
So that I can navigate from anywhere.

**Acceptance Criteria:**

1. Matches BuyerHeader with the active item underlined
2. The main menu never hides: one row from 760 px, a second row under the logo below 760 px
3. Layout rules respond to the page width (container queries), not the browser window
4. Genres ▾ and Ontdekken ▾ open a dropdown on hover and keyboard focus; a click or tap opens the overview page
5. The heart always opens Favorieten (visitors see the login gate first)

_Key: `2-6-buyer-header` · Priority: M · Screen: BuyerHeader · Depends on: 2.2, 2.3 · Sprint: 1_

### Story 2.7: Footer

As a visitor,
I want a footer with discover, help and seller links,
So that I find help and legal pages.

**Acceptance Criteria:**

1. Matches the footer on Home
2. Links to terms, privacy, how grading works

_Key: `2-7-footer` · Priority: M · Screen: Main · Depends on: 2.1 · Sprint: 1_

### Story 2.8: Seller area: site header plus seller tabs

As a seller,
I want the normal site header on every seller page, with below it a breadcrumb 'Mijn account / Mijn boekwinkel', a link to my public shop and the shop tabs,
So that I always know I'm in my shop.

**Acceptance Criteria:**

1. Matches SellerHeader with the active tab highlighted
2. No separate seller header: the BuyerHeader stays on top so the site looks the same everywhere
3. Tabs scroll sideways on phones; 'Mijn account' returns to the account pages

_Key: `2-8-seller-header` · Priority: M · Screen: SellerHeader · Brief: S-07 · Depends on: 2.2 · Sprint: 1_

### Story 2.9: Admin layout and navigation

As a admin,
I want a left navigation with counters,
So that I reach every admin tool.

**Acceptance Criteria:**

1. Matches AdminNav
2. Only users with the admin role can open /admin

_Key: `2-9-admin-layout` · Priority: M · Screen: AdminNav · Depends on: 2.2 · Sprint: 1_

### Story 2.10: Empty, error and loading states

As a developer,
I want shared empty, 404, 500 and loading skeleton components,
So that no screen ships without them.

**Acceptance Criteria:**

1. All states on the States board exist as components
2. 404 and 500 pages use them

_Key: `2-10-state-components` · Priority: M · Screen: States · Depends on: 2.2 · Sprint: 1_

### Story 2.11: Mobile header and bottom navigation

As a visitor,
I want a compact header and bottom nav on phones,
So that the site is easy one-handed.

**Acceptance Criteria:**

1. Matches HomeMobile at 390 px
2. Main menu stays visible as a second header row
3. Bottom nav: Home, Genres, Favorieten, Account

_Key: `2-11-mobile-shell` · Priority: M · Screen: HomeMobile · Depends on: 2.6 · Sprint: 1_

### Story 2.12: Tabs and pagination components

As a developer,
I want shared tabs and pagination,
So that lists behave the same.

**Acceptance Criteria:**

1. Keyboard accessible; current page announced
2. Used on Genre and ListPage

_Key: `2-12-tabs-pagination` · Priority: M · Screen: Genre · Depends on: 2.2 · Sprint: 1_

### Story 2.13: Shared account menu (sidebar / tab row)

As a visitor,
I want one account menu on all account pages: Mijn profiel, Favorieten, Mijn bestellingen, Mijn boekwinkel, Instellingen, Uitloggen,
So that I always know where I am in my account.

**Acceptance Criteria:**

1. Sidebar from 900 px; below that a horizontal pill tab row above the content
2. Current page highlighted and announced (aria-current)
3. Used on Account, AccountSettings, Liked, Orders and OrderDetail

_Key: `2-13-account-menu-tabs` · Priority: M · Screen: Liked · Brief: V-01, V-04 · Depends on: 2.6 · Sprint: 1_

## Epic 3: Accounts and authentication

One login for everyone; profile, addresses and data rights.

### Story 3.1: User model

As a developer,
I want a users table with unique email, password hash, name, verified flag and roles,
So that accounts can be created.

**Acceptance Criteria:**

1. Email unique case-insensitively
2. Passwords hashed with a modern algorithm
3. Optional phone number on the profile, used only by Boekkring

_Key: `3-1-user-model` · Priority: M · Brief: B-01 · Depends on: 1.6 · Sprint: 1_

### Story 3.2: Register API

As a visitor,
I want to create an account with name, email and password,
So that I can like and buy.

**Acceptance Criteria:**

1. Password ≥ 10 characters; clear errors
2. Terms acceptance is required and stored with timestamp

_Key: `3-2-register-api` · Priority: M · Brief: B-01 · Depends on: 3.1 · Sprint: 1_

### Story 3.3: Register page

As a visitor,
I want the Create account form,
So that signing up is quick.

**Acceptance Criteria:**

1. Matches the Auth board register panel
2. After submit I see Check your email

_Key: `3-3-register-page` · Priority: M · Screen: Auth · Brief: B-01 · Depends on: 3.2, 2.3 · Sprint: 1_

### Story 3.4: Email verification

As a visitor,
I want a verification link valid for 24 hours with resend,
So that my account is confirmed.

**Acceptance Criteria:**

1. Unverified users cannot buy or open a shop
2. Resend is rate-limited

_Key: `3-4-email-verification` · Priority: M · Screen: Auth · Brief: B-01 · Depends on: 3.2, 1.10 · Sprint: 1_

### Story 3.5: Log in and log out

As a buyer,
I want to log in and return to the page I came from,
So that I continue where I was.

**Acceptance Criteria:**

1. Wrong credentials show one generic message
2. Profile menu appears after login

_Key: `3-5-login-logout` · Priority: M · Screen: Auth · Brief: B-01 · Depends on: 3.1, 2.3 · Sprint: 1_

### Story 3.6: Password reset

As a buyer,
I want to reset my password by email,
So that I'm never locked out.

**Acceptance Criteria:**

1. The request shows the same message whether or not the email exists
2. Reset link expires after 1 hour and works once

_Key: `3-6-password-reset` · Priority: M · Screen: Auth · Brief: B-01 · Depends on: 3.5, 1.10 · Sprint: 1_

### Story 3.7: Profile menu

As a buyer,
I want a profile dropdown from the profile icon: Mijn profiel, Favorieten, Mijn bestellingen, Mijn boekwinkel (or Start met verkopen), Instellingen, Uitloggen,
So that everything personal is in one place.

**Acceptance Criteria:**

1. Opens on hover and keyboard focus; a click opens Mijn profiel
2. Shows Start met verkopen without a shop and Mijn boekwinkel with one
3. Visitors see Inloggen and Account aanmaken

_Key: `3-7-profile-menu` · Priority: M · Screen: BuyerHeader · Brief: S-01 · Depends on: 3.5, 2.6 · Sprint: 1_

### Story 3.8: Login gate for likes and buying

As a visitor,
I want a prompt to log in when I tap the heart or add to cart,
So that I understand why and return to the same page.

**Acceptance Criteria:**

1. Matches the gate dialog on States
2. After login the action completes

_Key: `3-8-login-gate` · Priority: M · Screen: States · Brief: B-02 · Depends on: 3.5 · Sprint: 1_

### Story 3.9: Edit profile details

As a buyer,
I want to change my name and email,
So that my details stay correct.

**Acceptance Criteria:**

1. Changing email requires re-verification
2. Matches Account personal details
3. Mijn profiel holds only name, email and addresses; settings live on Instellingen

_Key: `3-9-profile-details` · Priority: M · Screen: Account · Brief: B-08 · Depends on: 3.5 · Sprint: 1_

### Story 3.10: Address book

As a buyer,
I want to add, edit, delete and set a default address,
So that checkout is fast.

**Acceptance Criteria:**

1. Dutch postcode format validated
2. Default address preselected at checkout

_Key: `3-10-address-book` · Priority: M · Screen: Account · Brief: B-08 · Depends on: 3.5 · Sprint: 1_

### Story 3.11: Settings page (Instellingen)

As a buyer,
I want a separate Instellingen page with login and security, email notifications, language and privacy,
So that I only get what I want.

**Acceptance Criteria:**

1. Matches AccountSettings
2. Order emails cannot be turned off
3. Marketing email is off by default
4. Linked from the profile menu and the account menu

_Key: `3-11-notification-settings` · Priority: M · Screen: AccountSettings · Brief: B-08 · Depends on: 3.9 · Sprint: 2_

### Story 3.12: Download my data

As a buyer,
I want to download all data Boekkring holds about me,
So that I can use my privacy rights.

**Acceptance Criteria:**

1. Export is a machine-readable file sent by email link
2. Contains profile, addresses, orders, likes, messages

_Key: `3-12-data-export` · Priority: M · Screen: AccountSettings · Brief: B-08 · Depends on: 3.9 · Sprint: 2_

### Story 3.13: Request account deletion

As a buyer,
I want to request deletion of my account,
So that my data is removed.

**Acceptance Criteria:**

1. Creates a request admins process; open orders block deletion with a clear message
2. Orders kept for tax law are anonymised

_Key: `3-13-deletion-request` · Priority: M · Screen: AccountSettings · Brief: B-08 · Depends on: 3.9 · Sprint: 2_

### Story 3.14: Role checks

As a developer,
I want server-side checks for visitor, buyer, seller and admin,
So that nobody reaches what they shouldn't.

**Acceptance Criteria:**

1. Every protected route and API has a test for an unauthorised role
2. Sellers cannot buy their own copies
3. Admin accounts cannot buy (capability matrix: Admin · Buy = No)
4. Visitors cannot like, buy or sell

_Key: `3-14-role-permissions` · Priority: M · Brief: Roles · Depends on: 3.5 · Sprint: 1_

### Story 3.15: Permission model with roles

As a developer,
I want roles as named sets of permissions (area × none/view/edit), checked on the server for every request,
So that access is precise and safe.

**Acceptance Criteria:**

1. Deny by default; every route declares its permission
2. Shop-scoped permissions for seller team members, platform-scoped for Boekkring staff
3. Nobody can grant a permission they don't hold; tests for privilege escalation
4. Permission changes are written to the audit log

_Key: `3-15-permission-model` · Priority: M · Screen: AdminRoles · Brief: PO 14 Dec, OWASP · Depends on: 3.14, 14.2 · Sprint: 5_

### Story 3.16: Two-factor authentication

As a buyer,
I want to protect my account with an authenticator app or security key,
So that a stolen password is not enough.

**Acceptance Criteria:**

1. TOTP and passkeys/security keys; recovery codes
2. Required for shop owners, every seller team member and every Boekkring staff account
3. Re-authentication for sensitive actions (payouts, roles, exports)

_Key: `3-16-two-factor-auth` · Priority: M · Screen: AccountSettings · Brief: PO 14 Dec · Depends on: 3.5 · Sprint: 1_

## Epic 4: Catalog data and book lookup

Editions, authors, genres and the lookup chain that fills book details.

### Story 4.1: Book edition model

As a developer,
I want an editions table (ISBN-13 unique when present, title, authors, publisher, year, language, format, pages, description, cover, source, added-by-seller flag),
So that there is one page per edition.

**Acceptance Criteria:**

1. ISBN-13 is unique; books without ISBN are allowed
2. Source is one of boekkring, isbndb, google, openlibrary, manual

_Key: `4-1-edition-model` · Priority: M · Brief: S-09 · Depends on: 1.6 · Sprint: 1_

### Story 4.2: Author and publisher models

As a developer,
I want authors and publishers with URL slugs,
So that they can have their own pages.

**Acceptance Criteria:**

1. Slugs are unique and stable
2. An edition can have several authors

_Key: `4-2-author-publisher-models` · Priority: M · Brief: V-06 · Depends on: 4.1 · Sprint: 1_

### Story 4.3: Genre tree model and starter set

As a developer,
I want a genre tree with ordering and book-genre links,
So that browsing by subject works.

**Acceptance Criteria:**

1. Starter set from the brief is seeded
2. A book can be in several genres

_Key: `4-3-genre-model` · Priority: M · Brief: V-04, A-04 · Depends on: 4.1 · Sprint: 1_

### Story 4.4: ISBN validation and conversion

As a developer,
I want ISBN-10/13 validation and 10→13 conversion,
So that lookups and duplicates use one format.

**Acceptance Criteria:**

1. Check digits validated; hyphens and spaces ignored
2. Unit tests with valid and invalid examples

_Key: `4-4-isbn-utils` · Priority: M · Brief: S-08 · Depends on: 1.2, 1.15 · Sprint: 0_

### Story 4.5: ISBNdb client

As a developer,
I want a client that fetches an edition by ISBN from ISBNdb,
So that most books are found.

**Acceptance Criteria:**

1. Maps title, authors, publisher, year, language, pages, cover
2. Handles not-found, timeouts and rate limits without crashing

_Key: `4-5-isbndb-client` · Priority: M · Brief: S-09 · Depends on: 4.4, 1.8 · Sprint: 1_

### Story 4.6: Google Books client

As a developer,
I want a Google Books fallback client,
So that books missing in ISBNdb are found.

**Acceptance Criteria:**

1. Same mapped fields as ISBNdb
2. Timeouts handled

_Key: `4-6-google-books-client` · Priority: M · Brief: S-09 · Depends on: 4.4 · Sprint: 1_

### Story 4.7: Open Library client

As a developer,
I want an Open Library fallback client,
So that older books are found.

**Acceptance Criteria:**

1. Same mapped fields
2. Timeouts handled

_Key: `4-7-open-library-client` · Priority: M · Brief: S-09 · Depends on: 4.4 · Sprint: 1_

### Story 4.8: Lookup chain: Boekkring → ISBNdb → Google Books → Open Library

As a seller,
I want book details filled in automatically,
So that I only add what is specific to my copy.

**Acceptance Criteria:**

1. Boekkring DB is checked first and returns instantly
2. External results are saved so the next seller finds them in Boekkring
3. Response says which source answered

_Key: `4-8-lookup-chain` · Priority: M · Screen: Listing · Brief: S-09 · Depends on: 4.1, 4.5, 4.6, 4.7 · Sprint: 1_

### Story 4.9: Find editions by title

As a seller,
I want to type a title and see matching editions with covers,
So that I can list books without a barcode.

**Acceptance Criteria:**

1. Shows up to 10 editions with cover, year, publisher
2. Picking one continues the listing

_Key: `4-9-title-edition-search` · Priority: M · Screen: Listing · Brief: S-08 · Depends on: 4.8 · Sprint: 2_

### Story 4.10: Store cover images

As a developer,
I want external covers copied to our storage with a placeholder fallback,
So that pages don't depend on other sites.

**Acceptance Criteria:**

1. Covers stored in 2 sizes
2. Missing cover shows the typographic placeholder

_Key: `4-10-cover-images` · Priority: M · Brief: S-09 · Depends on: 4.8, 1.11 · Sprint: 2_

### Story 4.11: Create a manual book

As a seller,
I want to save a book that no source knows,
So that vintage books can be listed.

**Acceptance Criteria:**

1. Title and author required; flagged added-by-seller
2. An existing ISBN joins that page instead of creating a duplicate

_Key: `4-11-manual-book-create` · Priority: M · Screen: ManualBook · Brief: S-10 · Depends on: 4.1, 4.4 · Sprint: 2_

### Story 4.12: Listing (copy) model

As a developer,
I want a listings table: edition, shop, price cents, ticked items, grade, rule version, note, storage ref, shipping options, status,
So that copies can be offered.

**Acceptance Criteria:**

1. Status: draft, active, paused, sold, removed
2. Grade and rule version stored on the listing

_Key: `4-12-listing-model` · Priority: M · Brief: S-11…S-15 · Depends on: 4.1 · Sprint: 2_

### Story 4.13: Best price and offer count per edition

As a developer,
I want best total price and number of active offers kept per edition,
So that lists and search are fast.

**Acceptance Criteria:**

1. Updated when a listing is published, edited, paused, sold or removed
2. Test covers each event

_Key: `4-13-best-price-aggregate` · Priority: M · Brief: V-01, V-02 · Depends on: 4.12 · Sprint: 2_

### Story 4.14: Classics rule

As a admin,
I want Classics = admin-tagged or published before a cut-off year,
So that the Classics row fills itself.

**Acceptance Criteria:**

1. Cut-off year is a setting
2. Admin tag overrides

_Key: `4-14-classics-rule` · Priority: M · Brief: V-01 · Depends on: 4.1 · Sprint: 2_

## Epic 5: Seller onboarding

A buyer opens a shop in four steps (profile, business and contact, payout, review); admins approve it. DAC7 is asked later, shipping is set in shop settings.

### Story 5.1: Shop model and status flow

As a developer,
I want a shops table with owner, identity, business, contact (name, email, phone), payout, shipping, DAC7 status and status,
So that a user can own one shop.

**Acceptance Criteria:**

1. Statuses: draft, pending, approved, needs-info, rejected, suspended
2. Allowed transitions are enforced and tested

_Key: `5-1-shop-model` · Priority: M · Brief: S-06 · Depends on: 3.1 · Sprint: 2_

### Story 5.2: Start selling entry point

As a buyer,
I want Start selling in my profile menu to open the registration,
So that I don't need a second account.

**Acceptance Criteria:**

1. Opens step 1 with my existing login
2. Becomes My bookshop once a shop exists

_Key: `5-2-start-selling-entry` · Priority: M · Screen: Menus · Brief: S-01 · Depends on: 5.1, 3.7 · Sprint: 2_

### Story 5.3: Registration stepper and autosave

As a seller,
I want a four-step stepper that saves my draft,
So that I can stop and continue later.

**Acceptance Criteria:**

1. Matches OnbSteps: Winkelprofiel, Bedrijf en contact, Uitbetaalrekening, Controleren en versturen
2. Every step autosaves; nothing is sent to Boekkring before step 4
3. No DAC7 or shipping step in the registration

_Key: `5-3-onb-stepper-autosave` · Priority: M · Screen: OnbSteps · Brief: S-01 · Depends on: 5.1, 2.3 · Sprint: 2_

### Story 5.4: Step 1: shop identity

As a seller,
I want to set shop name, link, logo and description,
So that buyers recognise my shop.

**Acceptance Criteria:**

1. Shop link unique, letters/digits/dashes
2. Description max 300 characters; logo optional

_Key: `5-4-onb-identity` · Priority: M · Screen: OnbIdentity · Brief: S-05 · Depends on: 5.3, 1.11 · Sprint: 2_

### Story 5.5: KVK and BTW id validators

As a developer,
I want validators for KVK (8 digits) and Dutch BTW id (NL + 9 digits + B + 2 digits),
So that errors are caught early.

**Acceptance Criteria:**

1. Clear error messages from the Onboarding board
2. Unit tests for valid and invalid formats

_Key: `5-5-kvk-btw-validators` · Priority: M · Screen: Onboarding · Brief: S-02 · Depends on: 1.2, 1.15 · Sprint: 0_

### Story 5.6: Step 2: business and contact details

As a seller,
I want to enter legal name, address, KVK, BTW id and a contact person with email and phone,
So that Boekkring knows I am a business.

**Acceptance Criteria:**

1. Uses the validators
2. Matches the Onboarding board
3. Contact email and phone are required, validated and stored for administrative use only
4. Email and phone are never shown to buyers or other sellers (Decision 53)

_Key: `5-6-onb-business` · Priority: M · Screen: Onboarding · Brief: S-02 · Depends on: 5.3, 5.5 · Sprint: 2_

### Story 5.7: Encrypt sensitive seller data

As a developer,
I want TIN and IBAN encrypted at rest and masked in the UI,
So that seller data is safe.

**Acceptance Criteria:**

1. Only last 4 digits shown
2. Access is logged

_Key: `5-7-encrypt-sensitive` · Priority: M · Brief: S-03, S-04 · Depends on: 5.1 · Sprint: 2_

### Story 5.8: DAC7 details when the threshold is reached

As a seller,
I want to be asked for my DAC7 details only when I reach 30 sales or €2,000 in a calendar year,
So that I don't fill in tax forms I don't need.

**Acceptance Criteria:**

1. Not part of the registration
2. Banner on Dashboard and an email when the threshold is reached, with counters (sales / revenue)
3. Matches SellerDac7; business fields prefilled from the shop
4. Payouts pause if not completed within [N] days (Decision 49)

_Key: `5-8-dac7-on-trigger` · Priority: M · Screen: SellerDac7 · Brief: S-03 · Depends on: 5.6, 5.7, 13.1 · Sprint: 5_

### Story 5.21: DAC7 threshold counter

As a developer,
I want a counter of sales and revenue per seller per calendar year that flags 30 sales or €2,000,
So that sellers are asked for DAC7 exactly when needed.

**Acceptance Criteria:**

1. Runs on every completed order; resets 1 January
2. Sets 'DAC7 needed' once, sends the email, logs the event
3. Unit tests at 29/30 sales and €1,999.99/€2,000

_Key: `5-21-dac7-threshold-job` · Priority: M · Brief: S-03, DAC7 law · Depends on: 13.1, 5.1 · Sprint: 5_

### Story 5.9: Seller account at the payment provider

As a developer,
I want a connected seller account created at the payment provider,
So that payouts can be made.

**Acceptance Criteria:**

1. Created on step 4
2. Provider ids stored; no card or bank data stored by Boekkring

_Key: `5-9-psp-seller-account` · Priority: M · Brief: S-04 · Depends on: 1.1, 5.1 · Sprint: 2_

### Story 5.10: Step 3: payouts via Stripe (embedded onboarding)

As a seller,
I want to set up payouts through Stripe's own onboarding inside Boekkring, with an explanation of why,
So that I trust why I'm asked for bank details or ID.

**Acceptance Criteria:**

1. Stripe Connect embedded 'Account onboarding' component; Stripe-hosted onboarding as fallback link
2. No own IBAN, ID or KYC fields; Boekkring stores only Stripe account id, status and last 4 digits
3. Business details from step 2 are prefilled
4. Upfront explanation that Stripe handles payouts and may ask for ID
5. Payouts stay on hold until Stripe reports payouts enabled; status shown

_Key: `5-10-onb-payout` · Priority: M · Screen: OnbPayout · Brief: S-04 · Depends on: 5.9, 5.7, 1.1 · Sprint: 2_

### Story 5.22: Keep Stripe requirements in sync

As a developer,
I want Stripe account webhooks that update payout status and show a banner when Stripe asks for more information,
So that sellers fix issues before payouts stop.

**Acceptance Criteria:**

1. account.updated handled idempotently
2. Dashboard banner and email when requirements are due
3. Bank account changes go through Stripe's account management component, never our own form

_Key: `5-22-stripe-requirements-sync` · Priority: M · Screen: Dashboard · Brief: PO 14 Dec · Depends on: 5.10 · Sprint: 3_

### Story 5.11: Shop shipping options

As a developer,
I want shipping options per shop (carrier, method, price, delivery days, tracking),
So that listings and cart can use them.

**Acceptance Criteria:**

1. At least one option required before listings go live (not to submit the application)
2. Prices in cents

_Key: `5-11-shipping-options-model` · Priority: M · Brief: S-05 · Depends on: 5.1 · Sprint: 2_

### Story 5.12: Shipping and returns in shop settings

As a seller,
I want to set handling time, shipping options and return policy in Winkelinstellingen after approval,
So that buyers know what to expect.

**Acceptance Criteria:**

1. Matches ShopShipping
2. Not part of the registration
3. Return window minimum 14 days
4. Listings cannot go live until one shipping option exists; OnbStatus links here

_Key: `5-12-shop-shipping-settings` · Priority: M · Screen: ShopShipping · Brief: S-05 · Depends on: 5.11, 5.16 · Sprint: 4_

### Story 5.13: Step 4: review and submit

As a seller,
I want a summary with edit links, terms and submit,
So that I send a complete application.

**Acceptance Criteria:**

1. Cannot submit with any missing required field; the step is named
2. Shows profile, business, contact and payouts; no DAC7 or shipping
3. Trader declaration and terms checkboxes are unticked by default (16.12)
4. Submit sets status Pending and emails me

_Key: `5-13-onb-review-submit` · Priority: M · Screen: OnbReview · Brief: S-06 · Depends on: 5.4, 5.6, 5.10 · Sprint: 3_

### Story 5.14: Application status page

As a seller,
I want to see Pending, Needs more information, Approved or Rejected with the message,
So that I know what happens next.

**Acceptance Criteria:**

1. Matches the four variants on OnbStatus
2. Needs-info links to the step to fix
3. Approved: first action is setting up shipping (ShopShipping)

_Key: `5-14-application-status-page` · Priority: M · Screen: OnbStatus · Brief: S-06 · Depends on: 5.13 · Sprint: 3_

### Story 5.15: Shop status emails

As a seller,
I want an email on every status change,
So that I don't have to check the site.

**Acceptance Criteria:**

1. Templates match Emails board
2. Includes the admin message when present

_Key: `5-15-shop-status-emails` · Priority: M · Screen: Emails · Brief: S-06 · Depends on: 5.13, 1.10 · Sprint: 3_

### Story 5.16: Shop settings page

As a seller,
I want to edit my shop details after approval in tabs,
So that my shop stays up to date.

**Acceptance Criteria:**

1. Tabs: Winkelprofiel, Bedrijf en contact, Uitbetaalrekening, Verzending en retouren, DAC7
2. Matches ShopSettings
3. Contact changes save without a new review

_Key: `5-16-shop-settings-page` · Priority: M · Screen: ShopSettings · Brief: S-05 · Depends on: 5.13, 2.8 · Sprint: 3_

### Story 5.23: Shop team and permissions

As a seller,
I want to invite team members with a role (Beheerder, Boekhouder, Verkoper, Inpakker, Klantenservice, Alleen bekijken),
So that I never share my password.

**Acceptance Criteria:**

1. Matches ShopTeam
2. Exactly one owner who cannot be removed; ownership transfer only via Boekkring support
3. Only the owner manages payouts (Stripe), business details, DAC7 and the team
4. Invitations by email, valid 7 days, can be revoked
5. 2FA required before a team member can open the shop
6. Team activity log with names

_Key: `5-23-shop-team` · Priority: M · Screen: ShopTeam · Brief: PO 14 Dec · Depends on: 3.15, 3.16, 5.16 · Sprint: 5_

### Story 5.17: Re-review after KVK or BTW id change

As a admin,
I want a shop sent back to review when KVK or BTW id changes,
So that payouts go to verified businesses only.

**Acceptance Criteria:**

1. Warning shown before saving
2. Listings stay visible; payouts pause until cleared; change is logged
3. Bank account changes are verified by Stripe, not by a Boekkring review

_Key: `5-17-re-review-on-change` · Priority: M · Screen: ShopSettings · Brief: Rules · Depends on: 5.16 · Sprint: 3_

### Story 5.18: Public shop page

As a visitor,
I want a shop page with logo, description, shipping, returns and its books,
So that I can trust and browse a shop.

**Acceptance Criteria:**

1. Matches ShopPublic
2. Header line shows only: Zakelijke verkoper · city · Verkopersinformatie · Melden (no KVK or btw number in the header)
3. Only approved, not suspended shops are visible

_Key: `5-18-public-shop-page` · Priority: M · Screen: ShopPublic · Brief: S-05 · Depends on: 5.1, 2.5 · Sprint: 2_

### Story 5.20: Seller information page (Verkopersinformatie)

As a buyer,
I want a separate page per shop with trade name, legal name, address, KVK number, btw number, returns, the seller's declaration and the date Boekkring checked the registration, plus a 'Bericht sturen' button,
So that I know who I buy from before I pay (DSA art. 30, ACM rules).

**Acceptance Criteria:**

1. Matches SellerInfo
2. Linked from the shop page and from the selected copy on the book page
3. No email address or phone number of the seller; contact only through Boekkring messages (Decision 53)

_Key: `5-20-seller-info-page` · Priority: M · Screen: SellerInfo · Brief: S-05, V-05 · Depends on: 5.18 · Sprint: 2_

### Story 5.19: Draft listings while pending

As a seller,
I want to create draft listings before approval,
So that I'm ready to sell on day one.

**Acceptance Criteria:**

1. Drafts allowed in draft/pending/needs-info
2. Publish is blocked until approved, with a message

_Key: `5-19-draft-while-pending` · Priority: M · Screen: OnbStatus · Brief: Onboarding · Depends on: 5.1, 4.12 · Sprint: 2_

## Epic 6: Listing and condition grading

Sellers list one copy at a time; Boekkring computes the grade.

### Story 6.1: Versioned checklist rules

As a developer,
I want checklist items (group, label, grade, hardcover-only) stored as versions,
So that grading can change without code.

**Acceptance Criteria:**

1. v1 seeded from the brief
2. Each listing references the version it was graded with

_Key: `6-1-checklist-rules-model` · Priority: M · Brief: A-06 · Depends on: 1.6 · Sprint: 2_

### Story 6.2: Grading engine

As a developer,
I want one pure function: ticked items + format + rule version → grade,
So that every grade is computed the same way.

**Acceptance Criteria:**

1. No visible flaws → Like New and is exclusive
2. Worst ticked item decides; 3+ ticked drop one level, floor Acceptable
3. Dust jacket item ignored unless hardcover; table-driven tests cover every item

_Key: `6-2-grading-engine` · Priority: M · Screen: Listing · Brief: S-11 · Depends on: 6.1 · Sprint: 2_

### Story 6.3: One input box: scan, ISBN or title

As a seller,
I want one box that detects ISBN-10, ISBN-13 or a title,
So that starting a listing takes seconds.

**Acceptance Criteria:**

1. ISBN goes to lookup; text goes to title search
2. Matches Listing top section

_Key: `6-3-one-input-box` · Priority: M · Screen: Listing · Brief: S-08 · Depends on: 4.8, 4.9, 2.8 · Sprint: 2_

### Story 6.4: Camera barcode scan on mobile

As a seller,
I want to scan the barcode with my phone camera,
So that I list a stack of books fast.

**Acceptance Criteria:**

1. Matches ListingMobile
2. Falls back to typing when camera permission is denied

_Key: `6-4-mobile-barcode-scan` · Priority: M · Screen: ListingMobile · Brief: S-08 · Depends on: 6.3 · Sprint: 2_

### Story 6.5: Confirm the edition

As a seller,
I want Is this your book? with the option to pick another edition,
So that my copy joins the right page.

**Acceptance Criteria:**

1. Shows the lookup source step reached
2. Existing ISBN always joins the existing page

_Key: `6-5-confirm-edition` · Priority: M · Screen: Listing · Brief: S-09 · Depends on: 6.3 · Sprint: 2_

### Story 6.6: Manual book form

As a seller,
I want a form for books no source knows,
So that vintage books can be listed.

**Acceptance Criteria:**

1. Matches ManualBook incl. duplicate-ISBN warning
2. Continues to the checklist after saving

_Key: `6-6-manual-book-form` · Priority: M · Screen: ManualBook · Brief: S-10 · Depends on: 4.11, 6.3 · Sprint: 2_

### Story 6.7: Checklist UI with live grade

As a seller,
I want to tick what applies and see the grade update,
So that the grade is fair and I can't pick it.

**Acceptance Criteria:**

1. Matches Listing checklist and computed grade panel
2. Grade cannot be edited; reason text explains the worst item

_Key: `6-7-checklist-ui` · Priority: M · Screen: Listing · Brief: S-11 · Depends on: 6.2, 2.3 · Sprint: 2_

### Story 6.8: Format toggle and dust jacket item

As a seller,
I want the dust-jacket item only for hardcovers,
So that the checklist fits my book.

**Acceptance Criteria:**

1. Switching to paperback clears the dust-jacket tick
2. Format defaults from the edition

_Key: `6-8-format-toggle-dust-jacket` · Priority: M · Screen: Listing · Brief: S-11 · Depends on: 6.7 · Sprint: 3_

### Story 6.9: Blocked conditions notice

As a seller,
I want to see that books with missing pages, unreadable text or active mold cannot be listed,
So that I don't list unsellable books.

**Acceptance Criteria:**

1. Shown under every checklist
2. Text comes from the rule version

_Key: `6-9-blocked-conditions` · Priority: M · Screen: Listing · Brief: S-11 · Depends on: 6.7 · Sprint: 3_

### Story 6.10: Price with net earnings preview

As a seller,
I want to set a price and see my earnings after commission,
So that I price with confidence.

**Acceptance Criteria:**

1. Uses the current commission rate for my shop
2. Shows commission and net before publishing

_Key: `6-10-price-net-earnings` · Priority: M · Screen: Listing · Brief: S-12 · Depends on: 6.7, 1.13 · Sprint: 3_

### Story 6.11: Choose shipping options per listing

As a seller,
I want to choose from my shop's shipping options,
So that buyers see delivery cost.

**Acceptance Criteria:**

1. At least one option required
2. Defaults to all shop options

_Key: `6-11-listing-shipping-options` · Priority: M · Screen: Listing · Brief: S-12 · Depends on: 5.11, 6.7 · Sprint: 3_

### Story 6.12: Photos of the actual copy

As a seller,
I want to add up to 6 photos of my copy,
So that buyers see my exact copy.

**Acceptance Criteria:**

1. Recommended message shown for Acceptable
2. Photos stored separately from the edition cover

_Key: `6-12-copy-photos` · Priority: M · Screen: Listing · Brief: S-13 · Depends on: 6.7, 1.11 · Sprint: 3_

### Story 6.13: Internal storage reference

As a seller,
I want a private storage reference per copy,
So that I find the book when it sells.

**Acceptance Criteria:**

1. Never shown to buyers
2. Searchable in Listings; printed on packing slip

_Key: `6-13-storage-reference` · Priority: M · Screen: Listing · Brief: S-14 · Depends on: 6.7 · Sprint: 3_

### Story 6.14: Description of the copy

As a seller,
I want an optional description of my copy that buyers see under the ticked items,
So that I can add detail.

**Acceptance Criteria:**

1. Max 500 characters, on desktop and mobile listing forms
2. Never changes the grade
3. Phone numbers, email addresses and links are blocked with a message (12.13)

_Key: `6-14-condition-note` · Priority: M · Screen: Listing · Brief: S-11 · Depends on: 6.7 · Sprint: 3_

### Story 6.15: Save as draft or publish

As a seller,
I want to save a draft or publish,
So that I control when it goes live.

**Acceptance Criteria:**

1. Publish requires grade, price and shipping
2. Publish blocked unless shop approved

_Key: `6-15-save-draft-publish` · Priority: M · Screen: Listing · Brief: S-15 · Depends on: 6.10, 6.11, 5.19 · Sprint: 3_

### Story 6.16: Listings page

As a seller,
I want a table of my listings with tabs and search by title, ISBN or storage ref,
So that my stock is manageable.

**Acceptance Criteria:**

1. Matches Listings
2. Tabs: All, Active, Drafts, Paused, Sold with counts

_Key: `6-16-listings-table` · Priority: M · Screen: Listings · Brief: S-15 · Depends on: 6.15, 2.12 · Sprint: 3_

### Story 6.17: Edit a listing

As a seller,
I want to edit price, checklist or photos,
So that my listing stays accurate.

**Acceptance Criteria:**

1. Changing the checklist recalculates the grade with the current rule version
2. Open orders keep their original snapshot

_Key: `6-17-edit-listing-regrade` · Priority: M · Screen: Listings · Brief: S-15 · Depends on: 6.16 · Sprint: 4_

### Story 6.18: Pause, resume and delete listings

As a seller,
I want to pause, resume or delete a listing,
So that sold-out or reserved books aren't bought.

**Acceptance Criteria:**

1. Paused listings hidden from buyers
2. Delete is blocked for listings in an open order

_Key: `6-18-pause-resume-delete` · Priority: M · Screen: Listings · Brief: S-15 · Depends on: 6.16 · Sprint: 4_

### Story 6.19: Count listing views

As a developer,
I want views counted per listing per day,
So that sellers see what doesn't sell.

**Acceptance Criteria:**

1. Bots and the seller's own views excluded
2. Privacy-friendly: no personal data stored

_Key: `6-19-listing-view-counter` · Priority: M · Brief: S-20 · Depends on: 4.12 · Sprint: 2_

### Story 6.20: Checklist on phones with pinned grade

As a seller,
I want the checklist in one column with the computed grade and Next pinned to the bottom,
So that I can grade a book holding it in my other hand.

**Acceptance Criteria:**

1. Matches ListingChecklistMobile
2. Touch targets ≥ 44px; works in landscape

_Key: `6-20-mobile-checklist` · Priority: M · Screen: ListingChecklistMobile · Brief: S-11 · Depends on: 6.7, 2.11 · Sprint: 3_

## Epic 7: Discovery: home, lists and genres

Readers discover books without searching.

### Story 7.1: Home page layout

As a visitor,
I want a home page like the PO mockup: hero with illustration and big search, an icon strip with the lists, and rows of book cards,
So that I start browsing straight away.

**Acceptance Criteria:**

1. Matches Main at desktop and HomeMobile on phones
2. No login needed
3. Strip links each go to their own page: Aanbevolen, Meest verkocht, Populaire boeken, Top 100, Klassiekers, Genres

_Key: `7-1-home-layout` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 2.5, 2.6 · Sprint: 2_

### Story 7.2: Home row component

As a visitor,
I want rows of book cards with See all,
So that I can go deeper.

**Acceptance Criteria:**

1. Each row shows cover, title, author, grade of the cheapest copy, 'vanaf' price and offer count
2. 'Bekijk meer' opens that row's own list page

_Key: `7-2-home-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.1 · Sprint: 2_

### Story 7.3: Curated list model

As a developer,
I want lists with source (manual, imported, automatic) and switch threshold,
So that the home page works before sales exist.

**Acceptance Criteria:**

1. Lists: Recommended, Most sold, Popular, Top 100, Classics
2. Automatic takes over once the threshold is reached

_Key: `7-3-curated-list-model` · Priority: M · Brief: A-03 · Depends on: 4.1 · Sprint: 2_

### Story 7.4: Recommended row (admin picks)

As a visitor,
I want a Recommended row,
So that I see good books immediately.

**Acceptance Criteria:**

1. MVP: admin picks
2. Falls back gracefully when empty

_Key: `7-4-recommended-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.2, 7.3 · Sprint: 2_

### Story 7.5: Most sold row

As a visitor,
I want the best sellers of the last 30 days,
So that I see what others buy.

**Acceptance Criteria:**

1. Completed orders in the last 30 days
2. Curated fallback until threshold

_Key: `7-5-most-sold-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.2, 7.3 · Sprint: 2_

### Story 7.6: Popular row

As a visitor,
I want books people are looking at,
So that I see what's trending.

**Acceptance Criteria:**

1. Initially from online sources / curated
2. Weights for likes and views are a setting

_Key: `7-6-popular-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.2, 7.3 · Sprint: 2_

### Story 7.7: Top 100 row and list

As a visitor,
I want an all-time Top 100,
So that I find proven favourites.

**Acceptance Criteria:**

1. Row on home + numbered list page
2. Initially seeded from online sources

_Key: `7-7-top100` · Priority: M · Screen: ListPage · Brief: V-01 · Depends on: 7.2, 7.3 · Sprint: 3_

### Story 7.8: Classics row

As a visitor,
I want a Classics row,
So that I find long-lasting titles.

**Acceptance Criteria:**

1. Uses the classics rule
2. See all works

_Key: `7-8-classics-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.2, 4.14 · Sprint: 3_

### Story 7.9: New arrivals row

As a visitor,
I want the newest listings,
So that I see fresh stock.

**Acceptance Criteria:**

1. Ordered by first listing date of the edition
2. Only editions with active offers

_Key: `7-9-new-arrivals-row` · Priority: M · Screen: Main · Brief: V-01 · Depends on: 7.2, 4.13 · Sprint: 3_

### Story 7.10: List pages with tabs (one page per list)

As a visitor,
I want a page for each list: Aanbevolen, Meest verkocht, Populaire boeken, Top 100, Klassiekers, Nieuw binnen,
So that I can browse a whole list.

**Acceptance Criteria:**

1. Matches ListRecommended, ListBestsellers, ListPopular, ListPage (Top 100), ListClassics and ListNew
2. Tabs switch between the lists; ranked lists (Meest verkocht, Populair, Top 100) show numbers
3. Each page says how the list is made, with a link to RankingInfo
4. Paginated, 24 per page

_Key: `7-10-discover-list-page` · Priority: M · Screen: ListBestsellers · Brief: V-01 · Depends on: 7.7, 2.12 · Sprint: 3_

### Story 7.11: Import bestseller lists

As a admin,
I want Popular and Top 100 seeded from public bestseller sources,
So that lists look alive at launch.

**Acceptance Criteria:**

1. Source and licence documented in an ADR
2. Weekly re-import; unmatched titles reported

_Key: `7-11-bestseller-import` · Priority: M · Screen: AdminLists · Brief: Decision 6 · Depends on: 7.3, 4.8 · Sprint: 3_

### Story 7.12: Genres menu

As a visitor,
I want a Genres menu from the admin genre tree,
So that I explore a subject.

**Acceptance Criteria:**

1. Dropdown from the header with all genres and 'Alle genres →'
2. Opens on hover and keyboard focus; a click opens the Genres overview
3. Keyboard and screen-reader accessible

_Key: `7-12-genres-menu` · Priority: M · Screen: BuyerHeader · Brief: V-04 · Depends on: 4.3, 2.6 · Sprint: 3_

### Story 7.13: Discover menu

As a visitor,
I want a Discover menu with the six lists,
So that I jump to a list.

**Acceptance Criteria:**

1. Dropdown from the header with the six lists and 'Alles ontdekken →'
2. Opens on hover and keyboard focus; a click opens the Ontdekken overview
3. On touch screens a tap opens the overview page

_Key: `7-13-discover-menu` · Priority: M · Screen: BuyerHeader · Brief: V-01 · Depends on: 2.6 · Sprint: 3_

### Story 7.18: Genres overview page

As a buyer,
I want one page with all main genres and their book counts,
So that I can browse by genre without knowing what to search for.

**Acceptance Criteria:**

1. Matches Genres
2. Each card opens its genre page
3. Counts come from the genre tree

_Key: `7-18-genres-overview` · Priority: M · Screen: Genres · Brief: V-04 · Depends on: 4.3, 7.12 · Sprint: 3_

### Story 7.19: Ontdekken overview page

As a buyer,
I want one page that shows all six lists with a preview of their books,
So that I can pick a list to browse.

**Acceptance Criteria:**

1. Matches Ontdekken
2. Each card shows four covers and opens its list page
3. Links to the Genres overview

_Key: `7-19-ontdekken-overview` · Priority: M · Screen: Ontdekken · Brief: V-01 · Depends on: 7.10, 7.13 · Sprint: 3_

### Story 7.14: Genre page

As a visitor,
I want a genre page with sub-genre chips, sorting and the shared list layout,
So that I narrow down a subject.

**Acceptance Criteria:**

1. Matches Genre
2. Same cards, filters and sorting as search

_Key: `7-14-genre-page` · Priority: M · Screen: Genre · Brief: V-04 · Depends on: 4.3, 2.5, 2.12 · Sprint: 3_

### Story 7.15: Author page

As a visitor,
I want an author page with their books,
So that I find all books by an author.

**Acceptance Criteria:**

1. Matches Author
2. Filters: publisher, language, format, grade

_Key: `7-15-author-page` · Priority: M · Screen: Author · Brief: V-06 · Depends on: 4.2, 2.5 · Sprint: 3_

### Story 7.16: Publisher and language pages

As a visitor,
I want publisher and language list pages,
So that I follow what interests me.

**Acceptance Criteria:**

1. Same layout as the author page
2. Linked from the book page

_Key: `7-16-publisher-language-pages` · Priority: M · Screen: Author · Brief: V-06 · Depends on: 7.15 · Sprint: 3_

### Story 7.17: Personal Recommended row

As a buyer,
I want recommendations from authors and genres I liked,
So that I find books I'll enjoy.

**Acceptance Criteria:**

1. Uses likes; falls back to admin picks
2. Explains why a book is shown

_Key: `7-17-personal-recommendations` · Priority: S · Screen: Main · Brief: B-07 · Depends on: 7.4, 9.8 · Sprint: phase 2_

## Epic 8: Search

Typo-tolerant search with filters.

### Story 8.1: Search index

As a developer,
I want editions indexed with title, authors, publisher, ISBN, best price, offer count and grades,
So that search is fast.

**Acceptance Criteria:**

1. Index updates within 1 minute of a listing change
2. Rebuild command exists

_Key: `8-1-search-index` · Priority: M · Brief: V-02 · Depends on: 4.13, 1.1 · Sprint: 3_

### Story 8.2: Search API with field selector

As a visitor,
I want to search all, title, author, publisher or ISBN,
So that I find a specific book fast.

**Acceptance Criteria:**

1. Field selector changes which fields match
2. Only editions with active offers by default

_Key: `8-2-search-api-fields` · Priority: M · Screen: Search · Brief: V-02 · Depends on: 8.1 · Sprint: 3_

### Story 8.3: Typo tolerance

As a visitor,
I want results despite small typos,
So that I don't need perfect spelling.

**Acceptance Criteria:**

1. 'mulish' finds Mulisch and says so with an option to search the original
2. Tests with 5 common misspellings

_Key: `8-3-typo-tolerance` · Priority: M · Screen: Search · Brief: V-02 · Depends on: 8.2 · Sprint: 3_

### Story 8.4: ISBN search opens the book

As a visitor,
I want an exact ISBN to open the book page,
So that I skip the results list.

**Acceptance Criteria:**

1. ISBN-10 and 13 both work
2. Unknown ISBN shows no-results state

_Key: `8-4-isbn-direct` · Priority: M · Screen: Search · Brief: V-02 · Depends on: 8.2, 4.4 · Sprint: 3_

### Story 8.5: Search results page

As a visitor,
I want results with cover, title, author, best price and number of offers,
So that I compare quickly.

**Acceptance Criteria:**

1. Matches Search
2. Result count and query shown

_Key: `8-5-results-page` · Priority: M · Screen: Search · Brief: V-02 · Depends on: 8.2, 2.5 · Sprint: 3_

### Story 8.6: Filters: genre, language, format

As a visitor,
I want to filter by genre, language and format,
So that I narrow a long list.

**Acceptance Criteria:**

1. Filters combine; counts update
2. Active filters shown as removable chips

_Key: `8-6-filters-genre-language-format` · Priority: M · Screen: Search · Brief: V-03 · Depends on: 8.5 · Sprint: 4_

### Story 8.7: Filters: grade and price

As a visitor,
I want to filter by condition grade and total price,
So that I only see copies I'd buy.

**Acceptance Criteria:**

1. Grade checkboxes and price range incl. shipping
2. Count updates

_Key: `8-7-filters-grade-price` · Priority: M · Screen: Search · Brief: V-03 · Depends on: 8.5 · Sprint: 4_

### Story 8.8: Sort results

As a visitor,
I want to sort by relevance, price, best condition, most sold, newest,
So that I see the best first.

**Acceptance Criteria:**

1. Default relevance
2. Sort persists while paging

_Key: `8-8-sort-options` · Priority: M · Screen: Search · Brief: V-03 · Depends on: 8.5 · Sprint: 4_

### Story 8.9: Filters in the URL

As a visitor,
I want filters and sort kept in the URL,
So that I can share and use Back.

**Acceptance Criteria:**

1. Reloading keeps the state
2. Back button restores the previous state

_Key: `8-9-filters-in-url` · Priority: M · Screen: Search · Brief: V-03 · Depends on: 8.6, 8.7, 8.8 · Sprint: 4_

### Story 8.10: No results state

As a visitor,
I want help when nothing matches,
So that I'm not stuck.

**Acceptance Criteria:**

1. Matches States 'No books match'
2. Suggests removing filters or searching by ISBN

_Key: `8-10-no-results` · Priority: M · Screen: States · Brief: V-02 · Depends on: 8.5, 2.10 · Sprint: 4_

### Story 8.11: Filters as a bottom sheet on phones

As a visitor,
I want filters in a bottom sheet with a Show results button on phones,
So that results stay visible and filtering is easy.

**Acceptance Criteria:**

1. Below 1024 px the filter column on Search collapses into a 'Filters (n actief)' button
2. On phones filters open as a bottom sheet with a Show results button (SearchMobile)
3. Result count on the button updates as filters change

_Key: `8-11-mobile-filter-sheet` · Priority: M · Screen: SearchMobile · Brief: V-03 · Depends on: 8.6, 8.7 · Sprint: 4_

## Epic 9: Book page and likes

One book page with many offers; likes saved in the profile.

### Story 9.1: Book summary block

As a visitor,
I want cover, title, author and key facts,
So that I recognise the book.

**Acceptance Criteria:**

1. Author, publisher, genre, language are links
2. Matches Book left block

_Key: `9-1-book-summary` · Priority: M · Screen: Book · Brief: V-05, V-06 · Depends on: 4.2, 2.6 · Sprint: 3_

### Story 9.2: Offers list

As a visitor,
I want one row per seller with grade, price, shipping, delivery time and Add to cart,
So that I compare copies.

**Acceptance Criteria:**

1. Matches Book offers
2. Only active listings of approved, not suspended shops
3. Each row shows the seller's rating and number of reviews

_Key: `9-2-offers-list` · Priority: M · Screen: Book · Brief: V-05 · Depends on: 4.12, 2.4 · Sprint: 3_

### Story 9.3: Offer sorting and filters

As a visitor,
I want to sort offers by best condition, lowest price or lowest total price, and filter them by condition and maximum price,
So that I find the copy I want quickly.

**Acceptance Criteria:**

1. Sort: Beste conditie (default, then lowest total), Laagste prijs, Laagste totaalprijs
2. Condition chips with counts; price chips tot € 5 / € 7,50 / € 10
3. Status line with result count and Filters wissen; empty state when nothing matches
4. Same controls on BookMobile as a sort pill, a filter pill and a chip row
5. Tests for ties

_Key: `9-3-offer-ordering` · Priority: M · Screen: Book · Brief: V-05, Decision 5 · Depends on: 9.2 · Sprint: 4_

### Story 9.4: Selected copy panel

As a buyer,
I want to see the selected copy's grade, only the checklist items the seller ticked for this copy, the seller's description and photos,
So that I know exactly what I'm buying.

**Acceptance Criteria:**

1. Under 'Wat de verkoper heeft aangevinkt' only ticked items are shown, grouped by category; empty categories are hidden
2. No ticks: 'Geen zichtbare gebreken'
3. Seller description shown under 'Beschrijving van de verkoper'; if empty, a short line says there is none
4. Updates on selection without reload

_Key: `9-4-selected-copy` · Priority: M · Screen: Book · Brief: B-03 · Depends on: 9.2 · Sprint: 4_

### Story 9.5: Book details section

As a visitor,
I want description, binding, language, author, year, publisher, pages, ISBN,
So that I know the edition.

**Acceptance Criteria:**

1. Matches Book details
2. Missing fields hidden, not empty

_Key: `9-5-book-details` · Priority: M · Screen: Book · Brief: V-05 · Depends on: 9.1 · Sprint: 4_

### Story 9.6: Related books

As a visitor,
I want more from this author and similar books,
So that I keep browsing.

**Acceptance Criteria:**

1. Max 6 per row
2. Only books with offers

_Key: `9-6-related-books` · Priority: M · Screen: Book · Brief: V-05 · Depends on: 9.1, 2.5 · Sprint: 4_

### Story 9.7: Book page on mobile

As a visitor,
I want the mobile order: cover and facts, offers, selected copy, details, related,
So that it works on my phone.

**Acceptance Criteria:**

1. Matches BookMobile
2. Add to cart reachable without horizontal scroll

_Key: `9-7-book-mobile` · Priority: M · Screen: BookMobile · Brief: V-05 · Depends on: 9.4, 9.5 · Sprint: 4_

### Story 9.8: Likes API

As a buyer,
I want to like and unlike a book,
So that I save books for later.

**Acceptance Criteria:**

1. Idempotent; one like per user per edition
2. Counts feed Popular

_Key: `9-8-likes-api` · Priority: M · Brief: B-02 · Depends on: 3.1, 4.1 · Sprint: 4_

### Story 9.9: Heart on cards and book page

As a buyer,
I want a heart on every card and the book page,
So that liking is one tap.

**Acceptance Criteria:**

1. aria-pressed reflects state
2. Visitors get the login gate, then the like is saved
3. The header heart opens Favorieten in one click

_Key: `9-9-like-buttons` · Priority: M · Screen: Book · Brief: B-02 · Depends on: 9.8, 3.8 · Sprint: 4_

### Story 9.10: Liked books page

As a buyer,
I want my liked books in my profile,
So that I find them again.

**Acceptance Criteria:**

1. Matches Liked
2. Uses the shared account menu (2.13)
3. Empty state from States

_Key: `9-10-liked-books-page` · Priority: M · Screen: Liked · Brief: B-02 · Depends on: 9.9 · Sprint: 4_

### Story 9.11: Book page SEO

As a visitor,
I want book pages that search engines understand,
So that people find Boekkring from Google.

**Acceptance Criteria:**

1. Clean URL with title slug and ISBN
2. Book structured data and meta description

_Key: `9-11-book-page-seo` · Priority: M · Screen: Book · Brief: — · Depends on: 9.1 · Sprint: 4_

### Story 9.12: Copy just sold

As a buyer,
I want a clear message when a copy is sold while I look,
So that I pick another one.

**Acceptance Criteria:**

1. Matches States 'This copy was just sold'
2. Offer disappears from the list

_Key: `9-12-sold-copy-state` · Priority: M · Screen: States · Brief: B-04 · Depends on: 9.2 · Sprint: 4_

### Story 9.13: Rate a seller after a completed order

As a buyer,
I want to rate a seller with 1–5 stars and an optional text, only when my order is completed,
So that others can trust good shops.

**Acceptance Criteria:**

1. Only orders with status Completed can be reviewed; one review per order, within [N] days (Decision 51)
2. Matches OrderReview; Orders shows Beoordelen on completed orders
3. API rejects reviews without a completed order (tested)

_Key: `9-13-seller-rating` · Priority: M · Screen: OrderReview · Brief: B-09 · Depends on: 11.1, 11.10 · Sprint: 7_

### Story 9.14: Reviews on the shop page

As a buyer,
I want the seller's average rating, the distribution and recent reviews marked Geverifieerde aankoop,
So that I can trust a shop.

**Acceptance Criteria:**

1. Matches ShopPublic #beoordelingen
2. Explains how reviews are checked (Omnibus): only buyers with a completed order, all reviews shown, newest first
3. Seller can reply once in public

_Key: `9-14-shop-reviews-section` · Priority: M · Screen: ShopPublic · Brief: B-09, Omnibus · Depends on: 9.13 · Sprint: 7_

### Story 9.15: Review moderation

As a admin,
I want to remove reviews that break the rules, with a reason,
So that reviews stay fair.

**Acceptance Criteria:**

1. Removal is logged in the audit log
2. Reviewer and seller are told why
3. Ratings recalculate after removal

_Key: `9-15-review-moderation` · Priority: M · Brief: B-09, A-12 · Depends on: 9.13, 14.2 · Sprint: 7_

## Epic 10: Cart, checkout and payment

Buy copies from several sellers in one payment.

### Story 10.1: Cart model

As a developer,
I want a cart per user with listing lines,
So that buyers can collect books.

**Acceptance Criteria:**

1. One line per listing (quantity is always 1)
2. Own listings cannot be added

_Key: `10-1-cart-model` · Priority: M · Brief: B-04 · Depends on: 4.12, 3.1 · Sprint: 4_

### Story 10.2: Add to cart

As a buyer,
I want Add to cart from an offer,
So that I collect books.

**Acceptance Criteria:**

1. Header cart count updates
2. Visitors get the login gate

_Key: `10-2-add-to-cart` · Priority: M · Screen: Book · Brief: B-04 · Depends on: 10.1, 9.2 · Sprint: 4_

### Story 10.3: Cart page grouped by seller

As a buyer,
I want my cart grouped by seller with shipping per seller,
So that I see the real total.

**Acceptance Criteria:**

1. Matches Cart
2. Summary shows books, shipping per seller, total

_Key: `10-3-cart-page` · Priority: M · Screen: Cart · Brief: B-04 · Depends on: 10.2, 5.11 · Sprint: 4_

### Story 10.4: Unavailable items in cart

As a buyer,
I want sold or paused copies marked in my cart,
So that I'm not surprised at checkout.

**Acceptance Criteria:**

1. Line greyed with link to other offers
2. Checkout blocked while unavailable lines remain

_Key: `10-4-cart-availability` · Priority: M · Screen: Cart · Brief: B-04 · Depends on: 10.3 · Sprint: 5_

### Story 10.5: Checkout: delivery address

As a buyer,
I want to choose or add a delivery address,
So that my books arrive.

**Acceptance Criteria:**

1. Default address preselected
2. Postcode + house number validated

_Key: `10-5-checkout-address` · Priority: M · Screen: Checkout · Brief: B-04 · Depends on: 10.3, 3.10 · Sprint: 5_

### Story 10.6: Checkout: shipping per seller

As a buyer,
I want to confirm shipping per seller,
So that I know when each parcel comes.

**Acceptance Criteria:**

1. Shows method, price and delivery per seller
2. Matches Checkout step 2

_Key: `10-6-checkout-shipping` · Priority: M · Screen: Checkout · Brief: B-04 · Depends on: 10.5 · Sprint: 5_

### Story 10.7: Orders split per seller

As a developer,
I want one order per seller created from the cart with amounts in cents and the commission rate stored,
So that each seller ships and is paid separately.

**Acceptance Criteria:**

1. Stores price, shipping, commission rate and amount per order
2. Payment groups the orders

_Key: `10-7-order-split-model` · Priority: M · Brief: B-04, A-08 · Depends on: 10.1, 1.13 · Sprint: 4_

### Story 10.8: Reserve copies during payment

As a developer,
I want copies reserved while the buyer pays,
So that two people can't buy the same copy.

**Acceptance Criteria:**

1. Reservation expires after 15 minutes
2. Concurrent purchase test: only one succeeds

_Key: `10-8-reserve-copies` · Priority: M · Brief: B-04 · Depends on: 10.7 · Sprint: 4_

### Story 10.9: Pay with iDEAL

As a buyer,
I want to pay with iDEAL,
So that I pay the Dutch way.

**Acceptance Criteria:**

1. Redirect to provider and back
2. Bank selection as in Checkout

_Key: `10-9-pay-ideal` · Priority: M · Screen: Checkout · Brief: B-04 · Depends on: 10.8, 1.1 · Sprint: 5_

### Story 10.10: Pay with card

As a buyer,
I want to pay with a credit or debit card,
So that I can pay without iDEAL.

**Acceptance Criteria:**

1. Card details only on the provider's page
2. 3-D Secure handled by provider

_Key: `10-10-pay-card` · Priority: M · Screen: Checkout · Brief: B-04 · Depends on: 10.9 · Sprint: 5_

### Story 10.11: Payment webhook

As a developer,
I want orders marked paid only by the provider's webhook,
So that payment status is trustworthy.

**Acceptance Criteria:**

1. Idempotent; signature verified
2. Failed or expired payments release reservations

_Key: `10-11-payment-webhook` · Priority: M · Brief: B-04 · Depends on: 10.9 · Sprint: 5_

### Story 10.12: Failed or cancelled payment

As a buyer,
I want a clear page when payment fails,
So that I can try again.

**Acceptance Criteria:**

1. Cart kept
2. Message names what happened

_Key: `10-12-payment-failure` · Priority: M · Screen: States · Brief: B-04 · Depends on: 10.11 · Sprint: 5_

### Story 10.13: Order confirmation page

As a buyer,
I want a confirmation that says how many parcels to expect,
So that I know what happens next.

**Acceptance Criteria:**

1. Matches OrderConfirm
2. Shown only after paid

_Key: `10-13-order-confirmation-page` · Priority: M · Screen: OrderConfirm · Brief: B-04 · Depends on: 10.11 · Sprint: 5_

### Story 10.14: Order confirmation email

As a buyer,
I want an email when my order is paid,
So that I have a record.

**Acceptance Criteria:**

1. Matches Emails 'Your order is paid'
2. Lists each seller

_Key: `10-14-order-confirmation-email` · Priority: M · Screen: Emails · Brief: B-04 · Depends on: 10.11, 1.10 · Sprint: 5_

### Story 10.15: Terms and withdrawal notice at checkout

As a buyer,
I want to accept the terms and see my withdrawal right,
So that the sale is legally clear.

**Acceptance Criteria:**

1. Checkbox required
2. Text reviewed by legal (placeholder until then)

_Key: `10-15-terms-withdrawal` · Priority: M · Screen: Checkout · Brief: Open point · Depends on: 10.6 · Sprint: 5_

### Story 10.16: Order invoice PDF

As a buyer,
I want an invoice per order,
So that I have proof of purchase.

**Acceptance Criteria:**

1. Shows seller business details and VAT
2. Downloadable from order detail

_Key: `10-16-order-invoice` · Priority: M · Screen: OrderDetail · Brief: B-08 · Depends on: 10.11 · Sprint: 5_

### Story 10.17: Checkout on phones with sticky pay bar

As a buyer,
I want collapsible checkout steps and the total with Pay pinned to the bottom,
So that paying on my phone is quick.

**Acceptance Criteria:**

1. Matches CheckoutMobile
2. Inputs 16px (no iOS zoom); safe-area padding

_Key: `10-17-mobile-checkout` · Priority: M · Screen: CheckoutMobile · Brief: B-04 · Depends on: 10.9, 2.11 · Sprint: 5_

## Epic 11: Orders and fulfilment

Sellers ship; buyers track and confirm.

### Story 11.1: Order status machine

As a developer,
I want order statuses Paid, Shipped, Delivered, Completed, Disputed, Refunded with allowed transitions,
So that orders can't skip steps.

**Acceptance Criteria:**

1. Every transition is timestamped
2. Invalid transitions rejected with tests

_Key: `11-1-order-status-machine` · Priority: M · Brief: B-05 · Depends on: 10.7 · Sprint: 4_

### Story 11.2: New order notification for sellers

As a seller,
I want an email and dashboard notice for a new order,
So that I ship on time.

**Acceptance Criteria:**

1. Matches Emails 'New order to ship'
2. Shows storage references

_Key: `11-2-new-order-seller-email` · Priority: M · Screen: Emails · Brief: S-16 · Depends on: 11.1, 1.10 · Sprint: 5_

### Story 11.3: Seller orders page

As a seller,
I want my orders in tabs To ship, Shipped, Delivered, Problems, All,
So that I see what to do.

**Acceptance Criteria:**

1. Matches SellerOrders
2. Shows days left to ship

_Key: `11-3-seller-orders-page` · Priority: M · Screen: SellerOrders · Brief: S-16 · Depends on: 11.1, 2.8 · Sprint: 5_

### Story 11.4: Seller order detail

As a seller,
I want an order page with books, storage refs, address and money breakdown,
So that I pack correctly.

**Acceptance Criteria:**

1. Matches SellerOrderDetail
2. Net amount after commission shown

_Key: `11-4-seller-order-detail` · Priority: M · Screen: SellerOrderDetail · Brief: S-16 · Depends on: 11.3 · Sprint: 5_

### Story 11.5: Packing slip PDF

As a seller,
I want a printable packing slip,
So that packing is quick and error-free.

**Acceptance Criteria:**

1. Matches PackingSlip (A4)
2. Shows storage references and buyer address

_Key: `11-5-packing-slip-pdf` · Priority: M · Screen: PackingSlip · Brief: S-16, S-14 · Depends on: 11.4 · Sprint: 5_

### Story 11.6: Print all packing slips

As a seller,
I want one PDF for all orders to ship,
So that I pack in one go.

**Acceptance Criteria:**

1. One page per order
2. Only To ship orders

_Key: `11-6-bulk-packing-slips` · Priority: M · Screen: SellerOrders · Brief: S-16 · Depends on: 11.5 · Sprint: 6_

### Story 11.7: Mark shipped with tracking

As a seller,
I want to enter carrier and tracking code and mark shipped,
So that the buyer can follow it.

**Acceptance Criteria:**

1. Order moves to Shipped; buyer emailed
2. Tracking code format checked per carrier

_Key: `11-7-mark-shipped` · Priority: M · Screen: SellerOrderDetail · Brief: S-17 · Depends on: 11.4 · Sprint: 5_

### Story 11.8: Carrier tracking links

As a buyer,
I want a link to the carrier's tracking page,
So that I see where my parcel is.

**Acceptance Criteria:**

1. PostNL, DHL, DPD templates
2. Unknown carrier shows the code only

_Key: `11-8-tracking-links` · Priority: M · Screen: OrderDetail · Brief: B-05 · Depends on: 11.7 · Sprint: 6_

### Story 11.9: My orders page

As a buyer,
I want a list of my orders with status,
So that I keep track.

**Acceptance Criteria:**

1. Matches Orders
2. One row per seller order

_Key: `11-9-buyer-orders-page` · Priority: M · Screen: Orders · Brief: B-05 · Depends on: 11.1 · Sprint: 5_

### Story 11.10: Order detail with timeline

As a buyer,
I want an order page with a status timeline,
So that I know when it arrives.

**Acceptance Criteria:**

1. Matches OrderDetail
2. Invoice download link

_Key: `11-10-buyer-order-detail` · Priority: M · Screen: OrderDetail · Brief: B-05 · Depends on: 11.9, 11.8 · Sprint: 6_

### Story 11.11: Confirm delivery

As a buyer,
I want to confirm I received my books,
So that the seller is paid sooner.

**Acceptance Criteria:**

1. Moves order to Delivered
2. Starts the 30-day dispute and payout timers

_Key: `11-11-confirm-delivery` · Priority: M · Screen: OrderDetail · Brief: B-05 · Depends on: 11.10 · Sprint: 6_

### Story 11.12: Auto-complete orders

As a developer,
I want orders delivered automatically after [N] days if the buyer does nothing,
So that payouts don't wait forever.

**Acceptance Criteria:**

1. Scheduled job; [N] is a setting
2. Buyer emailed before it happens

_Key: `11-12-auto-complete` · Priority: M · Brief: B-05 · Depends on: 11.11 · Sprint: 7_

### Story 11.13: Late shipment reminder

As a seller,
I want a reminder when an order is not shipped within handling time,
So that buyers don't wait.

**Acceptance Criteria:**

1. Email on the last day
2. Overdue orders flagged for admins

_Key: `11-13-handling-time-overdue` · Priority: M · Screen: SellerOrders · Brief: S-16 · Depends on: 11.3 · Sprint: 5_

### Story 11.14: Order status emails for buyers

As a buyer,
I want an email when my order ships and when it is delivered,
So that I don't need to check.

**Acceptance Criteria:**

1. Matches Emails 'Your books are on their way'
2. Includes tracking link

_Key: `11-14-buyer-status-emails` · Priority: M · Screen: Emails · Brief: B-05 · Depends on: 11.7, 1.10 · Sprint: 6_

### Story 11.15: Seller tables as cards on phones

As a seller,
I want orders, listings and statement as cards on phones,
So that I can run my shop from my phone.

**Acceptance Criteria:**

1. Matches SellerOrdersMobile below 768px
2. Mark shipped and packing slip reachable from the card

_Key: `11-15-seller-tables-as-cards` · Priority: M · Screen: SellerOrdersMobile · Brief: S-15, S-16 · Depends on: 11.3, 6.16 · Sprint: 5_

## Epic 12: Disputes and messaging

Problems are solved inside Boekkring, with admins deciding when needed.

### Story 12.1: Message threads (pre-sale and per order)

As a developer,
I want message threads between a buyer and a shop, optionally linked to an edition or an order,
So that conversations are traceable.

**Acceptance Criteria:**

1. Buyer and seller write; admins read order threads only when a problem or report is open, and every admin read is logged
2. Attachments allowed (images)
3. A thread can start from a book page or shop page without an order

_Key: `12-1-message-model` · Priority: M · Brief: S-18 · Depends on: 11.1 · Sprint: 5_

### Story 12.2: Buyer asks the seller a question

As a buyer,
I want to message a seller from the book page, the shop page, Verkopersinformatie or my order,
So that I can ask questions.

**Acceptance Criteria:**

1. Matches BuyerMessages
2. Buttons on Book, BookMobile, ShopPublic, SellerInfo and OrderDetail
3. Logged-in buyers only; seller notified

_Key: `12-2-buyer-message-seller` · Priority: M · Screen: BuyerMessages · Brief: S-18 · Depends on: 12.1 · Sprint: 5_

### Story 12.3: Seller messages page

As a seller,
I want my conversations in one place,
So that I answer quickly.

**Acceptance Criteria:**

1. Matches Messages
2. Filters: Alle, Vragen, Bestellingen, Problemen
3. Problem reports highlighted with the ticked items

_Key: `12-3-seller-messages-page` · Priority: M · Screen: Messages · Brief: S-18 · Depends on: 12.1, 2.8 · Sprint: 5_

### Story 12.13: Block contact details and off-platform payment in messages

As a buyer,
I want messages that contain phone numbers, email addresses or payment links to be held back with a clear note,
So that nobody is lured outside Boekkring.

**Acceptance Criteria:**

1. Detection for NL phone formats, email addresses, IBAN and payment links
2. Held messages go to an admin review queue; sender sees why
3. Also applied to listing descriptions (6.14)

_Key: `12-13-contact-detail-filter` · Priority: M · Screen: BuyerMessages · Brief: PO 14 Dec · Depends on: 12.1 · Sprint: 6_

### Story 12.14: Buyer messages page

As a buyer,
I want all my conversations with sellers in my account,
So that I find answers quickly.

**Acceptance Criteria:**

1. Matches BuyerMessages
2. Linked from the account menu and the header menu
3. Unread count shown

_Key: `12-14-buyer-messages-page` · Priority: M · Screen: BuyerMessages · Brief: PO 14 Dec · Depends on: 12.1, 12.2 · Sprint: 5_

### Story 12.4: Message notifications

As a buyer,
I want an email when I get a new message,
So that I don't miss replies.

**Acceptance Criteria:**

1. Batched max 1 per 15 minutes per thread
2. Link opens the thread

_Key: `12-4-message-notifications` · Priority: M · Screen: Emails · Brief: S-18 · Depends on: 12.1, 1.10 · Sprint: 5_

### Story 12.5: Dispute model

As a developer,
I want disputes with reason, claimed checklist items, photos and status,
So that admins have the evidence.

**Acceptance Criteria:**

1. Statuses: open, seller-replied, awaiting-decision, decided
2. Linked to order and listing

_Key: `12-5-dispute-model` · Priority: M · Brief: B-06 · Depends on: 11.1 · Sprint: 5_

### Story 12.6: Report a problem form

As a buyer,
I want to report that a copy doesn't match its grade, with photos,
So that I get a fair solution.

**Acceptance Criteria:**

1. Matches ReportProblem
2. Photos required; claimed checklist items stored

_Key: `12-6-report-problem-form` · Priority: M · Screen: ReportProblem · Brief: B-06 · Depends on: 12.5 · Sprint: 5_

### Story 12.7: 30-day report window

As a buyer,
I want to know how long I can report,
So that I act in time.

**Acceptance Criteria:**

1. Allowed until 30 days after delivery; days left shown
2. After the window the button is replaced by a message

_Key: `12-7-dispute-window` · Priority: M · Screen: ReportProblem · Brief: B-06, Decision 7 · Depends on: 12.6 · Sprint: 5_

### Story 12.8: Open dispute holds the payout

As a developer,
I want the seller payout for a disputed order held,
So that refunds are possible.

**Acceptance Criteria:**

1. Hold set on open, released on decision
2. Shown in seller Payouts as On hold · dispute

_Key: `12-8-dispute-holds-payout` · Priority: M · Screen: Payouts · Brief: B-06 · Depends on: 12.5, 13.3 · Sprint: 7_

### Story 12.9: Seller reply deadline

As a seller,
I want [N] days to reply to a problem report with a reminder,
So that problems don't stall.

**Acceptance Criteria:**

1. Reminder email before deadline
2. After deadline the buyer can ask Boekkring to decide

_Key: `12-9-seller-reply-deadline` · Priority: M · Screen: Messages · Brief: S-18 · Depends on: 12.3, 12.5 · Sprint: 5_

### Story 12.10: Admin disputes list

As a admin,
I want all open disputes with status and age,
So that nothing is forgotten.

**Acceptance Criteria:**

1. Matches AdminDisputes table
2. Sorted by oldest awaiting decision

_Key: `12-10-admin-disputes-list` · Priority: M · Screen: AdminDisputes · Brief: A-09 · Depends on: 12.5, 2.9 · Sprint: 5_

### Story 12.11: Decide a dispute

As a admin,
I want to see both sides' photos, ticked items and messages and decide full refund, partial refund or reject,
So that outcomes are fair.

**Acceptance Criteria:**

1. Reason required; both parties emailed
2. Decision logged in the audit log

_Key: `12-11-admin-dispute-decision` · Priority: M · Screen: AdminDisputes · Brief: A-09 · Depends on: 12.10, 14.2 · Sprint: 6_

### Story 12.12: Execute refunds

As a developer,
I want full and partial refunds sent through the payment provider,
So that the buyer gets their money.

**Acceptance Criteria:**

1. Partial amount ≤ order total
2. Commission recalculated on refunded amount; ledger updated

_Key: `12-12-refund-execution` · Priority: M · Brief: A-09 · Depends on: 12.11, 13.1 · Sprint: 6_

### Story 12.13: Correct the grade from a dispute

As a admin,
I want to correct the listing grade while deciding,
So that the record is right.

**Acceptance Criteria:**

1. Uses the grade override with dispute reference
2. Seller notified

_Key: `12-13-dispute-grade-fix` · Priority: M · Screen: AdminDisputes · Brief: A-07, A-09 · Depends on: 12.11, 14.9 · Sprint: 6_

## Epic 13: Payouts and seller money

Sellers understand what they earn and get paid after the hold.

### Story 13.1: Seller ledger

As a developer,
I want ledger entries per order: price, shipping, commission, refunds, net,
So that every euro is explainable.

**Acceptance Criteria:**

1. Entries are append-only
2. Sum per seller equals balance in tests

_Key: `13-1-ledger-model` · Priority: M · Brief: S-19 · Depends on: 10.7, 1.13 · Sprint: 4_

### Story 13.2: Commission calculation

As a developer,
I want commission from the default or a per-shop rate, stored on the order,
So that rate changes only affect new orders.

**Acceptance Criteria:**

1. 10% default, configurable
2. Commission on book price only, excluding shipping (confirm with PO)

_Key: `13-2-commission-calc` · Priority: M · Brief: A-08, Decision 4 · Depends on: 13.1 · Sprint: 6_

### Story 13.3: Payout eligibility (30-day hold)

As a developer,
I want an order payable 30 days after delivery when no dispute is open,
So that buyer protection works.

**Acceptance Criteria:**

1. Eligible date stored
2. Disputed orders excluded

_Key: `13-3-payout-eligibility` · Priority: M · Brief: Decision 7 · Depends on: 13.1, 11.11 · Sprint: 7_

### Story 13.4: Scheduled payouts

As a developer,
I want a scheduled job paying eligible balances to verified accounts,
So that sellers are paid automatically.

**Acceptance Criteria:**

1. Only approved shops with Stripe payouts enabled and no pause
2. Each payout has a reference and is idempotent

_Key: `13-4-payout-job` · Priority: M · Brief: S-19 · Depends on: 13.3, 5.10 · Sprint: 7_

### Story 13.5: Payouts page

As a seller,
I want available, on hold and paid-out totals,
So that I understand what I earn.

**Acceptance Criteria:**

1. Matches Payouts
2. Shows next payout date and masked IBAN

_Key: `13-5-payouts-page` · Priority: M · Screen: Payouts · Brief: S-19 · Depends on: 13.3, 2.8 · Sprint: 7_

### Story 13.6: Statement and CSV export

As a seller,
I want a statement per order with price, shipping, commission, net and payout date, as CSV,
So that my bookkeeping is easy.

**Acceptance Criteria:**

1. Matches Payouts statement
2. CSV opens correctly in Excel (nl-NL)

_Key: `13-6-statement-csv` · Priority: M · Screen: Payouts · Brief: S-19 · Depends on: 13.5 · Sprint: 7_

### Story 13.7: Paused payouts explained

As a seller,
I want to see why payouts are paused,
So that I can fix it.

**Acceptance Criteria:**

1. Reasons: not verified, in review, suspended, dispute
2. Link to the fix

_Key: `13-7-payout-pause-states` · Priority: M · Screen: Payouts · Brief: S-04 · Depends on: 13.5 · Sprint: 7_

### Story 13.8: Dashboard: to ship and recent orders

As a seller,
I want orders to ship and recent orders on my dashboard,
So that I run my shop from one place.

**Acceptance Criteria:**

1. Matches Dashboard 'To ship'
2. Mark shipped from the dashboard

_Key: `13-8-dashboard-to-ship` · Priority: M · Screen: Dashboard · Brief: S-16 · Depends on: 11.3 · Sprint: 6_

### Story 13.9: Dashboard: sales totals

As a seller,
I want sales per week and month and active listings,
So that I see how my shop does.

**Acceptance Criteria:**

1. Matches Dashboard KPI tiles
2. Numbers match the ledger

_Key: `13-9-dashboard-kpis` · Priority: S · Screen: Dashboard · Brief: S-20 · Depends on: 13.1 · Sprint: phase 2_

### Story 13.10: Dashboard: no views in 90 days

As a seller,
I want listings with no views in 90 days,
So that I can reprice or pause them.

**Acceptance Criteria:**

1. Uses view counter
2. Links to edit

_Key: `13-10-stale-listings` · Priority: S · Screen: Dashboard · Brief: S-20 · Depends on: 6.19 · Sprint: phase 2_

## Epic 14: Admin and compliance

Admins keep the marketplace trustworthy; every action is logged.

### Story 14.1: Admin access and 2FA

As a admin,
I want admin accounts protected with two-factor authentication,
So that the back office is safe.

**Acceptance Criteria:**

1. 2FA required for all Boekkring staff; security keys for super-admin and finance
2. Admin sessions expire after 8 hours
3. Access controlled by roles (14.26)

_Key: `14-1-admin-access` · Priority: M · Screen: AdminNav · Brief: Roles · Depends on: 3.14, 2.9 · Sprint: 4_

### Story 14.26: Admin roles, custom roles and staff

As a admin,
I want to create custom roles for the Boekkring team and to manage the role templates sellers can assign,
So that everyone has only the access they need.

**Acceptance Criteria:**

1. Matches AdminRoles: Boekkring-team and Winkelrollen tabs, permission matrix
2. Fixed roles (Super-admin, shop Eigenaar) cannot be edited
3. Changes to sensitive areas need approval by a second admin (four-eyes)
4. Temporary access with an end date for external parties; quarterly access review
5. Only a super-admin can grant super-admin

_Key: `14-26-admin-roles` · Priority: M · Screen: AdminRoles · Brief: PO 14 Dec · Depends on: 3.15, 14.1, 14.2 · Sprint: 6_

### Story 14.28: Contact details for admins

As a admin,
I want to see and use the email and phone of the shop and the buyer on shops, orders and disputes at any time,
So that I can reach both sides quickly.

**Acceptance Criteria:**

1. Contact card on AdminShops, AdminOrders, AdminDisputes and Admin with mailto/tel and a message link
2. Visible only to roles with access to that area; never to buyers or other sellers
3. Every view of contact details is written to the audit log

_Key: `14-28-admin-contact-details` · Priority: M · Screen: AdminOrders · Brief: PO 15 Dec · Depends on: 14.26, 14.2 · Sprint: 6_

### Story 14.27: View a shop as support, with consent

As a admin,
I want to view a seller's shop screens read-only after the seller grants access,
So that I can help without asking for passwords.

**Acceptance Criteria:**

1. Seller grants access for a limited time
2. Read-only, banner shown, every view logged

_Key: `14-27-seller-impersonation` · Priority: S · Brief: PO 14 Dec · Depends on: 14.26 · Sprint: phase 2_

### Story 14.2: Append-only audit log

As a developer,
I want every admin action and rule change logged with who, what, when, before, after, reason,
So that decisions can be explained.

**Acceptance Criteria:**

1. No update or delete path exists (tested)
2. Used by all admin stories

_Key: `14-2-audit-log-model` · Priority: M · Brief: A-12 · Depends on: 1.6 · Sprint: 4_

### Story 14.3: Audit log page

As a admin,
I want to filter and export the audit log,
So that I can answer questions later.

**Acceptance Criteria:**

1. Matches AdminAudit
2. CSV export

_Key: `14-3-audit-log-page` · Priority: M · Screen: AdminAudit · Brief: A-12 · Depends on: 14.2, 2.9 · Sprint: 4_

### Story 14.4: Shop applications queue

As a admin,
I want a queue of pending applications with KVK, BTW, DAC7 and payout checks,
So that only real vendors sell.

**Acceptance Criteria:**

1. Matches Admin board
2. Oldest first

_Key: `14-4-applications-queue` · Priority: M · Screen: Admin · Brief: A-01 · Depends on: 5.13, 2.9 · Sprint: 4_

### Story 14.5: Approve, reject or ask for info

As a admin,
I want to approve, reject with reason, or ask for more information,
So that applicants know where they stand.

**Acceptance Criteria:**

1. Reason required for reject and more info
2. Applicant emailed; action logged

_Key: `14-5-application-decisions` · Priority: M · Screen: Admin · Brief: A-01 · Depends on: 14.4, 14.2, 5.15 · Sprint: 4_

### Story 14.6: Shops list

As a admin,
I want all shops with status, listings, rating and dispute rate,
So that I spot problem shops.

**Acceptance Criteria:**

1. Matches AdminShops
2. Filter by status

_Key: `14-6-shops-list` · Priority: M · Screen: AdminShops · Brief: A-02 · Depends on: 5.1, 2.9 · Sprint: 4_

### Story 14.7: Suspend and reinstate a shop

As a admin,
I want to suspend or reinstate with a reason,
So that problem sellers are stopped quickly.

**Acceptance Criteria:**

1. Suspension hides listings and blocks new orders; open orders stay visible
2. Seller sees the suspended state; logged

_Key: `14-7-suspend-reinstate` · Priority: M · Screen: AdminShops · Brief: A-02 · Depends on: 14.6, 14.2 · Sprint: 4_

### Story 14.8: Find a listing

As a admin,
I want to open any listing by ID, ISBN or shop,
So that I can moderate quickly.

**Acceptance Criteria:**

1. Matches AdminListing
2. Shows ticked items and history

_Key: `14-8-listing-lookup` · Priority: M · Screen: AdminListing · Brief: A-07, A-10 · Depends on: 4.12, 2.9 · Sprint: 4_

### Story 14.9: Override a grade

As a admin,
I want to override a listing's grade with a reason,
So that wrong grades get fixed.

**Acceptance Criteria:**

1. Original, new grade, reason, admin logged
2. Buyers see the corrected grade

_Key: `14-9-grade-override` · Priority: M · Screen: AdminListing · Brief: A-07 · Depends on: 14.8, 14.2 · Sprint: 4_

### Story 14.10: Remove a listing or book page

As a admin,
I want to remove a listing or a whole book page with a reason,
So that fake or prohibited content goes.

**Acceptance Criteria:**

1. Seller notified with reason
2. Open orders unaffected; logged

_Key: `14-10-remove-content` · Priority: M · Screen: AdminListing · Brief: A-10 · Depends on: 14.8, 14.2 · Sprint: 6_

### Story 14.11: Manual books queue

As a admin,
I want a queue of seller-added books with possible duplicates,
So that the catalog stays clean.

**Acceptance Criteria:**

1. Matches AdminManualBooks
2. Similarity score shown

_Key: `14-11-manual-books-queue` · Priority: M · Screen: AdminManualBooks · Brief: A-05 · Depends on: 4.11, 2.9 · Sprint: 6_

### Story 14.12: Merge, edit or approve manual books

As a admin,
I want to merge into an existing page, edit and approve, or reject,
So that there are no duplicates.

**Acceptance Criteria:**

1. Merge moves offers to the existing page
2. Seller notified; logged

_Key: `14-12-merge-manual-book` · Priority: M · Screen: AdminManualBooks · Brief: A-05 · Depends on: 14.11, 14.2 · Sprint: 6_

### Story 14.13: Curated lists admin

As a admin,
I want to add, remove and reorder books per list and set the source,
So that the home page looks alive.

**Acceptance Criteria:**

1. Matches AdminLists
2. Switch threshold editable

_Key: `14-13-curated-lists-admin` · Priority: M · Screen: AdminLists · Brief: A-03 · Depends on: 7.3, 2.9 · Sprint: 6_

### Story 14.14: Genre tree admin

As a admin,
I want to add, rename, reorder and nest genres and assign books,
So that browsing stays logical.

**Acceptance Criteria:**

1. Matches AdminGenres
2. Deleting a genre with books asks where to move them

_Key: `14-14-genre-tree-admin` · Priority: M · Screen: AdminGenres · Brief: A-04 · Depends on: 4.3, 2.9 · Sprint: 6_

### Story 14.15: Checklist rules admin

As a admin,
I want to edit checklist items and publish a new version with a change note,
So that grading improves without a developer.

**Acceptance Criteria:**

1. Matches AdminChecklist
2. Existing listings keep their version; publish logged

_Key: `14-15-checklist-rules-admin` · Priority: M · Screen: AdminChecklist · Brief: A-06 · Depends on: 6.1, 14.2 · Sprint: 6_

### Story 14.16: Commission and timer settings

As a admin,
I want to set default and per-shop commission and the timers,
So that the business model can be tuned.

**Acceptance Criteria:**

1. Matches AdminSettings
2. Changes apply to new orders only; logged

_Key: `14-16-commission-settings` · Priority: M · Screen: AdminSettings · Brief: A-08 · Depends on: 13.2, 14.2 · Sprint: 6_

### Story 14.17: Shipping methods admin

As a admin,
I want to manage the carriers and methods sellers can choose,
So that options stay consistent.

**Acceptance Criteria:**

1. Matches AdminSettings shipping table
2. Deactivating a method keeps existing orders intact

_Key: `14-17-shipping-methods-admin` · Priority: M · Screen: AdminSettings · Brief: A-08 · Depends on: 5.11, 2.9 · Sprint: 6_

### Story 14.18: Process account deletion requests

As a admin,
I want a list of deletion requests to process,
So that privacy requests are handled.

**Acceptance Criteria:**

1. Anonymises personal data, keeps tax records
2. Logged

_Key: `14-18-deletion-requests-admin` · Priority: M · Screen: AdminAudit · Brief: B-08 · Depends on: 3.13, 14.2 · Sprint: 6_

### Story 14.19: Yearly DAC7 report (legal duty)

As a admin,
I want the yearly DAC7 report of reportable sellers, sent to the Belastingdienst by 31 January, with a copy to each seller first,
So that Boekkring meets its legal reporting duty.

**Acceptance Criteria:**

1. Includes every seller with 30 or more sales or more than €2,000 in the year (DAC7 threshold for goods)
2. Each reported seller receives a copy of their data before it is filed
3. Report format matches the Belastingdienst DAC7 portal / XML; corrections possible; export logged

_Key: `14-19-dac7-report` · Priority: M · Screen: AdminSettings · Brief: A-11, DAC7 law · Depends on: 5.8, 13.1, 14.2 · Sprint: 6_

### Story 14.20: Admin dashboard

As a admin,
I want totals for shops, listings, orders, sales and disputes,
So that I can steer the business.

**Acceptance Criteria:**

1. Daily, weekly, monthly
2. Dispute rate and share of manual books

_Key: `14-20-admin-dashboard` · Priority: S · Screen: Admin · Brief: A-13 · Depends on: 14.6 · Sprint: phase 2_

### Story 14.21: Admin edits any listing

As a admin,
I want to edit any listing's price, shipping, storage reference or checklist with a reason,
So that I can fix errors without the seller.

**Acceptance Criteria:**

1. Checklist edits regrade with the active rules; open orders keep their snapshot
2. Reason required; seller notified; before/after logged

_Key: `14-21-admin-edit-listing` · Priority: M · Screen: AdminListing · Brief: Capability matrix · Depends on: 14.8, 14.2 · Sprint: 6_

### Story 14.22: Admin orders overview

As a admin,
I want to search all orders by number, buyer, shop or status and open any order,
So that I can help buyers and sellers.

**Acceptance Criteria:**

1. Shows timeline, payment, shipping, messages and dispute
2. Admin actions on an order are logged

_Key: `14-22-admin-orders` · Priority: M · Screen: AdminOrders · Brief: A-09, capability matrix · Depends on: 11.1, 2.9 · Sprint: 6_

### Story 14.23: Admin payouts overview

As a admin,
I want to see balances, holds and payouts per shop and pause or release a payout with a reason,
So that money problems are handled.

**Acceptance Criteria:**

1. Pause/release requires a reason and is logged
2. Totals reconcile with the ledger

_Key: `14-23-admin-payouts` · Priority: M · Screen: AdminOrders · Brief: Capability matrix · Depends on: 13.4, 14.2 · Sprint: 7_

### Story 14.24: Admin edits a shop's settings

As a admin,
I want to correct a shop's settings on the seller's behalf,
So that support can fix mistakes.

**Acceptance Criteria:**

1. Same rules as the seller (KVK/BTW/IBAN changes trigger re-review)
2. Reason required; seller notified; logged

_Key: `14-24-admin-shop-settings` · Priority: M · Screen: AdminShops · Brief: Capability matrix · Depends on: 5.16, 14.2 · Sprint: 6_

### Story 14.25: Suspend or reinstate a user account

As a admin,
I want to suspend or reinstate any user with a reason,
So that abusive users are stopped.

**Acceptance Criteria:**

1. Suspended users cannot log in, like, buy or message; open orders continue
2. Statement of reasons sent; logged

_Key: `14-25-suspend-users` · Priority: M · Screen: AdminShops · Brief: Capability matrix, DSA Art. 17 · Depends on: 14.2, 3.5 · Sprint: 6_

### Story 14.26: Temporarily hide a listing

As a admin,
I want to hide a listing while I investigate, separate from removing it,
So that suspected problems stop selling without deleting data.

**Acceptance Criteria:**

1. Hidden listing not visible or buyable; seller sees why
2. Unhide or remove later; statement of reasons; logged

_Key: `14-26-hide-listing` · Priority: M · Screen: AdminListing · Brief: Capability matrix · Depends on: 14.8, 14.2 · Sprint: 6_

## Epic 15: Launch readiness

Legal, privacy, quality and operations work needed before real money flows.

### Story 15.1: Legal pages

As a visitor,
I want terms of sale, seller terms, privacy and cookie policy,
So that the site is legally sound.

**Acceptance Criteria:**

1. Texts provided by legal; placeholders until then
2. Linked from footer, checkout and onboarding

_Key: `15-1-legal-pages` · Priority: M · Screen: Main · Brief: Open point · Depends on: 2.7 · Sprint: 7_

### Story 15.2: Cookie consent

As a visitor,
I want to accept or decline non-essential cookies,
So that my privacy is respected.

**Acceptance Criteria:**

1. Non-essential cookies off until accepted
2. Choice changeable from the footer

_Key: `15-2-cookie-consent` · Priority: M · Screen: Main · Brief: Privacy · Depends on: 2.7 · Sprint: 7_

### Story 15.3: Rate limiting on login and sign-up

As a developer,
I want rate limits on auth, reset and lookup endpoints,
So that abuse is contained.

**Acceptance Criteria:**

1. Limits per IP and per account
2. Friendly message when hit

_Key: `15-3-auth-rate-limiting` · Priority: M · Brief: Security · Depends on: 3.5, 4.8 · Sprint: 7_

### Story 15.4: Security review

As a team lead,
I want an OWASP-based review of auth, payments, uploads and admin,
So that we launch without known holes.

**Acceptance Criteria:**

1. Findings filed as stories
2. No high-severity finding open at launch

_Key: `15-4-security-review` · Priority: M · Brief: Security · Depends on: 10.11, 14.1 · Sprint: 7_

### Story 15.5: Accessibility audit (WCAG 2.2 AA)

As a team lead,
I want key flows checked for accessibility,
So that everyone can use Boekkring.

**Acceptance Criteria:**

1. Home, search, book page, cart, checkout, listing flow tested with keyboard and screen reader
2. Findings filed
3. Touch targets meet WCAG 2.5.8 (24 px or enough spacing)
4. Checked in Safari (WebKit) on iPhone and iPad sizes

_Key: `15-5-accessibility-audit` · Priority: M · Brief: Quality · Depends on: 10.13, 6.15 · Sprint: 7_

### Story 15.6: Performance budget

As a developer,
I want fast home, search and book pages,
So that visitors don't leave.

**Acceptance Criteria:**

1. Largest Contentful Paint < 2.5 s on mid-range mobile
2. Budget checked in CI

_Key: `15-6-performance-budget` · Priority: M · Brief: Quality · Depends on: 9.7, 8.5 · Sprint: 7_

### Story 15.7: Backups and restore test

As a developer,
I want daily backups with a tested restore,
So that we never lose orders.

**Acceptance Criteria:**

1. Restore drill documented
2. Backups encrypted

_Key: `15-7-backups-restore` · Priority: M · Brief: Ops · Depends on: 1.12 · Sprint: 7_

### Story 15.8: Monitoring and alerts

As a developer,
I want alerts for downtime, error spikes and failed payouts,
So that we react before users complain.

**Acceptance Criteria:**

1. Alert routes to the team channel
2. Runbook per alert

_Key: `15-8-monitoring-alerts` · Priority: M · Brief: Ops · Depends on: 1.9, 13.4 · Sprint: 7_

### Story 15.9: Privacy-friendly analytics

As a team lead,
I want basic usage numbers without tracking people,
So that we learn what works.

**Acceptance Criteria:**

1. No personal data; respects consent
2. Funnel: home → book → cart → paid

_Key: `15-9-privacy-analytics` · Priority: M · Brief: Product · Depends on: 15.2 · Sprint: 7_

### Story 15.10: Fill the catalog with the first sellers' books

As a team lead,
I want a plan and tooling to help launch sellers list their first books,
So that the site is not empty at launch.

**Acceptance Criteria:**

1. Plan agreed with first sellers (bulk upload is phase 2)
2. Target number of listings at launch agreed

_Key: `15-10-first-catalog-import` · Priority: M · Brief: Open point · Depends on: 6.15 · Sprint: 7_

### Story 15.11: Go-live checklist

As a team lead,
I want a launch checklist run on production,
So that launch day is calm.

**Acceptance Criteria:**

1. Payment provider live keys, DNS, email domain, legal texts, backups verified
2. Rollback plan written

_Key: `15-11-go-live-checklist` · Priority: M · Brief: Ops · Depends on: 15.4, 15.5, 15.7, 15.8 · Sprint: 7_

## Epic 16: Legal and regulatory compliance (NL/EU)

Duties the law places on an online marketplace selling to consumers in the Netherlands, beyond the brief. Every story is reviewed by a lawyer or accountant before launch.

### Story 16.1: Compliance register and legal review

As a team lead,
I want docs/legal/compliance.md kept current and reviewed by a Dutch lawyer and accountant,
So that we know which law each feature satisfies.

**Acceptance Criteria:**

1. Each law lists the stories that implement it
2. Lawyer and accountant sign-off recorded before launch

_Key: `16-1-compliance-register` · Priority: M · Brief: Legal · Sprint: 0_

### Story 16.2: Show that every seller is a business, with its details

As a buyer,
I want to see on each offer and shop page that the seller is a trader, with legal name, address, KVK, BTW id and contact,
So that I know who I buy from and that consumer law applies.

**Acceptance Criteria:**

1. Offer row and selected copy show 'Zakelijke verkoper' with a link to Verkopersinformatie
2. Legal details (legal name, address, KVK, btw id) are on the seller information page (5.20); contact goes through messages
3. Details come from the approved shop data, never typed per listing
4. Admin shop review shows contact person, email and phone (internal only)

_Key: `16-2-trader-info-display` · Priority: M · Screen: Book · Brief: Omnibus, DSA Art. 30–31 · Depends on: 9.4, 5.20 · Sprint: 6_

### Story 16.3: Pre-contract information at checkout

As a buyer,
I want before I pay: that sellers are traders, my 14-day withdrawal right, who is responsible for what (seller vs Boekkring), total price incl. VAT and shipping per seller,
So that the sale is legally clear.

**Acceptance Criteria:**

1. Shown before the pay button on desktop and mobile
2. Links to terms, withdrawal form and ranking info; text approved by lawyer

_Key: `16-3-precontract-info` · Priority: M · Screen: Checkout · Brief: Consumer law (BW 6:230m), Omnibus · Depends on: 10.6, 16.5 · Sprint: 7_

### Story 16.4: How ranking works page

As a visitor,
I want a page that explains the main parameters that decide the order of search results and offers, and their relative importance,
So that I understand why I see what I see.

**Acceptance Criteria:**

1. Linked from search results and the offers list
2. Matches algorithms.md §2 and §9; no paid ranking (or disclosed if introduced)

_Key: `16-4-ranking-transparency` · Priority: M · Screen: RankingInfo · Brief: Omnibus, P2B Art. 5 · Depends on: 9.3, 8.8 · Sprint: 6_

### Story 16.5: 14-day right of withdrawal

As a buyer,
I want to withdraw from an order within 14 days after receiving it, using a simple form,
So that I can use my legal right as a consumer.

**Acceptance Criteria:**

1. Model withdrawal form available; request linked to the order and seller
2. Seller confirms receipt of the return; refund within 14 days incl. standard shipping; return costs per seller's policy if disclosed
3. Separate from problem reports (disputes)

_Key: `16-5-withdrawal-right` · Priority: M · Screen: Withdrawal · Brief: Consumer rights (Directive 2011/83/EU, BW 7) · Depends on: 11.10, 12.12 · Sprint: 6_

### Story 16.6: Price display rules

As a buyer,
I want all prices shown incl. VAT, with shipping shown before checkout and no misleading discounts,
So that prices are honest.

**Acceptance Criteria:**

1. Totals incl. VAT everywhere; shipping per seller before checkout
2. Any 'was' price uses the lowest price of the prior 30 days (Omnibus); none shown otherwise

_Key: `16-6-price-rules` · Priority: M · Screen: Book · Brief: Omnibus, Prijzenwet · Depends on: 9.2, 10.3 · Sprint: 6_

### Story 16.7: Report illegal content (notice and action)

As a visitor,
I want a 'Report' link on every listing, book page and shop to report illegal content,
So that illegal or counterfeit items are removed.

**Acceptance Criteria:**

1. Form asks reason, explanation, location and contact (optional for some categories); confirmation sent
2. Admin queue to decide; outcome and statement of reasons sent to reporter and seller

_Key: `16-7-report-illegal-content` · Priority: M · Screen: ReportContent · Brief: DSA Art. 16–17 · Depends on: 14.26, 14.10 · Sprint: 6_

### Story 16.8: Statement of reasons for every restriction

As a seller,
I want a clear statement of reasons whenever my listing, shop or account is restricted, suspended or terminated,
So that I understand the decision and can appeal.

**Acceptance Criteria:**

1. Template includes decision, facts, legal or terms ground, how to appeal
2. Shop termination announced at least 30 days in advance unless an exception applies (P2B)

_Key: `16-8-statement-of-reasons` · Priority: M · Screen: Emails · Brief: DSA Art. 17, P2B Art. 4 · Depends on: 14.7, 14.10, 14.25, 14.26 · Sprint: 6_

### Story 16.9: Appeal a decision

As a seller,
I want to appeal a moderation, suspension or dispute decision once,
So that mistakes can be corrected.

**Acceptance Criteria:**

1. Appeal form linked from every statement of reasons
2. Reviewed by a different admin; outcome logged and sent

_Key: `16-9-appeal-decision` · Priority: M · Screen: ReportContent · Brief: P2B Art. 11, DSA Art. 20 (good practice while small) · Depends on: 16.8 · Sprint: 6_

### Story 16.10: Contact points and company details

As a visitor,
I want Boekkring's company details and single points of contact for users and authorities,
So that anyone can reach Boekkring legally.

**Acceptance Criteria:**

1. Footer/legal page: legal name, address, KVK, BTW, email; DSA contact points for authorities and users
2. No link to the discontinued EU ODR platform

_Key: `16-10-contact-points-imprint` · Priority: M · Screen: LegalInfo · Brief: DSA Art. 11–12, E-commerce rules · Depends on: 2.7 · Sprint: 6_

### Story 16.11: Versioned terms with 15-day change notice

As a seller,
I want to be notified at least 15 days before seller terms change and to accept new versions,
So that changes are fair and traceable.

**Acceptance Criteria:**

1. Each acceptance stores version and time
2. Change notice email ≥ 15 days ahead; seller can close shop before it applies

_Key: `16-11-terms-versioning` · Priority: M · Screen: LegalInfo · Brief: P2B Art. 3, DSA Art. 14 · Depends on: 15.1, 5.13 · Sprint: 7_

### Story 16.12: Explicit trader declaration at registration

As a seller,
I want to tick an unticked declaration that I act as a business, my details are correct and I only offer lawful items, and accept the seller terms,
So that only real, lawful businesses sell.

**Acceptance Criteria:**

1. Two separate checkboxes on OnbReview, never pre-checked; submit is blocked until both are ticked
2. Stored: user id, timestamp, IP, terms version and the exact declaration text version
3. Shop and listings cannot go live without it; admin sees it on the application
4. KVK number checked against the register (manual by admin until an API is chosen)

_Key: `16-12-trader-self-certification` · Priority: M · Screen: OnbReview · Brief: DSA Art. 30 (good practice while small) · Depends on: 5.13 · Sprint: 7_

### Story 16.13: Product safety contact point and authority requests

As a admin,
I want a product-safety contact point and a process to act on authority orders and recalls,
So that Boekkring meets the GPSR duties of an online marketplace.

**Acceptance Criteria:**

1. Contact point registered in the EU Safety Gate portal
2. Authority removal orders handled within 2 working days; affected buyers and sellers informed

_Key: `16-13-product-safety-process` · Priority: M · Screen: LegalInfo · Brief: GPSR Art. 22 · Depends on: 14.26 · Sprint: 7_

### Story 16.14: Seller VAT scheme and correct invoices

As a seller,
I want to choose my VAT scheme (regular 9% for books, margin scheme, or small-business exemption) so buyer invoices are correct,
So that invoices meet Dutch VAT rules.

**Acceptance Criteria:**

1. Margin-scheme invoices show no VAT amount; regular invoices show 9% for books
2. Boekkring's commission invoice to sellers includes 21% VAT; accountant approves templates

_Key: `16-14-vat-scheme-invoices` · Priority: M · Screen: Onboarding · Brief: Wet OB (VAT), accountant · Depends on: 5.6, 10.16 · Sprint: 7_

### Story 16.15: GDPR processing register and processor agreements

As a team lead,
I want a register of processing activities and signed data processing agreements with every processor,
So that personal data use is lawful and documented.

**Acceptance Criteria:**

1. Register lists purposes, legal bases, retention per data type
2. DPAs with payment, hosting, email, search and analytics providers; DPIA screening done

_Key: `16-15-gdpr-records-dpa` · Priority: M · Brief: GDPR (AVG) · Depends on: 1.1 · Sprint: 0_

### Story 16.16: Data retention and deletion jobs

As a developer,
I want personal data deleted or anonymised automatically after its retention period,
So that we keep no more than needed.

**Acceptance Criteria:**

1. Retention periods from the register, enforced by scheduled jobs
2. Tax records kept 7 years; tests prove deletion

_Key: `16-16-retention-jobs` · Priority: M · Brief: GDPR (AVG), Fiscal retention · Depends on: 16.15, 3.13 · Sprint: 7_

### Story 16.17: Data breach procedure

As a team lead,
I want a tested procedure to report data breaches,
So that we can notify the Autoriteit Persoonsgegevens within 72 hours.

**Acceptance Criteria:**

1. Runbook with roles, AP notification and user notification
2. One table-top exercise before launch

_Key: `16-17-breach-procedure` · Priority: M · Brief: GDPR Art. 33–34 · Depends on: 15.8 · Sprint: 7_

### Story 16.18: Accessibility statement

As a visitor,
I want an accessibility statement that explains how Boekkring meets the accessibility requirements and how to report a problem,
So that Boekkring is ready for the European Accessibility Act.

**Acceptance Criteria:**

1. Statement page linked in the footer; contact for accessibility issues
2. Based on the WCAG 2.2 AA audit (15.5)

_Key: `16-18-accessibility-statement` · Priority: M · Screen: LegalInfo · Brief: EAA (Toegankelijkheidswet) · Depends on: 15.5 · Sprint: 7_

### Story 16.19: Email marketing consent rules

As a buyer,
I want marketing email only with my opt-in, and a one-click unsubscribe in every mail,
So that my inbox is respected.

**Acceptance Criteria:**

1. Opt-in unticked by default; consent time stored
2. Unsubscribe link in every marketing email works without login

_Key: `16-19-marketing-consent` · Priority: M · Screen: Account · Brief: Telecommunicatiewet (spam), GDPR · Depends on: 3.11 · Sprint: 7_

### Story 16.20: No unjustified geo-blocking

As a visitor,
I want access the site from any EU country and buy with a Dutch delivery address,
So that Boekkring follows the EU geo-blocking rules.

**Acceptance Criteria:**

1. No IP-based blocking or redirects
2. Checkout accepts EU buyers with a Dutch delivery address during the NL-only phase

_Key: `16-20-no-geoblocking` · Priority: M · Screen: Checkout · Brief: Geo-blocking Regulation (EU) 2018/302 · Depends on: 10.5 · Sprint: 7_

## Epic 17: Later phases (from the brief)

Scope the brief puts after the MVP. Kept here so nothing from the brief is lost; planned after launch.

### Story 17.1: Bulk upload with one-time condition exemption

As a seller,
I want to upload many listings at once, with a one-time exemption for my first catalog import,
So that I can move a large stock quickly.

**Acceptance Criteria:**

1. Defined with the PO in phase 2

_Key: `17-1-bulk-upload` · Priority: C · Brief: S-21, Phase 2 · Sprint: phase 2_

### Story 17.2: Belgium: Bancontact, Belgian shipping and VAT

As a buyer,
I want to buy from Belgium with Bancontact,
So that Boekkring grows to Belgium.

**Acceptance Criteria:**

1. Defined in phase 2

_Key: `17-2-belgium` · Priority: C · Brief: Phase 2 · Sprint: phase 2_

### Story 17.3: Stock sync with bol

As a seller,
I want my stock synced with bol,
So that a book sold elsewhere is not sold twice.

**Acceptance Criteria:**

1. Defined in phase 2

_Key: `17-3-bol-stock-sync` · Priority: C · Brief: Phase 2 · Sprint: phase 2_

### Story 17.4: Carrier shipping labels

As a seller,
I want to print carrier labels from Boekkring,
So that shipping is faster.

**Acceptance Criteria:**

1. Defined in phase 2

_Key: `17-4-carrier-labels` · Priority: C · Brief: Phase 2 · Sprint: phase 2_

### Story 17.5: Seller API

As a seller,
I want an API to manage listings and orders,
So that large shops can integrate.

**Acceptance Criteria:**

1. Defined in phase 3

_Key: `17-5-seller-api` · Priority: C · Brief: Phase 3 · Sprint: phase 2_

### Story 17.6: Promoted listings

As a seller,
I want to promote listings,
So that I can sell faster.

**Acceptance Criteria:**

1. Must be labelled as paid and disclosed in ranking info (Omnibus)

_Key: `17-6-promoted-listings` · Priority: C · Brief: Phase 3 · Sprint: phase 2_

### Story 17.7: Mobile app (iOS and Android)

As a buyer,
I want a native app using the same API,
So that I can use Boekkring as an app.

**Acceptance Criteria:**

1. Defined in phase 3; reuses API, domain and i18n packages

_Key: `17-7-mobile-app` · Priority: C · Brief: Phase 3 · Sprint: phase 2_

### Story 17.8: Automatic KVK and BTW register checks

As a admin,
I want KVK and BTW ids checked automatically against official registers,
So that fake businesses are caught early.

**Acceptance Criteria:**

1. Defined later (brief: later improvement)

_Key: `17-8-register-auto-check` · Priority: C · Brief: Brief: later improvement · Sprint: phase 2_
