# Boekkring — user stories from the MVP brief

Priority: **M** = MVP, **S** = should have (phase 2), **C** = could have later.
Acceptance criteria are summarised from the brief; BMAD story files expand them.

## Visitors and buyers

| ID | As a… I want to… | So that… | Acceptance criteria | Pri |
|---|---|---|---|---|
| V-01 | Visitor: see a clean home page with rows such as Recommended, Most sold, Popular, Top 100 and Classics | I discover books without searching | Each row shows cover, title, author and best price; each row has a See all link; no login needed | M |
| V-02 | Visitor: search by title, author, publisher or ISBN | I find a specific book fast | Search bar with field selector; typo-tolerant; results show cover, best price and number of offers | M |
| V-03 | Visitor: refine results by genre, language, format, condition grade and price | I narrow a long list | Filters combine; result count updates; sort by price or grade | M |
| V-04 | Visitor: browse through the Genres menu | I explore a subject | Genre tree from admin settings; each genre page uses the same list layout as search | M |
| V-05 | Visitor: open a book page and see all offers | I compare copies | Offers beside the book details, ordered best grade first then lowest total price, with grade, price, shipping and shop name | M |
| V-06 | Visitor: click the author, publisher or genre on a book page | I find related books | Each opens a list page of matching books | M |
| B-01 | Buyer: create one account and log in | I can like, buy and, if I want, sell with the same login | Email and password with verification; password reset; profile menu after login | M |
| B-02 | Buyer: like a book and see my liked books in my profile | I can save books for later | Heart on cards and book page; Liked books page; tap again to remove | M |
| B-03 | Buyer: select an offer and see that copy's grade, ticked defects and the seller's photos below | I know exactly what I am buying | Section updates on selection; defects in plain words; seller photos separate from the book's own photos | M |
| B-04 | Buyer: put copies from several sellers in one cart and pay with iDEAL or card | I check out once | Cart grouped by seller; shipping per seller; payment through the payment provider | M |
| B-05 | Buyer: track my orders and confirm delivery | I know when it arrives | Statuses Paid, Shipped (tracking link), Delivered; email on each change; auto-complete after a set number of days | M |
| B-06 | Buyer: report that a copy does not match its grade, with photos | I get a fair solution | Report within the 30-day dispute window; admin decides refund, partial refund or rejection | M |
| B-07 | Buyer: see a Recommended row based on my likes | I find books I will enjoy | Uses genres and authors of liked books; falls back to admin picks | S |
| B-08 | Buyer: manage addresses, orders and my data | I stay in control of my account | Address book; order history with invoices; data export and deletion request | M |
| B-09 | Buyer: rate a seller after delivery | Others can trust good shops | One review per completed order; admins can remove abusive reviews | S |

## Sellers — bookshop registration

| ID | As a seller I want to… | So that… | Acceptance criteria | Pri |
|---|---|---|---|---|
| S-01 | Open My bookshop from my profile menu with my existing login | I do not need a second account | Reads Start selling before registration and My bookshop after; opens registration or dashboard | M |
| S-02 | Enter my KVK number and BTW id | Boekkring knows I am a business | KVK 8 digits; BTW id in Dutch format; clear error messages | M |
| S-03 | Fill in my DAC7 information in the same flow | I meet the reporting rules once | Fields depend on seller type; cannot submit with missing fields; stored securely | M |
| S-04 | Add my payout account | I get paid | IBAN verified through the payment provider; payouts on hold until verified | M |
| S-05 | Set up shop name, logo, description, shipping options and return policy | Buyers trust my shop | Shop page with its own link; shipping options and handling time required | M |
| S-06 | See my application status | I know what happens next | Draft, Pending, Approved, Needs more information, Rejected; email on every change | M |
| S-07 | Switch between shopping and my shop in one click | I can buy and sell with the same login | Switch link in the shop header; no re-login | M |

## Sellers — listings

| ID | As a seller I want to… | So that… | Acceptance criteria | Pri |
|---|---|---|---|---|
| S-08 | Scan, type an ISBN, or type a title in one input box | Starting a listing takes seconds | Camera scan on mobile; ISBN-10 and ISBN-13; title search shows matching editions with covers | M |
| S-09 | Have the book details filled in from Boekkring's database or an external source | I only add what is specific to my copy | Order: own DB → ISBNdb → Google Books / Open Library; result saved; seller confirms the edition | M |
| S-10 | Switch to a manual form when the book is not found | Vintage books can be listed too | Title and author required; flagged for admin check; cannot duplicate an existing ISBN | M |
| S-11 | Fill in the condition checklist and see the resulting grade | The grade is fair and consistent | Checklist as specified; grade live and not editable; dust jacket only for hardcovers; footer line about missing pages, unreadable text and mold | M |
| S-12 | Set a price and shipping options | I control my offer | Net earnings after commission shown before publishing; shipping from shop settings | M |
| S-13 | Add optional photos of my actual copy | Buyers see my exact copy | Up to 6 photos; shown in a separate section when this offer is selected; recommended for Acceptable | M |
| S-14 | Add an internal storage reference to each copy | I can find the book when it sells | Free text; visible and searchable only to me; printed on the packing slip | M |
| S-15 | Edit, pause, delete or draft a listing | My stock stays accurate | Changing the checklist recalculates the grade; paused listings hidden; open orders unaffected | M |

## Sellers — orders and money

| ID | As a seller I want to… | So that… | Acceptance criteria | Pri |
|---|---|---|---|---|
| S-16 | Get notified of a new order and see what to pack | I ship on time | Email and dashboard notice; packing slip PDF with buyer address and storage references | M |
| S-17 | Mark an order shipped with a tracking code | The buyer can follow it and I get paid | Order → Shipped; buyer emailed; payout timer starts | M |
| S-18 | Reply to a buyer's problem report | Issues are solved in the platform | Messages linked to the order; admin can read them | M |
| S-19 | See my balance, payouts and the commission per order | I understand what I earn | Statement shows price, shipping, commission, net amount and payout date; CSV download | M |
| S-20 | See a dashboard with sales, active listings and recent orders | I run my shop from one place | Totals per week and month; listings with no views in 90 days | S |
| S-21 | Upload many listings at once | I can move a large stock quickly | Out of MVP scope; phase 2 | C |

## Admins

| ID | As an admin I want to… | So that… | Acceptance criteria | Pri |
|---|---|---|---|---|
| A-01 | Review shop applications | Only real vendors sell | Queue shows KVK, BTW id, DAC7 completeness and payout status; approve, reject with reason, or ask for more info; applicant emailed | M |
| A-02 | Suspend or reinstate a shop | Problem sellers are stopped quickly | Hides listings and blocks new orders; open orders stay visible; reason logged | M |
| A-03 | Curate Recommended, Classics, Most sold, Popular and Top 100 | The home page looks alive before real sales data exists | Manual picks per list; automatic data takes over once enough sales exist | M |
| A-04 | Edit the genre tree | Browsing stays logical | Add, rename, reorder genres; assign books to genres | M |
| A-05 | Review books added manually by sellers | The catalog has no duplicates | Queue with merge, edit and approve; seller offers move to the merged page | M |
| A-06 | Edit checklist items and the grade each one gives | Grading can improve without a developer | Changes versioned; each listing keeps the rule version it was graded with | M |
| A-07 | Override a listing's grade with a reason | Wrong grades get fixed | Original grade, new grade, reason and admin logged | M |
| A-08 | Set commission and shipping options | The business model can be tuned | Default commission + optional per-shop rate; rate stored on each order | M |
| A-09 | See all orders and decide disputes with the evidence | Outcomes are fair | Dispute page shows ticked items, both sides' photos and messages; full refund, partial refund or rejected | M |
| A-10 | Remove a listing or a book page | Prohibited or fake content does not stay up | Reason required; seller notified | M |
| A-11 | Export seller DAC7 data per year | Boekkring can meet its reporting duty | Yearly export per seller; format to confirm with an accountant | S |
| A-12 | Read an audit log of admin actions and rule changes | Decisions can be explained later | Who, what, when, before and after; cannot be edited | M |
| A-13 | See a dashboard of shops, listings, orders, sales and disputes | I can steer the business | Daily, weekly, monthly totals; dispute rate; share of manual books | S |
