# Processors

**Status: draft prepared by the development team, not legal advice.** A Dutch lawyer must
review it before launch (story 16.1). Last changed: 2026-12-30.

This file lists the outside companies that handle personal data for Boekkring, and the true state
of each data processing agreement (DPA, GDPR Art. 28). What data we use and why is in
[processing-register.md](processing-register.md).

**No DPA is concluded yet.** It is not decided who may accept agreements for Boekkring, because the
company structure is open (open decision 44). No provider may receive real personal data until its
row says `concluded`. The open agreements will be tracked in a separate story that must be done
before launch (answer to kickoff question 1, story 16.15), proposed as story 16.21 (issue #69).

## Processor register

| Category | Provider | Role | Data | Location | DPA link | Status | Date | Owner |
|---|---|---|---|---|---|---|---|---|
| payment | Stripe (Connect) | Processor for payments made on our instructions, and controller for its own duties (see notes) | Buyer payment data, order amounts, seller identity and bank details entered at Stripe, payouts | Stripe's European entities are in Ireland. Data can also go to the United States and other countries | https://stripe.com/legal/dpa | not concluded | — | to be decided (open decision 44) |
| hosting | Hetzner | Processor | Everything in the database, uploaded files and backups | Germany (ADR-0002) | https://docs.hetzner.com/general/company-and-policy/data-protection-at-hetzner/ | not concluded | — | to be decided (open decision 44) |
| email | provider not chosen | Processor (expected) | Names, email addresses and the content of service and marketing emails | An EU region is required (ADR-0002) | — | provider not chosen | — | to be decided (open decision 44), choice in story 1.10 |
| search | None: our own PostgreSQL (ADR-0002) | No separate processor | — | Same servers as hosting | No separate agreement needed: search runs in our own database and is covered by the hosting DPA | not needed | — | to be decided (open decision 44) |
| analytics | provider not chosen | Depends on the tool | None planned: usage numbers without personal data (story 15.9) | Not decided yet | — | provider not chosen | — | to be decided (open decision 44), choice in open decision 35 |
| error tracking | Sentry | Processor | Error details. No personal data intended, but an IP address or id could slip in | EU data region (ADR-0002). Some data can still be stored in or reached from the United States (see notes) | https://sentry.io/legal/dpa/ | not concluded | — | to be decided (open decision 44) |

## Notes per provider

### Stripe

- The Stripe account exists (confirmed by @ysohret, 2026-12-30).
- Stripe's DPA is incorporated by reference into its services agreement. A person who may sign for
  Boekkring must still confirm that the agreement was accepted, by whom and when. Until then the
  status stays `not concluded`.
- Stripe is **not only a processor**. Its DPA and Privacy Center say that it also acts as a
  controller, for example to detect fraud and to meet anti-money-laundering and
  know-your-customer duties. The privacy statement (story 15.1) must tell buyers and sellers this.
- Sellers enter identity documents and bank details at Stripe. Boekkring stores only the last
  4 digits of the bank account and the account status.

### Hetzner

- The Hetzner account exists (confirmed by @ysohret, 2026-12-30).
- The DPA is accepted in the Hetzner customer account with a checkbox. No handwritten signature is
  needed. We must first fill in which types of data and which groups of people are concerned;
  `processing-register.md` has both.
- Hetzner says that data stays in the EU, including support, when the product location is in the EU.
- ADR-0002 plans a managed PostgreSQL for production but does not name its provider. If that is
  another company than Hetzner, it is a new processor. Add it here first, as a second `hosting` row.

### Sentry

- ADR-0002 chooses Sentry (story 1.9). The sources do not say whether an account exists.
- Sentry is a company in the United States. With the EU region, events are stored in Germany, but
  Sentry's documentation says that some data may be stored in the United States, such as details of
  integrations and what we share in support requests. Its DPA allows processing outside the EU under
  standard contractual clauses. The lawyer should check this transfer.
- Story 1.9 must remove personal data before an event is sent.

### Email and analytics

- Email: the choice is made in story 1.10. The provider needs an EU region and a DPA. Local
  development uses Mailpit, which sends nothing out.
- Analytics: the choice is open decision 35, with a cookie-free tool as the assumption. If the tool
  processes IP addresses, even briefly, a DPA is probably needed.

## Other outside parties

These parties are not processors for Boekkring as planned. They are listed so that nobody has to guess.

| Party | What they receive | Personal data? |
|---|---|---|
| ISBNdb, Google Books, Open Library | The ISBN or book title that a seller looks up (`flows.md` section 3) | None planned. The architecture shows no user data in these requests. Lookups must come from our server, not the browser, and must not contain a user id. A title is free text, so a seller could type something personal by mistake |
| Same sources, book covers | Nothing, if covers are copied to our own file storage as the architecture draft plans | If pages loaded a cover directly from Google or another source, that company would see each visitor's IP address. Covers must be served from our own storage |
| Carriers (PostNL, DHL, DPD) | Name and address from the seller, who ships the book. Boekkring only links to the tracking page | Yes, but through the seller, who arranges the shipping |
| Sellers | Name, delivery address and messages of their own buyers | Yes. A seller is responsible for its own use of this data. The seller terms (story 15.1) should say so |
| Belastingdienst | DAC7 reports, and tax records on request | Yes, under a legal duty |

## When to update this file

- An agreement is accepted: set the status to `concluded`, and fill in the date, the link and the
  role of the person who accepted it. Never write `concluded` without a confirmation by that person.
- A provider is chosen, replaced or added, or a provider changes its location.

## Sources checked on 2026-12-30

- Stripe DPA: https://stripe.com/legal/dpa
- Stripe Privacy Center (controller and processor roles): https://stripe.com/legal/privacy-center
- Hetzner, data protection and DPA: https://docs.hetzner.com/general/company-and-policy/data-protection-at-hetzner/
- Sentry DPA: https://sentry.io/legal/dpa/
- Sentry, data storage location: https://docs.sentry.io/organization/data-storage-location/
- Project sources: ADR-0002, `architecture-draft.md`, `flows.md`, `open-decisions.md`, stories 1.9, 1.10 and 15.9
