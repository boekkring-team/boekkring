# Sprint plan (proposal)

Assumptions: 5 developers, 2-week sprints, about 7 small stories per developer per sprint (~35 per sprint;
sprint 0 is 20). A story's dependencies are always in an earlier sprint or in the same sprint. Inside a sprint the
tables are grouped by epic: follow the "Depends on" column, not the row order.

Chains inside one sprint are at most 3 stories long, except in sprint 7 (4) and sprint 0 (5:
1.1 → 1.2 → 1.3/1.4/1.5 → 1.15 → 2.1/4.4/5.5). No code story outside epic 1 can be committed before 1.15 fills
`scripts/checks.env`, so 1.15 is in sprint 0.

This is a starting order, not a promise. The team re-plans at every sprint planning by editing `backlog.csv`,
`epics.md` and this file together in one `chore/` PR; `tests/process/test_sprint_plan.py` checks that they agree. BMAD
`bmad-sprint-planning` only checks readiness and status; do not let it generate a plan (`docs/team/bmad-rehberi.md`).

**MVP: 261 stories in 8 sprints ≈ 16 weeks.** After the MVP: 13 stories.

| Sprint | Stories | Main themes |
|---|---|---|
| 0 | 20 | Foundation and developer setup (15); Legal and regulatory compliance (NL/EU) (2); Design system and app shell (1) |
| 1 | 34 | Design system and app shell (12); Accounts and authentication (12); Catalog data and book lookup (7) |
| 2 | 35 | Seller onboarding (12); Listing and condition grading (8); Catalog data and book lookup (6) |
| 3 | 35 | Discovery: home, lists and genres (12); Listing and condition grading (10); Seller onboarding (6) |
| 4 | 35 | Book page and likes (10); Admin and compliance (9); Search (6) |
| 5 | 34 | Cart, checkout and payment (12); Disputes and messaging (10); Orders and fulfilment (8) |
| 6 | 36 | Admin and compliance (17); Legal and regulatory compliance (NL/EU) (8); Orders and fulfilment (5) |
| 7 | 32 | Launch readiness (11); Legal and regulatory compliance (NL/EU) (10); Payouts and seller money (5) |

## Sprint 0

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `1-1-decide-tech-stack` | Decide the tech stack (ADR-0002) | — | — |
| `1-2-project-skeleton` | Create the application skeleton | — | 1.1 |
| `1-3-ci-lint-typecheck` | Run lint and type-check in CI | — | 1.2 |
| `1-4-unit-test-runner` | Add the unit test runner | — | 1.2 |
| `1-5-e2e-test-runner` | Add the end-to-end browser test runner | — | 1.2 |
| `1-6-database-migrations` | Set up the database and migrations | — | 1.2 |
| `1-8-config-and-secrets` | Load configuration and secrets safely | — | 1.2 |
| `1-9-logging-error-tracking` | Add structured logging and error tracking | — | 1.2 |
| `1-10-email-service` | Add the email service with a dev inbox | — | 1.2 |
| `1-11-file-storage` | Add file storage for images | — | 1.2 |
| `1-13-money-utilities` | Money in integer cents with nl-NL formatting | — | 1.2 |
| `1-14-i18n-setup` | Set up translations (nl-NL default, en) | — | 1.2 |
| `1-15-verification-gate` | Configure the verify-before-commit gate | — | 1.3, 1.4, 1.5 |
| `1-17-browser-test-tooling` | Browser testing for every AI tool | — | 1.2 |
| `1-18-bmad-install-pin` | Install and pin BMAD with all team tools | — | — |
| `2-1-design-tokens` | Implement the design tokens | StyleGuide | 1.2, 1.15 |
| `4-4-isbn-utils` | ISBN validation and conversion | — | 1.2, 1.15 |
| `5-5-kvk-btw-validators` | KVK and BTW id validators | Onboarding | 1.2, 1.15 |
| `16-1-compliance-register` | Compliance register and legal review | — | — |
| `16-15-gdpr-records-dpa` | GDPR processing register and processor agreements | — | 1.1 |

## Sprint 1

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `1-7-dev-seed-data` | Add a dev seed command with fake data | — | 1.6 |
| `1-12-staging-deploy` | Deploy main to staging automatically | — | 1.3, 1.6 |
| `1-16-viewport-test-matrix` | Browser tests on a device matrix, incl. Safari (WebKit) | — | 1.5 |
| `2-2-button-component` | Button component | StyleGuide | 2.1 |
| `2-3-form-components` | Form field components | StyleGuide | 2.1 |
| `2-4-grade-status-chips` | Grade and status chips | StyleGuide | 2.1 |
| `2-5-book-card` | Book card component (PO mockup) | Main | 2.1 |
| `2-6-buyer-header` | Buyer header | BuyerHeader | 2.2, 2.3 |
| `2-7-footer` | Footer | Main | 2.1 |
| `2-8-seller-header` | Seller area: site header plus seller tabs | SellerHeader | 2.2 |
| `2-9-admin-layout` | Admin layout and navigation | AdminNav | 2.2 |
| `2-10-state-components` | Empty, error and loading states | States | 2.2 |
| `2-11-mobile-shell` | Mobile header and bottom navigation | HomeMobile | 2.6 |
| `2-12-tabs-pagination` | Tabs and pagination components | Genre | 2.2 |
| `2-13-account-menu-tabs` | Shared account menu (sidebar / tab row) | Liked | 2.6 |
| `3-1-user-model` | User model | — | 1.6 |
| `3-2-register-api` | Register API | — | 3.1 |
| `3-3-register-page` | Register page | Auth | 3.2, 2.3 |
| `3-4-email-verification` | Email verification | Auth | 3.2, 1.10 |
| `3-5-login-logout` | Log in and log out | Auth | 3.1, 2.3 |
| `3-6-password-reset` | Password reset | Auth | 3.5, 1.10 |
| `3-7-profile-menu` | Profile menu | BuyerHeader | 3.5, 2.6 |
| `3-8-login-gate` | Login gate for likes and buying | States | 3.5 |
| `3-9-profile-details` | Edit profile details | Account | 3.5 |
| `3-10-address-book` | Address book | Account | 3.5 |
| `3-14-role-permissions` | Role checks | — | 3.5 |
| `3-16-two-factor-auth` | Two-factor authentication | AccountSettings | 3.5 |
| `4-1-edition-model` | Book edition model | — | 1.6 |
| `4-2-author-publisher-models` | Author and publisher models | — | 4.1 |
| `4-3-genre-model` | Genre tree model and starter set | — | 4.1 |
| `4-5-isbndb-client` | ISBNdb client | — | 4.4, 1.8 |
| `4-6-google-books-client` | Google Books client | — | 4.4 |
| `4-7-open-library-client` | Open Library client | — | 4.4 |
| `4-8-lookup-chain` | Lookup chain: Boekkring → ISBNdb → Google Books → Open Library | Listing | 4.1, 4.5, 4.6, 4.7 |

## Sprint 2

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `3-11-notification-settings` | Settings page (Instellingen) | AccountSettings | 3.9 |
| `3-12-data-export` | Download my data | AccountSettings | 3.9 |
| `3-13-deletion-request` | Request account deletion | AccountSettings | 3.9 |
| `4-9-title-edition-search` | Find editions by title | Listing | 4.8 |
| `4-10-cover-images` | Store cover images | — | 4.8, 1.11 |
| `4-11-manual-book-create` | Create a manual book | ManualBook | 4.1, 4.4 |
| `4-12-listing-model` | Listing (copy) model | — | 4.1 |
| `4-13-best-price-aggregate` | Best price and offer count per edition | — | 4.12 |
| `4-14-classics-rule` | Classics rule | — | 4.1 |
| `5-1-shop-model` | Shop model and status flow | — | 3.1 |
| `5-2-start-selling-entry` | Start selling entry point | Menus | 5.1, 3.7 |
| `5-3-onb-stepper-autosave` | Registration stepper and autosave | OnbSteps | 5.1, 2.3 |
| `5-4-onb-identity` | Step 1: shop identity | OnbIdentity | 5.3, 1.11 |
| `5-6-onb-business` | Step 2: business and contact details | Onboarding | 5.3, 5.5 |
| `5-7-encrypt-sensitive` | Encrypt sensitive seller data | — | 5.1 |
| `5-9-psp-seller-account` | Seller account at the payment provider | — | 1.1, 5.1 |
| `5-10-onb-payout` | Step 3: payouts via Stripe (embedded onboarding) | OnbPayout | 5.9, 5.7, 1.1 |
| `5-11-shipping-options-model` | Shop shipping options | — | 5.1 |
| `5-18-public-shop-page` | Public shop page | ShopPublic | 5.1, 2.5 |
| `5-20-seller-info-page` | Seller information page (Verkopersinformatie) | SellerInfo | 5.18 |
| `5-19-draft-while-pending` | Draft listings while pending | OnbStatus | 5.1, 4.12 |
| `6-1-checklist-rules-model` | Versioned checklist rules | — | 1.6 |
| `6-2-grading-engine` | Grading engine | Listing | 6.1 |
| `6-3-one-input-box` | One input box: scan, ISBN or title | Listing | 4.8, 4.9, 2.8 |
| `6-4-mobile-barcode-scan` | Camera barcode scan on mobile | ListingMobile | 6.3 |
| `6-5-confirm-edition` | Confirm the edition | Listing | 6.3 |
| `6-6-manual-book-form` | Manual book form | ManualBook | 4.11, 6.3 |
| `6-7-checklist-ui` | Checklist UI with live grade | Listing | 6.2, 2.3 |
| `6-19-listing-view-counter` | Count listing views | — | 4.12 |
| `7-1-home-layout` | Home page layout | Main | 2.5, 2.6 |
| `7-2-home-row` | Home row component | Main | 7.1 |
| `7-3-curated-list-model` | Curated list model | — | 4.1 |
| `7-4-recommended-row` | Recommended row (admin picks) | Main | 7.2, 7.3 |
| `7-5-most-sold-row` | Most sold row | Main | 7.2, 7.3 |
| `7-6-popular-row` | Popular row | Main | 7.2, 7.3 |

## Sprint 3

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `5-22-stripe-requirements-sync` | Keep Stripe requirements in sync | Dashboard | 5.10 |
| `5-13-onb-review-submit` | Step 4: review and submit | OnbReview | 5.4, 5.6, 5.10 |
| `5-14-application-status-page` | Application status page | OnbStatus | 5.13 |
| `5-15-shop-status-emails` | Shop status emails | Emails | 5.13, 1.10 |
| `5-16-shop-settings-page` | Shop settings page | ShopSettings | 5.13, 2.8 |
| `5-17-re-review-on-change` | Re-review after KVK or BTW id change | ShopSettings | 5.16 |
| `6-8-format-toggle-dust-jacket` | Format toggle and dust jacket item | Listing | 6.7 |
| `6-9-blocked-conditions` | Blocked conditions notice | Listing | 6.7 |
| `6-10-price-net-earnings` | Price with net earnings preview | Listing | 6.7, 1.13 |
| `6-11-listing-shipping-options` | Choose shipping options per listing | Listing | 5.11, 6.7 |
| `6-12-copy-photos` | Photos of the actual copy | Listing | 6.7, 1.11 |
| `6-13-storage-reference` | Internal storage reference | Listing | 6.7 |
| `6-14-condition-note` | Description of the copy | Listing | 6.7 |
| `6-15-save-draft-publish` | Save as draft or publish | Listing | 6.10, 6.11, 5.19 |
| `6-16-listings-table` | Listings page | Listings | 6.15, 2.12 |
| `6-20-mobile-checklist` | Checklist on phones with pinned grade | ListingChecklistMobile | 6.7, 2.11 |
| `7-7-top100` | Top 100 row and list | ListPage | 7.2, 7.3 |
| `7-8-classics-row` | Classics row | Main | 7.2, 4.14 |
| `7-9-new-arrivals-row` | New arrivals row | Main | 7.2, 4.13 |
| `7-10-discover-list-page` | List pages with tabs (one page per list) | ListBestsellers | 7.7, 2.12 |
| `7-11-bestseller-import` | Import bestseller lists | AdminLists | 7.3, 4.8 |
| `7-12-genres-menu` | Genres menu | BuyerHeader | 4.3, 2.6 |
| `7-13-discover-menu` | Discover menu | BuyerHeader | 2.6 |
| `7-18-genres-overview` | Genres overview page | Genres | 4.3, 7.12 |
| `7-19-ontdekken-overview` | Ontdekken overview page | Ontdekken | 7.10, 7.13 |
| `7-14-genre-page` | Genre page | Genre | 4.3, 2.5, 2.12 |
| `7-15-author-page` | Author page | Author | 4.2, 2.5 |
| `7-16-publisher-language-pages` | Publisher and language pages | Author | 7.15 |
| `8-1-search-index` | Search index | — | 4.13, 1.1 |
| `8-2-search-api-fields` | Search API with field selector | Search | 8.1 |
| `8-3-typo-tolerance` | Typo tolerance | Search | 8.2 |
| `8-4-isbn-direct` | ISBN search opens the book | Search | 8.2, 4.4 |
| `8-5-results-page` | Search results page | Search | 8.2, 2.5 |
| `9-1-book-summary` | Book summary block | Book | 4.2, 2.6 |
| `9-2-offers-list` | Offers list | Book | 4.12, 2.4 |

## Sprint 4

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `5-12-shop-shipping-settings` | Shipping and returns in shop settings | ShopShipping | 5.11, 5.16 |
| `6-17-edit-listing-regrade` | Edit a listing | Listings | 6.16 |
| `6-18-pause-resume-delete` | Pause, resume and delete listings | Listings | 6.16 |
| `8-6-filters-genre-language-format` | Filters: genre, language, format | Search | 8.5 |
| `8-7-filters-grade-price` | Filters: grade and price | Search | 8.5 |
| `8-8-sort-options` | Sort results | Search | 8.5 |
| `8-9-filters-in-url` | Filters in the URL | Search | 8.6, 8.7, 8.8 |
| `8-10-no-results` | No results state | States | 8.5, 2.10 |
| `8-11-mobile-filter-sheet` | Filters as a bottom sheet on phones | SearchMobile | 8.6, 8.7 |
| `9-3-offer-ordering` | Offer sorting and filters | Book | 9.2 |
| `9-4-selected-copy` | Selected copy panel | Book | 9.2 |
| `9-5-book-details` | Book details section | Book | 9.1 |
| `9-6-related-books` | Related books | Book | 9.1, 2.5 |
| `9-7-book-mobile` | Book page on mobile | BookMobile | 9.4, 9.5 |
| `9-8-likes-api` | Likes API | — | 3.1, 4.1 |
| `9-9-like-buttons` | Heart on cards and book page | Book | 9.8, 3.8 |
| `9-10-liked-books-page` | Liked books page | Liked | 9.9 |
| `9-11-book-page-seo` | Book page SEO | Book | 9.1 |
| `9-12-sold-copy-state` | Copy just sold | States | 9.2 |
| `10-1-cart-model` | Cart model | — | 4.12, 3.1 |
| `10-2-add-to-cart` | Add to cart | Book | 10.1, 9.2 |
| `10-3-cart-page` | Cart page grouped by seller | Cart | 10.2, 5.11 |
| `10-7-order-split-model` | Orders split per seller | — | 10.1, 1.13 |
| `10-8-reserve-copies` | Reserve copies during payment | — | 10.7 |
| `11-1-order-status-machine` | Order status machine | — | 10.7 |
| `13-1-ledger-model` | Seller ledger | — | 10.7, 1.13 |
| `14-1-admin-access` | Admin access and 2FA | AdminNav | 3.14, 2.9 |
| `14-2-audit-log-model` | Append-only audit log | — | 1.6 |
| `14-3-audit-log-page` | Audit log page | AdminAudit | 14.2, 2.9 |
| `14-4-applications-queue` | Shop applications queue | Admin | 5.13, 2.9 |
| `14-5-application-decisions` | Approve, reject or ask for info | Admin | 14.4, 14.2, 5.15 |
| `14-6-shops-list` | Shops list | AdminShops | 5.1, 2.9 |
| `14-7-suspend-reinstate` | Suspend and reinstate a shop | AdminShops | 14.6, 14.2 |
| `14-8-listing-lookup` | Find a listing | AdminListing | 4.12, 2.9 |
| `14-9-grade-override` | Override a grade | AdminListing | 14.8, 14.2 |

## Sprint 5

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `3-15-permission-model` | Permission model with roles | AdminRoles | 3.14, 14.2 |
| `5-8-dac7-on-trigger` | DAC7 details when the threshold is reached | SellerDac7 | 5.6, 5.7, 13.1 |
| `5-21-dac7-threshold-job` | DAC7 threshold counter | — | 13.1, 5.1 |
| `5-23-shop-team` | Shop team and permissions | ShopTeam | 3.15, 3.16, 5.16 |
| `10-4-cart-availability` | Unavailable items in cart | Cart | 10.3 |
| `10-5-checkout-address` | Checkout: delivery address | Checkout | 10.3, 3.10 |
| `10-6-checkout-shipping` | Checkout: shipping per seller | Checkout | 10.5 |
| `10-9-pay-ideal` | Pay with iDEAL | Checkout | 10.8, 1.1 |
| `10-10-pay-card` | Pay with card | Checkout | 10.9 |
| `10-11-payment-webhook` | Payment webhook | — | 10.9 |
| `10-12-payment-failure` | Failed or cancelled payment | States | 10.11 |
| `10-13-order-confirmation-page` | Order confirmation page | OrderConfirm | 10.11 |
| `10-14-order-confirmation-email` | Order confirmation email | Emails | 10.11, 1.10 |
| `10-15-terms-withdrawal` | Terms and withdrawal notice at checkout | Checkout | 10.6 |
| `10-16-order-invoice` | Order invoice PDF | OrderDetail | 10.11 |
| `10-17-mobile-checkout` | Checkout on phones with sticky pay bar | CheckoutMobile | 10.9, 2.11 |
| `11-2-new-order-seller-email` | New order notification for sellers | Emails | 11.1, 1.10 |
| `11-3-seller-orders-page` | Seller orders page | SellerOrders | 11.1, 2.8 |
| `11-4-seller-order-detail` | Seller order detail | SellerOrderDetail | 11.3 |
| `11-5-packing-slip-pdf` | Packing slip PDF | PackingSlip | 11.4 |
| `11-7-mark-shipped` | Mark shipped with tracking | SellerOrderDetail | 11.4 |
| `11-9-buyer-orders-page` | My orders page | Orders | 11.1 |
| `11-13-handling-time-overdue` | Late shipment reminder | SellerOrders | 11.3 |
| `11-15-seller-tables-as-cards` | Seller tables as cards on phones | SellerOrdersMobile | 11.3, 6.16 |
| `12-1-message-model` | Message threads (pre-sale and per order) | — | 11.1 |
| `12-2-buyer-message-seller` | Buyer asks the seller a question | BuyerMessages | 12.1 |
| `12-3-seller-messages-page` | Seller messages page | Messages | 12.1, 2.8 |
| `12-14-buyer-messages-page` | Buyer messages page | BuyerMessages | 12.1, 12.2 |
| `12-4-message-notifications` | Message notifications | Emails | 12.1, 1.10 |
| `12-5-dispute-model` | Dispute model | — | 11.1 |
| `12-6-report-problem-form` | Report a problem form | ReportProblem | 12.5 |
| `12-7-dispute-window` | 30-day report window | ReportProblem | 12.6 |
| `12-9-seller-reply-deadline` | Seller reply deadline | Messages | 12.3, 12.5 |
| `12-10-admin-disputes-list` | Admin disputes list | AdminDisputes | 12.5, 2.9 |

## Sprint 6

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `11-6-bulk-packing-slips` | Print all packing slips | SellerOrders | 11.5 |
| `11-8-tracking-links` | Carrier tracking links | OrderDetail | 11.7 |
| `11-10-buyer-order-detail` | Order detail with timeline | OrderDetail | 11.9, 11.8 |
| `11-11-confirm-delivery` | Confirm delivery | OrderDetail | 11.10 |
| `11-14-buyer-status-emails` | Order status emails for buyers | Emails | 11.7, 1.10 |
| `12-13-contact-detail-filter` | Block contact details and off-platform payment in messages | BuyerMessages | 12.1 |
| `12-11-admin-dispute-decision` | Decide a dispute | AdminDisputes | 12.10, 14.2 |
| `12-12-refund-execution` | Execute refunds | — | 12.11, 13.1 |
| `12-13-dispute-grade-fix` | Correct the grade from a dispute | AdminDisputes | 12.11, 14.9 |
| `13-2-commission-calc` | Commission calculation | — | 13.1 |
| `13-8-dashboard-to-ship` | Dashboard: to ship and recent orders | Dashboard | 11.3 |
| `14-26-admin-roles` | Admin roles, custom roles and staff | AdminRoles | 3.15, 14.1, 14.2 |
| `14-28-admin-contact-details` | Contact details for admins | AdminOrders | 14.26, 14.2 |
| `14-10-remove-content` | Remove a listing or book page | AdminListing | 14.8, 14.2 |
| `14-11-manual-books-queue` | Manual books queue | AdminManualBooks | 4.11, 2.9 |
| `14-12-merge-manual-book` | Merge, edit or approve manual books | AdminManualBooks | 14.11, 14.2 |
| `14-13-curated-lists-admin` | Curated lists admin | AdminLists | 7.3, 2.9 |
| `14-14-genre-tree-admin` | Genre tree admin | AdminGenres | 4.3, 2.9 |
| `14-15-checklist-rules-admin` | Checklist rules admin | AdminChecklist | 6.1, 14.2 |
| `14-16-commission-settings` | Commission and timer settings | AdminSettings | 13.2, 14.2 |
| `14-17-shipping-methods-admin` | Shipping methods admin | AdminSettings | 5.11, 2.9 |
| `14-18-deletion-requests-admin` | Process account deletion requests | AdminAudit | 3.13, 14.2 |
| `14-19-dac7-report` | Yearly DAC7 report (legal duty) | AdminSettings | 5.8, 13.1, 14.2 |
| `14-21-admin-edit-listing` | Admin edits any listing | AdminListing | 14.8, 14.2 |
| `14-22-admin-orders` | Admin orders overview | AdminOrders | 11.1, 2.9 |
| `14-24-admin-shop-settings` | Admin edits a shop's settings | AdminShops | 5.16, 14.2 |
| `14-25-suspend-users` | Suspend or reinstate a user account | AdminShops | 14.2, 3.5 |
| `14-26-hide-listing` | Temporarily hide a listing | AdminListing | 14.8, 14.2 |
| `16-2-trader-info-display` | Show that every seller is a business, with its details | Book | 9.4, 5.20 |
| `16-4-ranking-transparency` | How ranking works page | RankingInfo | 9.3, 8.8 |
| `16-5-withdrawal-right` | 14-day right of withdrawal | Withdrawal | 11.10, 12.12 |
| `16-6-price-rules` | Price display rules | Book | 9.2, 10.3 |
| `16-7-report-illegal-content` | Report illegal content (notice and action) | ReportContent | 14.26, 14.10 |
| `16-8-statement-of-reasons` | Statement of reasons for every restriction | Emails | 14.7, 14.10, 14.25, 14.26 |
| `16-9-appeal-decision` | Appeal a decision | ReportContent | 16.8 |
| `16-10-contact-points-imprint` | Contact points and company details | LegalInfo | 2.7 |

## Sprint 7

| Story | Title | Screen | Depends on |
|---|---|---|---|
| `9-13-seller-rating` | Rate a seller after a completed order | OrderReview | 11.1, 11.10 |
| `9-14-shop-reviews-section` | Reviews on the shop page | ShopPublic | 9.13 |
| `9-15-review-moderation` | Review moderation | — | 9.13, 14.2 |
| `11-12-auto-complete` | Auto-complete orders | — | 11.11 |
| `12-8-dispute-holds-payout` | Open dispute holds the payout | Payouts | 12.5, 13.3 |
| `13-3-payout-eligibility` | Payout eligibility (30-day hold) | — | 13.1, 11.11 |
| `13-4-payout-job` | Scheduled payouts | — | 13.3, 5.10 |
| `13-5-payouts-page` | Payouts page | Payouts | 13.3, 2.8 |
| `13-6-statement-csv` | Statement and CSV export | Payouts | 13.5 |
| `13-7-payout-pause-states` | Paused payouts explained | Payouts | 13.5 |
| `14-23-admin-payouts` | Admin payouts overview | AdminOrders | 13.4, 14.2 |
| `16-3-precontract-info` | Pre-contract information at checkout | Checkout | 10.6, 16.5 |
| `16-11-terms-versioning` | Versioned terms with 15-day change notice | LegalInfo | 15.1, 5.13 |
| `16-12-trader-self-certification` | Explicit trader declaration at registration | OnbReview | 5.13 |
| `16-13-product-safety-process` | Product safety contact point and authority requests | LegalInfo | 14.26 |
| `16-14-vat-scheme-invoices` | Seller VAT scheme and correct invoices | Onboarding | 5.6, 10.16 |
| `16-16-retention-jobs` | Data retention and deletion jobs | — | 16.15, 3.13 |
| `16-17-breach-procedure` | Data breach procedure | — | 15.8 |
| `16-18-accessibility-statement` | Accessibility statement | LegalInfo | 15.5 |
| `16-19-marketing-consent` | Email marketing consent rules | Account | 3.11 |
| `16-20-no-geoblocking` | No unjustified geo-blocking | Checkout | 10.5 |
| `15-1-legal-pages` | Legal pages | Main | 2.7 |
| `15-2-cookie-consent` | Cookie consent | Main | 2.7 |
| `15-3-auth-rate-limiting` | Rate limiting on login and sign-up | — | 3.5, 4.8 |
| `15-4-security-review` | Security review | — | 10.11, 14.1 |
| `15-5-accessibility-audit` | Accessibility audit (WCAG 2.2 AA) | — | 10.13, 6.15 |
| `15-6-performance-budget` | Performance budget | — | 9.7, 8.5 |
| `15-7-backups-restore` | Backups and restore test | — | 1.12 |
| `15-8-monitoring-alerts` | Monitoring and alerts | — | 1.9, 13.4 |
| `15-9-privacy-analytics` | Privacy-friendly analytics | — | 15.2 |
| `15-10-first-catalog-import` | Fill the catalog with the first sellers' books | — | 6.15 |
| `15-11-go-live-checklist` | Go-live checklist | — | 15.4, 15.5, 15.7, 15.8 |

## After the MVP (S = should, C = later phases)

| Story | Title | Priority |
|---|---|---|
| `7-17-personal-recommendations` | Personal Recommended row | S |
| `13-9-dashboard-kpis` | Dashboard: sales totals | S |
| `13-10-stale-listings` | Dashboard: no views in 90 days | S |
| `14-27-seller-impersonation` | View a shop as support, with consent | S |
| `14-20-admin-dashboard` | Admin dashboard | S |
| `17-1-bulk-upload` | Bulk upload with one-time condition exemption | C |
| `17-2-belgium` | Belgium: Bancontact, Belgian shipping and VAT | C |
| `17-3-bol-stock-sync` | Stock sync with bol | C |
| `17-4-carrier-labels` | Carrier shipping labels | C |
| `17-5-seller-api` | Seller API | C |
| `17-6-promoted-listings` | Promoted listings | C |
| `17-7-mobile-app` | Mobile app (iOS and Android) | C |
| `17-8-register-auto-check` | Automatic KVK and BTW register checks | C |
