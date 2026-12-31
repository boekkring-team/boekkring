# Processing register

**Status: draft prepared by the development team, not legal advice.** A Dutch lawyer must
review it before launch (story 16.1). Last changed: 2026-12-30.

This register lists the personal data Boekkring plans to use, why, on which legal basis, who
receives it and how long it is kept (GDPR Art. 30). It describes the planned product, not
what a live service does today. Story 16.16 builds the deletion jobs from this file, and the
privacy statement (story 15.1) must match it.

- **Controller:** Boekkring. The legal entity and contact details are not decided (open decision 44).
- **Sources:** `docs/architecture/data-model.md`, `flows.md`, `algorithms.md`,
  `architecture-draft.md`, ADR-0002, the MVP brief and `epics.md`.
- **Processors and their agreements:** [processors.md](processors.md).
- **DPIA screening:** [dpia-screening.md](dpia-screening.md).

## Processing activities

Every period is a proposal by the team, except the 7 years for tax records. Reasons and the
action at the end of each period are in the next section. "Hosting provider" and other providers
are listed in `processors.md`.

| Data type | Purpose | Data subjects | Legal basis | Recipients | Retention |
|---|---|---|---|---|---|
| Account data | Create and run the account: name, email, password hash, optional phone, language, roles, accepted terms | Registered users | Art. 6(1)(b) GDPR | Boekkring staff, hosting provider, email provider | 30 days from completion of the account deletion request; proposed, lawyer to confirm |
| Saved addresses | Fill in the delivery address at checkout | Buyers | Art. 6(1)(b) GDPR | Hosting provider | 30 days from deletion of the address or the account; proposed, lawyer to confirm |
| Email verification and reset tokens | Confirm an email address and reset a password (stored as a hash) | Registered users | Art. 6(1)(b) GDPR | Hosting provider, email provider | 7 days from expiry or use of the token; proposed, lawyer to confirm |
| Sign-in and two-factor data | Keep users signed in and protect accounts. Legitimate interest: security of accounts, shops and the admin area | Registered users, shop team members, Boekkring staff | Art. 6(1)(f) GDPR | Hosting provider | 30 days from the end of the session, removal of the factor or deletion of the account; proposed, lawyer to confirm |
| Marketing email preference | Send marketing email to people who opted in (Telecommunicatiewet, story 16.19) | Users who opted in | Art. 6(1)(a) GDPR | Email provider, hosting provider | 30 days from withdrawal of consent or deletion of the account; proposed, lawyer to confirm |
| Likes | Show a user their liked books and count likes for the Popular list | Registered users | Art. 6(1)(b) GDPR | Hosting provider | 30 days from removal of the like or deletion of the account; proposed, lawyer to confirm |
| Privacy requests | Handle export and deletion requests and show that they were handled (GDPR Art. 12 and 15 to 20) | Registered users | Art. 6(1)(c) GDPR | Boekkring staff, hosting provider, email provider | 2 years from completion of the request; proposed, lawyer to confirm |
| Shop and business data | Run the bookshop and show buyers who the seller is: legal name, KVK, BTW id, business address, shop profile, shipping and return settings | Sellers who are sole traders, and people named in shop data | Art. 6(1)(b) GDPR | Buyers and visitors (public seller details), Boekkring staff, hosting provider | 2 years from closure of the shop; proposed, lawyer to confirm |
| Shop contact person | Reach the shop about its account. Legitimate interest: contact with the business behind a shop. Never shown to buyers (open decision 53) | Contact persons of shops | Art. 6(1)(f) GDPR | Boekkring staff, hosting provider | 1 year from closure of the shop or replacement of the contact person; proposed, lawyer to confirm |
| Payout account status | Pay sellers through Stripe: Stripe account id, open requirements, last 4 digits of the bank account | Sellers who are sole traders | Art. 6(1)(b) GDPR | Payment provider, Boekkring staff, hosting provider | 1 year from the last payout after closure of the shop; proposed, lawyer to confirm |
| Sole trader tax number (TIN) | Report sellers to the tax authority under DAC7 (Wet op de internationale bijstandsverlening bij de heffing van belastingen, Art. 10i and 10j). FLAG FOR THE LAWYER: for a sole trader this number may be the BSN, which may only be used where a law provides for it (UAVG Art. 46); the lawyer must confirm that Boekkring may collect and store it | Sellers who are sole traders and reach the DAC7 threshold | Art. 6(1)(c) GDPR | Belastingdienst, the seller concerned, a small group of Boekkring staff (each access logged), hosting provider | 5 years from the end of the calendar year reported on; proposed, lawyer to confirm |
| DAC7 counters and reports | Count sales and revenue per seller per year, and file the yearly DAC7 report (same act, Art. 10j; copy to the seller, Art. 10o) | Sellers who are sole traders | Art. 6(1)(c) GDPR | Belastingdienst, the seller concerned, Boekkring staff, hosting provider | 5 years from the end of the calendar year reported on; proposed, lawyer to confirm |
| Shop team members | Give people access to a shop: invitation, role, activity. Legitimate interest: controlled and traceable shop access | Shop team members and invited people | Art. 6(1)(f) GDPR | Shop owner, Boekkring staff, email provider, hosting provider | 1 year from removal of the member or expiry of the invitation; proposed, lawyer to confirm |
| Shop status history | Record why a shop was approved, returned, suspended or reinstated. Legitimate interest: being able to explain decisions and handle appeals | Sellers who are sole traders, staff who decided | Art. 6(1)(f) GDPR | The seller concerned, Boekkring staff, hosting provider | 2 years from closure of the shop; proposed, lawyer to confirm |
| Trader and terms declarations | Prove that a seller declared to be a trader and accepted the terms (includes IP address). Legitimate interest: evidence in a dispute | People who registered a shop | Art. 6(1)(f) GDPR | Boekkring staff, hosting provider | 5 years from closure of the shop; proposed, lawyer to confirm |
| Listings and photos | Offer copies for sale: price, condition, note, photos, storage reference, daily view totals | Sellers who are sole traders, and people whose name or note is visible in a book | Art. 6(1)(b) GDPR | Buyers and visitors, Boekkring staff, hosting provider | 1 year from sale, deletion or removal of the listing; proposed, lawyer to confirm |
| Author and publisher names in the catalog | Identify books and let people search and browse by author or publisher. Legitimate interest: a correct and searchable book catalog, using names that are already published on the books | Authors, and publishers named after a person, some of them living | Art. 6(1)(f) GDPR | Visitors, hosting provider | 1 year from removal of the last edition with that name from the catalog; proposed, lawyer to confirm |
| Book lookup cache | Reuse the answer of an outside book source, so that the same book is not looked up again. Legitimate interest: a fast lookup with fewer outside requests | Authors, and publishers named after a person, some of them living | Art. 6(1)(f) GDPR | Hosting provider | 30 days from the date of the lookup; proposed, lawyer to confirm |
| Seller reviews | Show ratings and replies on the shop page. Legitimate interest: honest information for buyers | Buyers who write a review, sellers who are sole traders | Art. 6(1)(f) GDPR | Visitors, Boekkring staff, hosting provider | 2 years from closure of the reviewed shop; proposed, lawyer to confirm |
| Shopping cart | Keep chosen copies until checkout | Registered users | Art. 6(1)(b) GDPR | Hosting provider | 90 days from the last change to the cart; proposed, lawyer to confirm |
| Order handling data | Deliver and support an order: delivery name and address, carrier, tracking code, status timeline | Buyers, sellers who are sole traders | Art. 6(1)(b) GDPR | The seller of the order, Boekkring staff, hosting provider, email provider | 2 years from completion, cancellation or refund of the order; proposed, lawyer to confirm |
| Tax records | Keep the financial administration: order amounts, payments, invoices, commission, refunds, ledger, payouts (Algemene wet inzake rijksbelastingen, Art. 52) | Buyers, sellers who are sole traders | Art. 6(1)(c) GDPR | Belastingdienst on request, payment provider, buyer and seller for their own order, Boekkring staff, hosting provider | 7 years from the end of the financial year |
| Messages and attachments | Let buyers and sellers talk before and after an order. Staff read an order thread only while a problem or report is open, and each read is logged | Buyers, sellers, shop team members | Art. 6(1)(b) GDPR | The other party in the thread, Boekkring staff (limited), hosting provider, email provider (notification) | 1 year from the last message in the thread or completion of the linked order, whichever is later; proposed, lawyer to confirm |
| Contact detail screening results | Check messages and listing descriptions for phone numbers, email addresses, IBANs and payment links, and hold or block them (story 12.13, key `12-13-contact-detail-filter`; story 6.14; open decision 57). Legitimate interest: protecting users from scams and payment outside the platform | Buyers, sellers, shop team members | Art. 6(1)(f) GDPR | Boekkring staff who review held text, hosting provider | 90 days from the decision on the held text; proposed, lawyer to confirm |
| Problem reports and disputes | Handle a reported problem and decide on a refund | Buyers, sellers who are sole traders, staff who decided | Art. 6(1)(b) GDPR | The other party, Boekkring staff, hosting provider, email provider | 2 years from the decision or solution; proposed, lawyer to confirm |
| Dispute photos | Show the condition of a received book | Buyers | Art. 6(1)(b) GDPR | The other party, Boekkring staff, hosting provider | 6 months from the decision or solution; proposed, lawyer to confirm |
| Illegal content reports and appeals | Receive reports, decide, and send reasons (Digital Services Act Art. 16 and 17) | People who report, sellers and users concerned | Art. 6(1)(c) GDPR | Boekkring staff, the parties concerned (decision and reasons), hosting provider, email provider | 1 year from the final decision; proposed, lawyer to confirm |
| Staff accounts and roles | Give Boekkring staff the right access, and show who changed a setting, role or checklist. Legitimate interest: a secure and accountable admin area | Boekkring staff and temporary external staff | Art. 6(1)(f) GDPR | Boekkring administrators, hosting provider | 2 years from the end of the person's access; proposed, lawyer to confirm |
| Audit and access logs | Show who did what in the admin area and who viewed contact details. Legitimate interest: accountability and detecting misuse | Boekkring staff, and users and sellers named in an entry | Art. 6(1)(f) GDPR | A small group of Boekkring staff, hosting provider | 2 years from the date of the log entry; proposed, lawyer to confirm |
| Technical logs and error reports | Find faults and attacks. The design allows no personal data in logs, but an IP address or id could slip in. Legitimate interest: a working and secure service | Visitors and users | Art. 6(1)(f) GDPR | Error tracking provider, hosting provider, developers | 30 days from the date of the log entry; proposed, lawyer to confirm |
| Backups | Restore the service after a failure (encrypted daily copies of the database). Legitimate interest: no loss of orders and accounts | Everyone in the database | Art. 6(1)(f) GDPR | Hosting provider, the few staff who can restore | 30 days from creation of the backup; proposed, lawyer to confirm |

## Retention details for story 16.16

"Anonymise" means that nobody can link the row to a person any more. Replacing a name by an id
that still leads to an account is not enough.

| Data type | Action at the end | Reason for the period |
|---|---|---|
| Account data | Delete, or anonymise where an order or review still points to it | Short time to undo a mistake. Open orders block deletion (story 3.13) |
| Saved addresses | Delete | Not needed after removal. Orders have their own copy |
| Email verification and reset tokens | Delete | Tokens work for 24 hours (verify) or 1 hour (reset). A few days help to solve login problems |
| Sign-in and two-factor data | Delete | Useful for a short time after a security incident |
| Marketing email preference | Delete the consent details, keep only "no marketing" while the account exists | Sending stops at once on withdrawal. The days are for processing it |
| Likes | Delete | No use after removal |
| Privacy requests | Delete | Show that a request was handled if someone complains later |
| Shop and business data | Delete what tax records do not need | Late questions from buyers and authorities |
| Shop contact person | Delete | Only needed while something can still be open |
| Payout account status | Delete | Late refunds and corrections. Stripe keeps its own records |
| Sole trader tax number (TIN) | Delete the encrypted value | Directive 2011/16/EU, Annex V (added by DAC7) sets at least 5 and at most 10 years after the reported period. We propose the shortest period |
| DAC7 counters and reports | Delete | Same as above |
| Shop team members | Delete | Questions about who did what in a shop |
| Shop status history | Delete | Late appeals |
| Trader and terms declarations | Delete | Evidence for claims under the seller contract. The lawyer must set the right limitation period |
| Listings and photos | Delete photos and note. Keep book, grade and price without a link to the seller | Problem reports are possible until 30 days after delivery, and sellers may need their history |
| Author and publisher names in the catalog | Delete the name and its links to editions | The name is needed as long as the book is in the catalog. The year avoids deleting and adding the same name again |
| Book lookup cache | Delete the cached answer | `algorithms.md` section 3 already uses 30 days for this cache |
| Seller reviews | Delete. If only the writer's account is deleted, anonymise the writer | Reviews help while the shop exists |
| Shopping cart | Delete | An older cart is probably abandoned |
| Order handling data | Delete name, address and tracking code. Keep the amounts as tax records | Late complaints about a delivered book |
| Tax records | Delete or anonymise | Legal duty. The basic administration must be kept 7 years |
| Messages and attachments | Delete | Covers the 30-day problem window and late questions |
| Contact detail screening results | Delete the hold reason and any held text that was not published or sent. A sent message or published description follows its own period | Time for an appeal, and for checking whether the filter works well |
| Problem reports and disputes | Delete the text, keep refund amounts as tax records | Late objections to a decision |
| Dispute photos | Delete | Photos can show a home or a person, so they go sooner than the report |
| Illegal content reports and appeals | Delete or anonymise | Time for appeals and authority questions |
| Staff accounts and roles | Delete, or replace the person by "former staff" | Explain past changes |
| Audit and access logs | Delete whole periods with a separate database role | Long enough to investigate misuse |
| Technical logs and error reports | Delete | Enough to find a fault |
| Backups | Overwrite or delete | After a restore, the deletion jobs must run again before the site opens |

**Rule for every deletion job:** skip data that an open order, dispute, appeal or legal claim still
needs, and delete it when that ends. The job must record why it skipped something, so that nothing
stays by accident.

## Transfers outside the EU

The plan is to keep data in the EU: hosting in Germany, and an EU region for email, file storage and
error tracking (ADR-0002). Stripe and Sentry can still process some data outside the EU, for example in
the United States. The location of each provider, and what we found about these transfers, is in
[processors.md](processors.md). The lawyer must check the safeguards.

## Planned security measures

General description for GDPR Art. 30(1)(g). These measures are **planned** in the architecture draft, the
data model and ADR-0002. Most are not built yet, and this list does not claim that they work today.

- **Hosting:** servers and file storage in the EU.
- **Stored data:** the tax number is encrypted. Passwords and email tokens are stored only as hashes.
  Boekkring stores no card data, IBAN or identity documents; Stripe holds them.
- **Access:** session cookies that scripts cannot read, two-factor sign-in for staff, shop owners and shop
  team members, roles with limited rights, and a database user with only the rights it needs.
- **Traceability:** an append-only audit log of admin actions, and a log of every view of contact details.
- **Application:** a check against the OWASP top 10 per epic, rate limits on sign-in, lookups and messages,
  and signature checks on messages from the payment provider.
- **Uploads:** type and size are checked, hidden photo data is removed, and files are served from a separate domain.
- **Logs and analytics:** no personal data by design.
- **Recovery:** daily backups with a tested restore.

## Data-model table coverage

"Personal" here means that the table holds data about a person or points to one, directly or
through a shop. A shop can be a sole trader, so shop data counts as personal data.

| Data-model table | Classification | Register data type |
|---|---|---|
| users | personal | Account data; Marketing email preference |
| addresses | personal | Saved addresses |
| email_tokens | personal | Email verification and reset tokens |
| likes | personal | Likes |
| data_requests | personal | Privacy requests |
| editions | non-personal | — |
| authors | personal | Author and publisher names in the catalog |
| edition_authors | personal | Author and publisher names in the catalog |
| publishers | personal | Author and publisher names in the catalog |
| genres | non-personal | — |
| edition_genres | non-personal | — |
| lookup_cache | personal | Book lookup cache |
| shops | personal | Shop and business data; Shop contact person; Payout account status; Sole trader tax number (TIN); DAC7 counters and reports |
| seller_year_counters | personal | DAC7 counters and reports |
| seller_reviews | personal | Seller reviews |
| shop_status_events | personal | Shop status history |
| shipping_methods | non-personal | — |
| shop_shipping_options | personal | Shop and business data |
| checklist_versions | personal | Staff accounts and roles |
| checklist_items | non-personal | — |
| listings | personal | Listings and photos |
| listing_shipping_options | personal | Listings and photos |
| listing_photos | personal | Listings and photos |
| listing_views_daily | personal | Listings and photos |
| carts | personal | Shopping cart |
| cart_items | personal | Shopping cart |
| payments | personal | Tax records |
| orders | personal | Order handling data; Tax records |
| order_items | personal | Order handling data; Tax records |
| order_events | personal | Order handling data |
| invoices | personal | Tax records |
| message_threads | personal | Messages and attachments |
| messages | personal | Messages and attachments; Contact detail screening results |
| disputes | personal | Problem reports and disputes |
| dispute_photos | personal | Dispute photos |
| refunds | personal | Tax records |
| ledger_entries | personal | Tax records |
| payouts | personal | Tax records |
| curated_lists | non-personal | — |
| curated_list_items | non-personal | — |
| bestseller_imports | non-personal | — |
| settings | personal | Staff accounts and roles |
| roles | personal | Staff accounts and roles |
| role_permissions | personal | Staff accounts and roles |
| staff_members | personal | Staff accounts and roles |
| shop_members | personal | Shop team members |
| user_mfa_factors | personal | Sign-in and two-factor data |
| declarations | personal | Trader and terms declarations |
| contact_access_log | personal | Audit and access logs |
| audit_log | personal | Audit and access logs |

`authors`, `edition_authors`, `publishers` and `lookup_cache` count as personal because names of living
writers are personal data, also when they are published on a book. A publisher can carry the name of a
person, and a cached answer can contain author names. An author can object to this use (GDPR Art. 21);
staff then decide case by case.

## Open points

For the lawyer or accountant (story 16.1):

1. All periods marked "proposed" (open decision 34).
2. Whether Boekkring may collect and store a TIN that is a BSN, and under which law exactly.
3. The Dutch record period for DAC7. The directive allows 5 to 10 years. We did not find a period
   in the articles of the Dutch act, and we did not check the decree under Art. 10i.
4. When the 7 years start. This register uses the end of the financial year. The Belastingdienst
   says that the period starts when the data is no longer current.
5. Whether an invoice must show the buyer's name or address. If so, that part of the order stays
   7 years as well (open decision 36).
6. Whether each legitimate interest above is strong enough. The balancing tests are not written yet.
7. Regulation (EU) 2026/2835 reportedly widens the exemption in GDPR Art. 30(5) to organisations with
   fewer than 1,000 people from 18 January 2027
   ([source](https://pitch.law/academy/news/2026-12-omnibus-iv-gdpr-records-exemption), official text not
   checked). We keep this register anyway, because stories 16.16 and 15.1 use it.

Gaps between the sources, for the team:

1. Some tables are append-only, but this register sets an end date for their data. Story 16.16 needs a
   way to delete old rows that the app user does not have, for example a separate database role or
   tables split by period. It concerns:
   - `audit_log`: append-only, and the app user has no update or delete rights.
   - `declarations`: append-only, as proof for disputes.
   - `contact_access_log`: the data model keeps it with the audit log, so probably the same rules apply.
   - `ledger_entries`: append-only, and a shop's balance is the sum of its entries. Deleting entries after
     7 years would change the balance and break the append-only rule of story 13.1, so the team must
     first decide how old entries can go, for example by anonymising them or with an opening balance.
2. The data model has no table for sessions, for illegal content reports and appeals, or for the
   time of marketing consent (needed by story 16.19).
3. Story 5.7 speaks of an encrypted IBAN, and the data model conventions mention `iban_enc`. The
   `shops` table says that no IBAN is stored. This register follows the `shops` table.
4. The sources differ on listing descriptions. Story 6.14 (AC3) blocks phone numbers,
   email addresses and links in a description, with a message to the seller.
   Story 12.13 (key `12-13-contact-detail-filter`) applies its filter to them, and that filter holds text
   for staff review. The data model has a hold reason for `messages` but not for `listings`, so `listings`
   is not linked to the screening results above. If held descriptions are stored, add the link.
5. No source sets a limit for accounts that nobody uses any more. Without one they stay forever.
6. Personal recommendations from likes (story 7.17) are planned for phase 2 and are not in this
   register yet. Add them before that story starts.

## Sources checked on 2026-12-30

- Algemene wet inzake rijksbelastingen, Art. 52: https://wetten.overheid.nl/BWBR0002320/
- Belastingdienst, how long to keep records: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/ondernemen/administratie/hoelang-moet-u-gegevens-bewaren
- Wet op de internationale bijstandsverlening bij de heffing van belastingen, Art. 10i, 10j and 10o: https://wetten.overheid.nl/BWBR0003954/
- Directive (EU) 2021/514 (DAC7), Annex V, seen through a search summary and not in full text: https://eur-lex.europa.eu/eli/dir/2021/514/oj/eng
- Belastingdienst, DAC7 for platform operators (names the BSN as a possible tax number): https://www.belastingdienst.nl/wps/wcm/connect/en/business/content/information-for-platform-operators-dac7
- Uitvoeringswet AVG (UAVG), Art. 46: https://wetten.overheid.nl/BWBR0040940/
