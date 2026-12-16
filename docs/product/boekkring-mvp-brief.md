# Boekkring — MVP brief (input for BMAD)

Source: *Hoek – Roles & MVP v2 (Second-hand Book Vendors)* (`source/Hoek-Roles-MVP-v2.pdf`;
"Hoek" was the PO's working name, the product is now **Boekkring**, boekkring.nl; brand approval is open
decision #42), with the answers to its open questions applied. Feed this file to the BMAD PM agent when creating the PRD.
Where this file and the PRD disagree, the PRD wins once it is approved.

## Summary

Boekkring is a marketplace where second-hand book vendors sell to readers in the
Netherlands (Belgium in phase 2). Everyone has one login. Any user can browse, like
books and buy. A user who wants to sell opens **My bookshop** from the profile menu and
completes a short registration (KVK number, BTW id, DAC7 details).

Design principles:

1. Simple, elegant pages with rich discovery: Recommended, Most sold, Popular, Top 100,
   Classics, New arrivals, Genres, and search by title, author, publisher or ISBN.
2. Hybrid listing: one input box (scan, ISBN or title) → Boekkring database → external
   source → manual form.
3. Condition is computed, never chosen.
4. One book page, many offers.

## Decisions (answers to the open questions)

| # | Question | Decision |
|---|---|---|
| 1 | Private sellers without KVK? | **No.** Only registered businesses (KVK + BTW id). |
| 2 | Outer-edge marks and the "3 minor flaws" rule | Outer-edge marks = **Very Good**. **Any 3 ticked items drop the grade one level.** |
| 3 | External book source | **All three: ISBNdb first, then Google Books / Open Library.** |
| 4 | Commission | **10% per book at launch**, configurable (default + optional per-shop rate; rate stored on each order). Fixed fee: none for now. |
| 5 | Default offer order | **Best grade first, then lowest total price.** |
| 6 | Popular / Top 100 definition | **Seeded from online sources initially** (plus admin curation), switching to Boekkring data once there are enough sales. |
| 7 | Dispute window and payout hold | **30 days.** |
| 8 | Photos for Acceptable copies | **Recommended**, not required. |

Still to settle early: payment provider with seller payouts (e.g. Mollie or Stripe
Connect), the exact DAC7 field list and report format (with an accountant), consumer
rights for business sellers, and a plan to fill the catalog with the first sellers' books.

## Roles

| Role | Who | Hard rule |
|---|---|---|
| Visitor | Not logged in | Cannot buy, like or sell |
| Buyer | Any registered user | Sees the system-assigned grade only |
| Seller | A buyer account with an approved bookshop | Cannot choose the grade; only fills the checklist |
| Admin | Boekkring staff | Every admin action is logged |

The profile menu shows **Start selling** (no shop) or **My bookshop** (shop owner). The
shop has a **Switch to shopping** link; no second login.

## Navigation

Header on every page: logo, search with field selector (all, title, author, ISBN),
Genres menu, Discover menu, likes, cart, profile menu.
Profile menu: My profile, Liked books, My orders, My bookshop / Start selling, Settings, Log out.

| Row | Filled by |
|---|---|
| Recommended | Admin picks + authors/genres the user liked |
| Most sold | Completed orders, last 30 days |
| Popular | Likes and page views, weighted (initially from online sources) |
| Top 100 | Completed orders, all time (initially from online sources) |
| Classics | Admin-tagged or published before a cut-off year |
| New arrivals | Listing date |
| Genres | Admin-editable tree. Starter set: Fiction, Thrillers and crime, Fantasy and sci-fi, Romance, Non-fiction, Biography, History, Cooking, Children's, Young adult, Comics, Study books, Travel, Poetry |

Search: title, author, publisher or ISBN; typo-tolerant; filters for genre, language,
format, condition grade, price. Cold start: admins curate sales-based lists by hand.

## Seller onboarding (6 steps)

1. Shop identity: name, logo, description, link (`boekkring.nl/shop/<name>`).
2. Business details: legal name, address, KVK (8 digits), BTW id (`NL` + 9 digits + `B` + 2 digits).
3. DAC7 information (business: legal name, primary address, TIN and country, VAT id, KVK, IBAN).
4. Payout account: IBAN + holder, verified via the payment provider.
5. Shipping and returns: handling time, options and prices, return policy.
6. Review and submit → status Pending.

Status flow: Draft, Pending, Approved, Needs more information, Rejected, Suspended.
Changing KVK, BTW id or IBAN after approval → back to review, payouts paused.
Sellers can draft listings while pending.

## Listing flow

One input box (barcode scan, ISBN-10/13, or title):

1. Boekkring database → "Is this your book?" (choose edition if several).
2. External source (ISBNdb, then Google Books / Open Library) → saved to Boekkring's database.
3. Manual form ("Can't find your book? Enter it yourself"): title and author required;
   flagged "added by seller" for admin duplicate review.

Copy-specific fields: condition checklist (required), condition note (optional, never
changes the grade), price (required; net after commission shown before publishing),
shipping options (from shop settings), up to 6 photos of the copy (optional), internal
storage reference (seller-only, on the packing slip). One book page per edition; an
existing ISBN always joins it. Drafts allowed.

## Condition checklist and grading

| Group | Item | Grade |
|---|---|---|
| Cover and spine | Light shelf wear | Very Good |
| Cover and spine | Creases on the spine | Good |
| Cover and spine | Tears, heavy bends, sticker residue | Good |
| Cover and spine | Missing dust jacket (hardcover only) | Good |
| Pages and markings | Yellowed or tanned pages | Good |
| Pages and markings | Name, stamp, or gift note | Very Good |
| Pages and markings | Underlining, highlighting, notes in the text | Acceptable |
| Pages and markings | Folded corners or small page tears | Good |
| Pages and markings | Marks on the outer page edges only | Very Good |
| Heavy wear and odor | Water damage, wavy pages, inside stains | Acceptable |
| Heavy wear and odor | Loose binding or cracked spine | Acceptable |
| Heavy wear and odor | Smoke, musty or other odor | Acceptable |

Rules: "No visible flaws" is exclusive → Like New. Otherwise the worst ticked item
decides; any 3+ ticked items drop one level (floor: Acceptable). Buyers see the grade
and ticked items in plain words. Admins can override with a reason (logged). Checklist
rules are versioned. Books with missing pages, unreadable text or active mold cannot be listed.

## Book page

Book summary (left) · offers list (right: shop, grade, price, shipping, delivery time,
Add to cart; default order best grade then lowest total, toggle to lowest total first) ·
selected copy (below: grade, ticked items, note, seller photos, shop link) · details
(description, binding, language, author, year, publisher, pages, ISBN) · related.
Author, publisher, genre and language are clickable filtered lists. Mobile stacks in
that order.

## Scope by phase

| Phase | Scope |
|---|---|
| MVP | All **M** stories; Netherlands; iDEAL and card; seller-arranged shipping with tracking; hybrid listing; checklist grading; book page with offers; likes; curated home lists |
| Phase 2 | **S** stories; bulk upload (one-time condition exemption for first import); Belgium (Bancontact, shipping, VAT); stock sync with bol; carrier labels |
| Phase 3 | **C** stories; seller API; promoted listings; mobile app |

User stories V-01…V-06, B-01…B-09, S-01…S-21 and A-01…A-13 are in
`user-stories.md`; `epic-map.md` groups them into proposed epics. The original PDF is
in `source/`.
