# UX / UI reference

Design canvas: https://claude.ai/artifact/MYyZtQ7AajBveigR64bfSj
Design panel (screens, flows, stories, live prototype): https://claude.ai/artifact/RTv1CecaLTAK7X5tAsJPF8

77 boards on 4 pages. Each board title starts with a number and lists the brief story IDs (or law) it covers.
Stories in `_bmad-output/planning-artifacts/epics.md` name their screen by the board's file name (e.g. `Checkout`).
Boards ending in `m` / `Mobile` are the phone designs; rules for every width are in `responsive.md`.
`[N]` and `[BRACKETED]` values are not decided yet (`docs/product/open-decisions.md`).
All UI text in the design is Dutch (nl-NL, the default locale). Prop and file names stay English.

## Buyer

| Board | Screen name in stories |
|---|---|
| 01 Home (V-01) | `Main` |
| 01m Home – mobile | `HomeMobile` |
| 10 Header menus spec · Genres, Ontdekken, Profile (V-04, S-01) | `Menus` |
| 10m Menu drawer – mobile (Genres, Discover, Profile) | `MenuMobile` |
| 02 Search & filters (V-02, V-03) | `Search` |
| 02m Search – mobile, filters as bottom sheet (V-02, V-03) | `SearchMobile` |
| 11 Genre page (V-04) | `Genre` |
| 12 Top 100 (V-01, A-03) | `ListPage` |
| 12f Nieuw binnen (V-01) | `ListNew` |
| 12e Klassiekers (V-01) | `ListClassics` |
| 12d Populaire boeken (V-01, A-03) | `ListPopular` |
| 12c Meest verkocht (V-01, A-03) | `ListBestsellers` |
| 12b Aanbevolen (V-01) | `ListRecommended` |
| 11a Genres · overview (V-04) | `Genres` |
| 12a Ontdekken · overview of lists (V-01) | `Ontdekken` |
| 13 Author / publisher list (V-06) | `Author` |
| 03 Book page – offers (V-05, B-03) | `Book` |
| 03m Book page – mobile | `BookMobile` |
| 14 Log in · sign up · verify · reset (B-01) | `Auth` |
| 15 Liked books (B-02) | `Liked` |
| 22 Profile & addresses (B-08) | `Account` |
| 22b Settings · login, notifications, language, privacy (B-08) | `AccountSettings` |
| 23 Public shop page · buyer reviews (S-05, B-09) | `ShopPublic` |
| 23b Seller information · KVK, btw, contact (DSA art. 30) | `SellerInfo` |
| 16 Cart grouped by seller (B-04) | `Cart` |
| 17 Checkout · address, shipping, iDEAL/card (B-04) | `Checkout` |
| 17m Checkout – mobile, sticky pay bar (B-04) | `CheckoutMobile` |
| 18 Order confirmation (B-04) | `OrderConfirm` |
| 19 My orders (B-05, B-08, B-09) | `Orders` |
| 20 Order detail · tracking · confirm delivery (B-05) | `OrderDetail` |
| 20b Completed order · review the seller (B-09) | `OrderReview` |
| 20c Messages · ask the seller, no phone or email shown | `BuyerMessages` |
| 21 Report a problem (B-06) | `ReportProblem` |
| 24 Empty, error, loading and login-gate states | `States` |
| 25 Transactional emails (B-05, S-06, S-16, B-06) | `Emails` |
| 26 How ranking works (Omnibus, P2B Art. 5) | `RankingInfo` |
| 27 Right of withdrawal (consumer law) | `Withdrawal` |
| 28 Report illegal content · appeal (DSA Art. 16–17, P2B) | `ReportContent` |
| 29 Legal information, contact points, statements (DSA, GPSR, EAA) | `LegalInfo` |

## Seller

| Board | Screen name in stories |
|---|---|
| 30 Onboarding 1 · Shop identity (S-01, S-05) | `OnbIdentity` |
| 31 Onboarding 2 · Business & contact details (S-02) | `Onboarding` |
| 32 Onboarding 3 · Payouts via Stripe (S-04) | `OnbPayout` |
| 33 Onboarding 4 · Review, trader declaration & submit (S-06) | `OnbReview` |
| 34 Application status: pending, more info, approved, rejected (S-06) | `OnbStatus` |
| 37 Add a copy + live grading (S-08…S-14) | `Listing` |
| 37m Add a copy – camera scan on mobile (S-08) | `ListingMobile` |
| 37m Condition checklist – mobile, grade pinned (S-11) | `ListingChecklistMobile` |
| 38 Manual book form (S-10) | `ManualBook` |
| 39 Listings: edit, pause, delete, drafts (S-14, S-15) | `Listings` |
| 46 Shop dashboard (S-20) | `Dashboard` |
| 40 Seller orders (S-16) | `SellerOrders` |
| 40m Seller orders – mobile cards (S-16, S-17) | `SellerOrdersMobile` |
| 41 Seller order detail · mark shipped (S-16, S-17) | `SellerOrderDetail` |
| 42 Packing slip PDF · A4 (S-16, S-14) | `PackingSlip` |
| 43 Messages · buyer questions and problem reports (S-18) | `Messages` |
| 44 Payouts and statement (S-19) | `Payouts` |
| 45 Shop settings · business & contact (S-05, re-review rule) | `ShopSettings` |
| 45b Shop settings · shipping & returns (S-05) | `ShopShipping` |
| 45c DAC7 details · asked at 30 sales or €2,000 a year (S-03) | `SellerDac7` |
| 45d Shop settings · team & permissions (seller sub-users) | `ShopTeam` |

## Admin

| Board | Screen name in stories |
|---|---|
| 50 Admin · shop applications (A-01) | `Admin` |
| 51 Admin · shops, suspend / reinstate (A-02) | `AdminShops` |
| 52 Admin · grade override, remove listing or book page (A-07, A-10) | `AdminListing` |
| 53 Admin · manual books queue, merge duplicates (A-05) | `AdminManualBooks` |
| 54 Admin · disputes with evidence and decision (A-09) | `AdminDisputes` |
| 60 Admin · orders and payouts (A-09, capability matrix) | `AdminOrders` |
| 55 Admin · curated home lists (A-03) | `AdminLists` |
| 56 Admin · genre tree (A-04) | `AdminGenres` |
| 57 Admin · versioned checklist rules (A-06) | `AdminChecklist` |
| 58 Admin · commission, per-shop rates, timers, shipping (A-08) | `AdminSettings` |
| 61 Admin · roles & team (custom roles, permission matrix) | `AdminRoles` |
| 59 Admin · audit log (A-12) | `AdminAudit` |

## Components & style

| Board | Screen name in stories |
|---|---|
| Component · Buyer header | `BuyerHeader` |
| Component · Seller header | `SellerHeader` |
| Component · Onboarding stepper | `OnbSteps` |
| Component · Admin navigation | `AdminNav` |
| Style guide · tokens & components | `StyleGuide` |

## Tokens

| Token | Value | Use |
|---|---|---|
| `color.ground` | `#FBF6EF` | Page background (cream) |
| `color.surface` | `#FFFFFF` | Cards, panels, dropdowns |
| `color.ink` | `#1C1B19` | Text |
| `color.muted` | `#5C574F` | Secondary text (≥ 4.5:1 on ground) |
| `color.line` | `#ECE4D8` | Card borders, dividers |
| `color.field-line` | `#CFC7BB` | Input borders |
| `color.primary` | `#4F7F66` | Primary buttons (white text, 4.6:1) |
| `color.link` | `#3E6B55` | Links, active nav underline, selected states (5.7:1) |
| `color.primary-soft` | `#E9F0EA` | Selected backgrounds, active menu item |
| `color.accent` | `#E8923A` | Logo arrow, illustration only (not for text) |
| `color.badge` | `#F2A65A` | Cart count badge |
| `grade.als-nieuw` | bg `#D3E8DA` / fg `#1D4D34` | Grade chip |
| `grade.zeer-goed` | bg `#E2EEE4` / fg `#2D5B43` | Grade chip |
| `grade.goed` | bg `#FBE1C8` / fg `#7A4519` | Grade chip |
| `grade.redelijk` | bg `#ECE6DC` / fg `#4D463D` | Grade chip |
| `font.ui` | Figtree 400–800 | All UI text and headings |
| `font.cover` | Lora 500/600 | Only on cover placeholders |
| `radius` | 999 px buttons and chips, 18 px cards, 12 px inputs | |

## UX rules

- **One header everywhere.** Every buyer and seller page uses `BuyerHeader`: logo, Home, Boeken, Genres ▾,
  Ontdekken ▾, likes, profile, cart (plus search on most pages). The main menu never hides; below 760 px it moves
  to a second row under the logo.
- **Dropdowns:** Genres, Ontdekken and the profile icon open a dropdown on hover and keyboard focus; a click or tap
  opens the overview page (`Genres`, `Ontdekken`, `Account`). On touch screens a tap goes straight to the page.
- **The heart in the header always opens Favorieten** (visitors see the login gate first).
- **Seller area** = the same site header + a strip with "Mijn account / Mijn boekwinkel", a link to the public shop
  and the shop tabs (`SellerHeader`). No separate dark header.
- **Account pages** share one menu (Mijn profiel, Favorieten, Mijn bestellingen, Mijn boekwinkel, Instellingen,
  Uitloggen): a sidebar from 900 px, a pill tab row below that.
- **Lists:** each list has its own page (`ListRecommended`, `ListBestsellers`, `ListPopular`, `ListPage` = Top 100,
  `ListClassics`, `ListNew`) with tabs between them; the home strip and "Bekijk meer" link to the right one.
- **Seller legal details** (legal name, address, KVK, btw id, contact) live on `SellerInfo`, linked from the shop page
  and the selected copy; not in the shop header.
- **Shop registration has 4 steps** (Winkelprofiel, Bedrijf en contact, Uitbetalingen, Controleren). The contact
  person, email and phone are stored for Boekkring (admin). DAC7 is asked only at 30 sales or €2,000 a year
  (`SellerDac7`); shipping and returns are set in Winkelinstellingen (`ShopShipping`) after approval.
- **Offers on the book page** can be sorted (Beste conditie, Laagste prijs, Laagste totaalprijs) and filtered by
  condition and maximum price. "Wat de verkoper heeft aangevinkt" shows only the items the seller ticked for that copy,
  followed by the seller's own description of the copy.
- **Reviews:** only a buyer with a completed order can review the seller (`OrderReview`); reviews show on
  `ShopPublic` with "Geverifieerde aankoop" and an explanation of how they are checked.
- **No seller email or phone is ever shown to buyers.** Buyers contact sellers through Boekkring messages
  (`BuyerMessages`, "Bericht sturen" / "Vraag stellen" on Book, ShopPublic and SellerInfo).
- **Trader declaration:** two unticked checkboxes on `OnbReview`; submit stays blocked until both are ticked.
- **Payouts via Stripe:** `OnbPayout` embeds Stripe's onboarding; Boekkring has no IBAN or ID form of its own.
- **Roles:** sellers invite team members on `ShopTeam`; admins edit Boekkring staff roles and seller role
  templates on `AdminRoles` (permission matrix: none / view / edit).
- Grade is always shown as a chip **and** in words; never colour alone.
- Book cards show the grade of the cheapest copy, "vanaf" price and the number of offers (marketplace, not one shop).
- Prices: show item price and shipping separately; sort by total.
- Mobile book page order: cover and facts → offers → selected copy → details → related.
