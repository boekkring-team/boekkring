# Data model (draft for the BMAD Architect)

Relational, technology-neutral (fits PostgreSQL). The Architect confirms or changes it
in `_bmad-output/planning-artifacts/architecture.md`; until then, model stories follow
this draft. Conventions:

- `id` is a surrogate key (UUID or bigint, Architect decides); `*_id` are foreign keys.
- **Money in integer cents** (`*_cents`). **Rates in basis points** (`*_bp`, 1000 = 10%).
- Timestamps in UTC (`*_at`). Soft states use explicit `status` columns, never deletion.
- **Snapshots**: orders copy everything they show (title, grade, ticked items, address,
  shipping, commission rate) so later edits never change a past order.
- Encrypted at rest: `tin_enc`, `iban_enc` (only last 4 digits stored in clear).

## Entity overview

```mermaid
erDiagram
    USER ||--o{ ADDRESS : has
    USER ||--o{ LIKE : gives
    USER ||--o| SHOP : owns
    USER ||--o| CART : has
    EDITION ||--o{ LIKE : receives
    EDITION }o--o{ AUTHOR : "written by"
    EDITION }o--|| PUBLISHER : "published by"
    EDITION }o--o{ GENRE : "in"
    GENRE ||--o{ GENRE : parent
    SHOP ||--o{ SHOP_SHIPPING_OPTION : offers
    SHIPPING_METHOD ||--o{ SHOP_SHIPPING_OPTION : "used in"
    SHOP ||--o{ LISTING : lists
    EDITION ||--o{ LISTING : "copy of"
    CHECKLIST_VERSION ||--o{ CHECKLIST_ITEM : contains
    CHECKLIST_VERSION ||--o{ LISTING : "graded with"
    LISTING ||--o{ LISTING_PHOTO : has
    CART ||--o{ CART_ITEM : contains
    LISTING ||--o{ CART_ITEM : "in"
    PAYMENT ||--|{ ORDER : pays
    USER ||--o{ ORDER : buys
    SHOP ||--o{ ORDER : sells
    ORDER ||--|{ ORDER_ITEM : contains
    LISTING ||--o| ORDER_ITEM : "sold as"
    ORDER ||--o{ ORDER_EVENT : history
    ORDER ||--o| MESSAGE_THREAD : has
    MESSAGE_THREAD ||--o{ MESSAGE : contains
    ORDER ||--o| DISPUTE : may_have
    DISPUTE ||--o{ DISPUTE_PHOTO : evidence
    ORDER ||--o{ REFUND : may_have
    SHOP ||--o{ LEDGER_ENTRY : earns
    ORDER ||--o{ LEDGER_ENTRY : creates
    SHOP ||--o{ PAYOUT : receives
    PAYOUT ||--|{ LEDGER_ENTRY : settles
    CURATED_LIST ||--o{ CURATED_LIST_ITEM : contains
    EDITION ||--o{ CURATED_LIST_ITEM : "listed in"
    USER ||--o{ AUDIT_LOG : "acts (admin)"
```

## Tables

### Accounts

| Table | Key columns | Notes |
|---|---|---|
| `users` | email (unique, case-insensitive), password_hash, name, phone (optional, Boekkring only), email_verified_at, roles (buyer / admin), marketing_opt_in, terms_accepted_at, locale, deleted_at | Seller = user with a shop, not a role |
| `addresses` | user_id, label, name, street, house_number, postcode, city, country (NL), is_default | Exactly one default per user |
| `email_tokens` | user_id, purpose (verify/reset), token_hash, expires_at, used_at | Verify: 24 h, reset: 1 h |
| `likes` | user_id, edition_id, created_at | Unique (user_id, edition_id) |
| `data_requests` | user_id, type (export/deletion), status, requested_at, done_at, done_by | B-08 |

### Catalog

| Table | Key columns | Notes |
|---|---|---|
| `editions` | isbn13 (unique, nullable), title, subtitle, publisher_id, year, language, format (hardcover/paperback/pocket/other), pages, description, cover_url, source (boekkring/isbndb/google/openlibrary/manual), added_by_seller (bool), review_status (manual books), classic_tag (bool), best_total_cents, best_grade, offer_count, slug | `best_*` and `offer_count` are maintained aggregates (algorithms §4) |
| `authors` / `edition_authors` | name, slug / edition_id, author_id, position | |
| `publishers` | name, slug | |
| `genres` / `edition_genres` | name, slug, parent_id, position / edition_id, genre_id | Tree editable by admins |
| `lookup_cache` | isbn13, source, payload, fetched_at, found (bool) | Avoids hammering external APIs |

### Shops

| Table | Key columns | Notes |
|---|---|---|
| `shops` | owner_user_id (unique), slug (unique, immutable), name, logo_url, description (≤ 300), status, legal_name, kvk (8 digits), btw_id, business_address, seller_type (business), contact_name, contact_email, contact_phone (internal, for Boekkring only; never shown to buyers), dac7_status (not_needed / needed / complete), dac7_needed_at, tin_enc, tin_country, stripe_account_id, stripe_payouts_enabled, stripe_requirements_due (json), bank_last4 (from Stripe; no IBAN or ID stored by Boekkring), trader_declared_at, trader_declaration_version, terms_version_accepted, handling_days, return_days, return_paid_by, return_policy, commission_bp (nullable = default), submitted_at, approved_at | Status machine in `flows.md` §2 |
| `seller_year_counters` | shop_id, year, completed_sales, revenue_cents | DAC7 trigger at 30 sales or €2,000 (story 5.21) |
| `seller_reviews` | id, order_id (unique), shop_id, buyer_user_id, stars (1–5), text, created_at, seller_reply, seller_reply_at, removed_at, removed_reason | Only for orders with status Completed (story 9.13) |
| `shop_status_events` | shop_id, from, to, reason, actor_id, at | Also mirrored in `audit_log` for admin actions |
| `shipping_methods` | carrier, name, has_tracking, suggested_cents, active | Admin catalog (A-08) |
| `shop_shipping_options` | shop_id, method_id, price_cents, days_min, days_max | ≥ 1 per shop |

### Listings and grading

| Table | Key columns | Notes |
|---|---|---|
| `checklist_versions` | version (int, unique), published_at, published_by, note, active (one true) | A-06 |
| `checklist_items` | version_id, key (stable, e.g. `shelf_wear`), group, label_nl, label_en, grade (0–3), hardcover_only, position, minor (bool) | Grade: 0 Like New, 1 Very Good, 2 Good, 3 Acceptable |
| `listings` | edition_id, shop_id, status, price_cents, format, no_visible_flaws (bool), ticked_keys (array), checklist_version_id, grade, grade_override (nullable), override_reason, note (≤ 500), storage_ref, published_at, reserved_until, reserved_payment_id | Shown grade = `grade_override ?? grade` |
| `listing_shipping_options` | listing_id, shop_shipping_option_id | |
| `listing_photos` | listing_id, url, position | ≤ 6 |
| `listing_views_daily` | listing_id, day, views | Bots and owner excluded |

### Buying

| Table | Key columns | Notes |
|---|---|---|
| `carts` / `cart_items` | user_id / cart_id, listing_id, shop_shipping_option_id | Quantity always 1 |
| `payments` | buyer_id, amount_cents, method, provider_ref, status (open/paid/failed/expired), created_at, paid_at | One payment → N orders |
| `orders` | number (H-xxxxx), payment_id, buyer_id, shop_id, status, ship_to (snapshot), shipping (snapshot: method, price_cents, days), items_cents, shipping_cents, commission_bp, commission_cents, paid_at, shipped_at, carrier, tracking_code, delivered_at, delivered_by (buyer/auto), completed_at, payout_eligible_at | One per seller per checkout |
| `order_items` | order_id, listing_id, edition snapshot (title, authors, isbn), grade, ticked_keys snapshot, checklist_version_id, price_cents, storage_ref | |
| `order_events` | order_id, from, to, actor, at | Timeline on OrderDetail |
| `invoices` | order_id, number, pdf_url, issued_at | Who issues: open decision #36 |

### After-sales

| Table | Key columns | Notes |
|---|---|---|
| `message_threads` / `messages` | buyer_user_id, shop_id, edition_id (nullable), order_id (nullable) / thread_id, author_id, body, attachments, held_reason (nullable), created_at | Pre-sale or per order; admins read order threads only when a problem or report is open (read logged) |
| `disputes` | order_id, reason (grade_mismatch/damaged/wrong_book/not_received), claimed_keys, status, opened_at, seller_reply_due_at, decision (full/partial/rejected), refund_cents, decided_by, decision_reason, decided_at | One per order |
| `dispute_photos` | dispute_id, url | Required |
| `refunds` | order_id, amount_cents, provider_ref, status, created_at | |

### Money

| Table | Key columns | Notes |
|---|---|---|
| `ledger_entries` | shop_id, order_id, payout_id (nullable), type (sale/shipping/commission/refund/commission_refund/payout), amount_cents (+/−), created_at | Append-only; balance = sum |
| `payouts` | shop_id, amount_cents, status, provider_ref, created_at, paid_at | |

### Discovery and admin

| Table | Key columns | Notes |
|---|---|---|
| `curated_lists` / `curated_list_items` | key (recommended/most_sold/popular/top100/classics), source (manual/imported/automatic), switch_threshold / list_id, edition_id, position | A-03 |
| `bestseller_imports` | source, run_at, matched, unmatched | 7.11 |
| `settings` | key, value, updated_by, updated_at | commission_bp default, timers, classics cut-off year, popular weights |
| `roles` | id, scope (platform / shop), name, description, is_fixed, created_by | Platform roles for Boekkring staff; shop roles are templates sellers assign |
| `role_permissions` | role_id, area, level (none / view / edit), pending_approval_by (nullable) | Changes to sensitive areas need a second admin |
| `staff_members` | user_id, role_id, access_until (nullable), last_access_review_at | Boekkring team; 2FA required |
| `shop_members` | shop_id, user_id, role_id, invited_by, invited_at, accepted_at, invite_expires_at, removed_at | Exactly one owner per shop (`shops.owner_user_id`), not in this table |
| `user_mfa_factors` | user_id, type (totp / webauthn), created_at, last_used_at | Required for shop owners, shop members and staff |
| `declarations` | user_id, shop_id, kind (trader / terms), text_version, terms_version, ip, at | Append-only; proof for disputes and checks |
| `contact_access_log` | actor_id, subject_type (shop / user), subject_id, context (order / dispute / shop), at | Every admin view of contact details; kept with the audit log |
| `audit_log` | actor_id, action, object_type, object_id, before (json), after (json), reason, at | **Append-only**: no update/delete grants for the app user |

## Indexes and constraints to remember

- `editions.isbn13` unique where not null; trigram index on title/author for search fallback.
- `listings (edition_id, status)` for offers; `listings (shop_id, status)`; search on `storage_ref` per shop.
- `orders (shop_id, status)`, `orders (buyer_id, created_at)`, `orders (payout_eligible_at)` for the payout job.
- Check constraints: `price_cents > 0`, `commission_bp between 0 and 10000`, `kvk ~ '^\d{8}$'`, `btw_id ~ '^NL\d{9}B\d{2}$'`.
- A listing can be in at most one unpaid reservation (`reserved_until` + row lock).
