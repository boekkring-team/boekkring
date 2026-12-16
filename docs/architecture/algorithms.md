# Algorithms (draft for the BMAD Architect)

Exact behaviour that tests must encode. Pseudo-code is language-neutral. `[N]` = still to
decide (`docs/product/open-decisions.md`).

## 1. Condition grading (6.2)

Grades as numbers: `0 Like New < 1 Very Good < 2 Good < 3 Acceptable` (higher = worse).

```
function grade(no_visible_flaws, ticked_keys, format, rules):
    if no_visible_flaws:
        return 0                                   # exclusive: UI clears other ticks
    items = [rules.item(k) for k in ticked_keys]
    items = [i for i in items if not (i.hardcover_only and format != HARDCOVER)]
    if items is empty:
        return INCOMPLETE                          # cannot publish
    g = max(i.grade for i in items)                # worst item decides
    if count(items) >= 3:
        g = min(g + 1, 3)                          # any 3+ ticked items drop one level
    return g
```

Test table (must all pass):

| Ticked | Format | Grade |
|---|---|---|
| no visible flaws | any | Like New |
| shelf wear | paperback | Very Good |
| shelf wear, name note | paperback | Very Good |
| shelf wear, name note, edge marks | paperback | Good (3 items) |
| spine creases | paperback | Good |
| spine creases, yellowed, dog-ears | paperback | Acceptable (3 items) |
| underlining | paperback | Acceptable |
| underlining, odor, water damage | paperback | Acceptable (floor) |
| missing dust jacket | paperback | INCOMPLETE (item ignored) |
| missing dust jacket | hardcover | Good |

Rules come from the listing's `checklist_version`; publishing a new version never
regrades old listings. Editing a listing's checklist regrades it with the **active** version.

## 2. Offer ordering on the book page (9.3)

```
total(o) = o.price_cents + o.cheapest_shipping_cents
default:  sort by (grade ASC, total ASC, published_at ASC)     # best condition first
toggle:   sort by (total ASC, grade ASC, published_at ASC)     # lowest total first
```
Only `active` listings of shops with status `approved`; buyer's own shop excluded.

## 3. Book lookup chain (4.8)

```
function lookup(input):
    if is_isbn(input):
        isbn = to_isbn13(normalize(input))          # strip spaces/hyphens, check digit
        if e = db.edition(isbn): return (e, "boekkring")
        for source in [isbndb, google_books, open_library]:
            r = cached_or_fetch(source, isbn, timeout=3s)   # lookup_cache, 30 days
            if r.found: return (db.save_edition(r, source), source)
        return (none, "manual")
    else:
        return title_search(input, limit=10)        # Boekkring DB first, then sources
```
External errors and timeouts fall through to the next source; never block the seller.

## 4. Best price and offer count per edition (4.13)

On every listing event (publish, edit price, pause, resume, sell, remove, shop suspended):
```
offers = active listings of approved shops for edition
edition.offer_count     = count(offers)
edition.best_total_cents = min(total(o) for o in offers) or null
edition.best_grade       = min(o.grade for o in offers) or null
```
Recompute in the same transaction as the event; reindex search within 1 minute.

## 5. Money: commission, net, refunds (13.1, 13.2, 12.12)

```
rate_bp = shop.commission_bp ?? settings.default_commission_bp     # 1000 = 10%
at order creation:
    order.commission_bp    = rate_bp                               # frozen
    order.commission_cents = round_half_up(order.items_cents * rate_bp / 10000)
    # base = book prices only (open decision #2), shipping excluded
ledger on paid:  +items_cents (sale), +shipping_cents (shipping), −commission_cents (commission)
refund of R cents of items:
    commission_back = round_half_up(R * order.commission_bp / 10000)  # open decision #6
    ledger: −R (refund), +commission_back (commission_refund)
```
Rounding once per order, not per item. All sums in integer cents.

## 6. Order timers (11.11, 11.12, 12.7, 13.3)

```
delivered_at       = buyer confirmation  OR  shipped_at + [N] days (auto job)
dispute_window_end = delivered_at + 30 days
payout_eligible_at = delivered_at + 30 days
eligible for payout if status in (Delivered, Completed) and now >= payout_eligible_at
                   and no open dispute and shop not suspended/in review and Stripe payouts enabled
```
Jobs run hourly, are idempotent, and log each transition in `order_events`.

## 7. Reservation during checkout (10.8)

```
in one DB transaction:
    lock listings FOR UPDATE
    if any listing.status != active or reserved_until > now: fail "just sold"
    set status = reserved, reserved_until = now + 15 min, reserved_payment_id = p
webhook paid   -> listings sold, orders paid
webhook failed / expiry job -> listings back to active
```
Concurrency test: two buyers, same listing, only one payment succeeds.

## 8. Home lists (7.3–7.9)

```
most_sold   = editions by count(order_items where order.paid_at > now − 30 days) DESC
top100      = editions by count(order_items) all time DESC, limit 100
popular     = editions by (w_likes × likes_7d + w_views × views_7d) DESC   # weights: setting
classics    = classic_tag OR year < settings.classics_cutoff_year
new_arrivals= editions by min(listing.published_at) DESC
source switch: list uses automatic data when completed_orders_total >= list.switch_threshold,
               otherwise curated/imported items; only editions with offer_count > 0 are shown
```

## 9. Search (8.1–8.8)

- Index fields: title (boost 3), authors (boost 2), publisher, isbn13/isbn10 (exact), series.
- Typo tolerance: 1 edit for words of 4–7 letters, 2 edits for 8+; never on ISBNs.
- If the query looks like an ISBN and matches one edition → redirect to the book page.
- When results came only from a corrected spelling, show "Showing results for X · search for Y instead".
- Default: only editions with `offer_count > 0` (open decision #30).
- Sort: relevance (text score, then offer_count), lowest total price, best grade, most sold (30 d), newest listing.

## 10. Validation rules

| Field | Rule |
|---|---|
| KVK | `^\d{8}$` |
| BTW id (NL) | `^NL\d{9}B\d{2}$` (spaces removed, uppercase) |
| ISBN-10 | 9 digits + check (0–9 or X), mod 11 |
| ISBN-13 | 13 digits, mod 10 with weights 1/3, prefix 978/979 |
| IBAN | ISO 13616 mod 97; NL format `NL\d{2}[A-Z]{4}\d{10}` |
| Postcode (NL) | `^\d{4}\s?[A-Z]{2}$` |
| Password | ≥ 10 characters; checked against a breached-password list |

## 11. Listing views (6.19)

Count at most one view per listing per visitor per day (hashed, salted daily id; no
personal data stored); exclude the shop owner and known bots.
