# Responsive rules

Most visitors use phones. Every buyer and seller screen must work from **360 px** wide
(small Android) to **1440 px+** (desktop). Admin screens are desktop-only (≥ 1024 px).

## Device matrix (used in tests and design checks)

Test in **Chromium and WebKit** (Safari engine: every browser on iPhone and iPad uses it). Admin screens only from 1024 px.

| Device | Width × height | | Device | Width × height |
|---|---|---|---|---|
| Galaxy Fold (closed) | 344 × 882 | | iPad mini | 744 × 1133 |
| Galaxy S23 | 360 × 780 | | iPad Air | 820 × 1180 |
| iPhone SE | 375 × 667 | | iPad Pro 12.9 | 1024 × 1366 |
| iPhone 15 | 393 × 852 | | iPad Air landscape | 1180 × 820 |
| Pixel 8 | 412 × 915 | | iPad Pro landscape | 1366 × 1024 |
| iPhone 15 Pro Max | 430 × 932 | | Laptop | 1280 × 720 |
| iPhone SE landscape | 667 × 375 | | Laptop | 1366 × 768 |
| iPhone 15 landscape | 852 × 393 | | MacBook Air | 1440 × 900 |
| Pixel 8 landscape | 915 × 412 | | Laptop | 1536 × 864 |
| | | | Full HD / QHD | 1920 × 1080, 2560 × 1440 |

A test fails on: page wider than the viewport; clipped, cut-off or overlapping text; touch targets that break
WCAG 2.5.8 (smaller than 24 × 24 px without enough spacing); inputs under 16 px at ≤ 1024 px (iOS zooms in);
sticky bars covering more than 40% of a landscape phone. Also test at 200% browser zoom at 1280 px.

## Breakpoints follow the page, not the window

Responsive rules are **container queries** on the page wrapper (`container-type: inline-size`), not media queries on
the window. The page then behaves the same in a full browser, a split screen, an embedded preview or a design tool.
Only height rules (landscape phones) and `hover`/`pointer` rules stay media queries.

| Page width | Header | Account menu | Search filters |
|---|---|---|---|
| ≥ 1100 px | One row: logo · menu · icons | Sidebar | Left column |
| 760–1100 px | One row, compact (smaller logo and gaps) | Sidebar from 900 px, tab row below | "Filters (n actief)" button below 1024 px |
| < 760 px | Logo + icons; menu in a second row | Pill tab row (scrolls sideways) | Button; bottom sheet on phones |

## Layout rules

1. **Mobile first.** Build the 360 px layout first, then add space. No fixed widths on
   containers; use `max-width` and fluid units.
2. **Nothing scrolls sideways** except an explicit horizontal list (book rows, tabs),
   which must show that it scrolls (cut-off item at the edge).
3. **Grids collapse, never squeeze.** Use `repeat(auto-fit, minmax(min(100%, Npx), 1fr))`.
   A column narrower than ~100 px with text in it is a bug.
4. **Rows wrap.** Any row with an image, text and actions uses `flex-wrap: wrap`; the
   text part has `flex: 1 1 150px; min-width: 0`; actions go to `margin-left: auto`.
5. **Tables become cards below 768 px** (seller listings, orders, statement). See
   `SellerOrdersMobile`.
6. **Filters collapse into a "Filters (n actief)" button below 1024 px** and open as a bottom sheet on phones
   (`SearchMobile`). The header search stays visible.
7. **Primary action is reachable with one thumb.** On phones, checkout and the
   listing checklist pin the total/grade and the main button to the bottom
   (`CheckoutMobile`, `ListingChecklistMobile`).
8. **Touch targets ≥ 44 × 44 px** for main actions; never below WCAG 2.5.8 (24 × 24 px or 24 px spacing).
9. **Text never below 13 px**; body 15–16 px; inputs 16 px on phones (prevents iOS zoom).
10. **Long words and numbers wrap** (`overflow-wrap: anywhere` on values like IBANs,
    long Dutch compound words, ISBNs).
11. **Images** have fixed aspect ratios (covers 2:3) so the layout doesn't jump while
    loading.
12. **Safe areas:** sticky bottom bars use `padding-bottom: env(safe-area-inset-bottom)`.
13. **Dark mode and reduced motion:** respect `prefers-reduced-motion`; dark mode is
    out of scope for the MVP.

## Which board to follow

| Screen | Phone design | Otherwise |
|---|---|---|
| Home | `HomeMobile` | `Main` |
| Header and menus | `HomeMobile` (menu as second row) | `BuyerHeader` (dropdowns); `Menus` is a reference sheet |
| Search | `SearchMobile` | `Search` |
| Book page | `BookMobile` | `Book` |
| Checkout | `CheckoutMobile` | `Checkout` |
| Add a copy | `ListingMobile`, `ListingChecklistMobile` | `Listing` |
| Seller tables | `SellerOrdersMobile` pattern | `SellerOrders`, `Listings`, `Payouts` |
| All other screens | The desktop board, which is fluid and already stacks correctly | — |

All boards were rendered on the 20 devices above in Chromium (0 issues) and the 25 main screens on 14 devices in
Safari 27 (WebKit, 0 issues). The same checks run on the real app in CI (story 1.16).
