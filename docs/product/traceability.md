# Traceability: PO brief → stories

Every requirement in *Boekkring – Roles & MVP v2* (`docs/product/source/`) and its answered questions, mapped to the stories that deliver it
(`_bmad-output/planning-artifacts/epics.md`). Generated and checked by a script: every story number below exists.

| Section | Requirement | Stories |
|---|---|---|
| Summary | One login for everyone; any user can browse, like and buy | 3.1, 3.2, 3.5, 3.14 |
| Summary | Seller opens My bookshop from the profile menu and registers (KVK, BTW id, DAC7) | 5.2, 5.6, 5.8 |
| Principle 1 | Simple pages; menus: recommended, most sold, popular, top 100, classics, genres; search by title, author or ISBN | 7.1–7.16, 8.2, 2.6 |
| Principle 2 | Hybrid listing: one input → own DB → external source → manual form | 6.3, 4.8, 6.5, 6.6 |
| Principle 3 | Condition computed, never chosen; seller ticks a checklist | 6.2, 6.7 |
| Principle 4 | One book page, many offers: details left, ranked offers beside, chosen copy's photos below | 9.1–9.4 |
| Changes | Condition labels Like New, Very Good, Good, Acceptable (no New) | 6.2 |
| Changes | Checklist of 12 items in 3 groups + No visible flaws, fixed grade per item | 6.1, 6.7 |
| Changes | Bulk upload moved to phase 2 | 17.1 |
| Changes | Clickable author and publisher, likes on book page | 9.1, 9.9, 7.15, 7.16 |
| Roles | Visitor: browse, search, judge a book; cannot buy, like or sell | 3.14, 3.8 |
| Roles | Buyer sees the system-assigned grade only | 9.4, 6.2 |
| Roles | Seller cannot choose the grade; only fills the checklist | 6.7 |
| Roles | Admin: every admin action is logged | 14.2, 14.3 |
| Roles | Profile menu: Start selling vs My bookshop; Switch to shopping without second login | 3.7, 5.2, 2.8 |
| Roles | Shop dashboard: listings, orders, payouts, settings | 13.8, 6.16, 11.3, 13.5, 5.16 |
| Capability matrix | Like books / see liked books (buyer, seller, admin) | 9.8–9.10 |
| Capability matrix | Buy and track orders: seller yes (not own copies), admin no | 3.14, 10.1 |
| Capability matrix | Admin approves or rejects bookshops | 14.4, 14.5 |
| Capability matrix | Admin edits or removes any listing | 14.21, 14.10, 14.26 |
| Capability matrix | Admin overrides grade with reason | 14.9 |
| Capability matrix | Admin edits any price, shipping, storage reference | 14.21 |
| Capability matrix | Admin manages all orders, payouts, shop settings | 14.22, 14.23, 14.24 |
| Capability matrix | Admin edits genres, checklist rules, curated lists | 14.14, 14.15, 14.13 |
| Capability matrix | Admin suspends users, shops or listings | 14.25, 14.7, 14.26 |
| Navigation | Same header everywhere: logo, search with field selector, Genres, Discover, likes, cart, profile | 2.6, 2.11, 2.13 |
| Navigation | Rows: Recommended (admin picks + liked authors/genres), Most sold (30 days), Popular, Top 100, Classics, New arrivals | 7.4–7.9, 7.17 |
| Navigation | Genres: admin-editable tree with starter set | 4.3, 14.14, 7.12, 7.14 |
| Navigation | Search: title, author, publisher or ISBN; typo-tolerant; filters genre, language, format, grade, price | 8.1–8.11 |
| Navigation | Profile menu items | 3.7 |
| Navigation | Cold start: admins curate; automatic switch once enough sales | 7.3, 14.13 |
| Onboarding | Six steps; shop live only after admin approval; drafting meanwhile | 5.3–5.13, 5.19 |
| Onboarding | Shop identity incl. link boekkring.nl/shop/name | 5.4 |
| Onboarding | KVK 8 digits, BTW id NL+9+B+2 | 5.5, 5.6 |
| Onboarding | DAC7 fields (business); stored securely | 5.8, 5.7 |
| Onboarding | IBAN verified through payment provider | 5.9, 5.10 |
| Onboarding | Shipping and returns | 5.11, 5.12 |
| Onboarding | Status flow Draft, Pending, Approved, Needs more info, Rejected, Suspended | 5.1, 5.14 |
| Onboarding | KVK, BTW id or IBAN change → review, payouts paused | 5.17 |
| Onboarding | Later: automatic register checks | 17.8, 16.12 |
| Onboarding | Private sellers not allowed (answer 1) | 5.8 |
| Listing | One input: scan, ISBN, title | 6.3, 6.4, 4.9 |
| Listing | Own DB first, external second (saved), manual last (flagged, admin duplicate check) | 4.8, 4.11, 6.6, 14.11, 14.12 |
| Listing | Condition note never changes grade | 6.14 |
| Listing | Price with net earnings after commission | 6.10 |
| Listing | Shipping options from shop settings | 6.11 |
| Listing | Photos of the copy, separate section, recommended for Acceptable | 6.12, 9.4 |
| Listing | Internal storage reference: seller only, searchable, on packing slip | 6.13, 6.16, 11.5 |
| Listing | One page per ISBN; existing ISBN joins; drafts | 4.1, 6.5, 6.15 |
| Listing | Footer: missing pages, unreadable text, mold cannot be listed | 6.9 |
| Grading | Grade table, worst item decides, No visible flaws exclusive | 6.2 |
| Grading | Outer-edge marks Very Good; any 3 items drop one level (answer 2) | 6.2 |
| Grading | Buyers see grade and ticked items in plain words | 9.4 |
| Grading | Admin override with reason, logged | 14.9 |
| Book page | Summary, offers list, selected copy, details, related | 9.1–9.6 |
| Book page | Order: best grade then price (answer 5); toggle | 9.3 |
| Book page | Clickable author, publisher, genre, language with same list layout | 7.14–7.16 |
| Book page | Likes; visitor asked to log in and returns | 9.9, 3.8 |
| Book page | Mobile stacking order | 9.7 |
| Stories | V-01 … V-06 | 7.1–7.10, 8.2–8.11, 9.1–9.6 |
| Stories | B-01 … B-09 | 3.x, 9.8–9.10, 9.4, 10.x, 11.9–11.12, 12.6, 7.17, 3.9–3.13, 9.13 |
| Stories | S-01 … S-20 | 5.x, 6.x, 11.x, 12.3, 13.5–13.10 |
| Stories | S-21 bulk upload (C) | 17.1 |
| Stories | A-01 … A-13 | 14.x, 7.3, 14.19, 14.20 |
| Scope | MVP: Netherlands only; iDEAL and card; seller-arranged shipping with tracking | 10.9, 10.10, 11.7, 16.20 |
| Scope | Phase 2: S stories, bulk upload, Belgium, bol sync, carrier labels | 7.17, 9.13, 13.9, 13.10, 14.20, 17.1–17.4 |
| Scope | Phase 3: seller API, promoted listings, mobile app | 17.5–17.7 |
| Answers | 3: ISBNdb first, then Google Books / Open Library | 4.5–4.8 |
| Answers | 4: 10% commission, adjustable | 13.2, 14.16 |
| Answers | 6: Popular / Top 100 from online sources initially | 7.11 |
| Answers | 7: 30-day dispute window and payout hold | 12.7, 13.3 |
| Answers | 8: photos recommended for Acceptable | 6.12 |
| Settle early | Payment provider with seller payouts | 1.1, 5.9 |
| Settle early | DAC7 field list and reporting format with an accountant | 5.8, 14.19, 16.1 |
| Settle early | Consumer rights | 16.3, 16.5, 15.1 |
| Settle early | Plan to fill the catalog | 15.10 |

Requirements that come from **law** rather than the brief are traced in `docs/legal/compliance.md` (epic 16).
