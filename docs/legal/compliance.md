# Compliance register (Netherlands / EU)

**Status: draft prepared by the development team, not legal advice.** A Dutch lawyer
(consumer, platform and privacy law) and an accountant (VAT, DAC7) must review this
register and the texts it points to before launch (story 16.1). Last reviewed: — .

Boekkring is an **online marketplace**: consumers buy from third-party businesses (only
businesses can sell, brief answer 1). Boekkring owns the payment flow (Stripe Connect,
chosen by the PO on 14 December; sellers onboard through Stripe's embedded onboarding) and pays sellers out after a hold.

## Company size matters

Several duties have exemptions for **micro and small enterprises** (fewer than 50
employees and ≤ €10 million turnover/balance sheet; micro: < 10 people and ≤ €2 million).
Boekkring will start small. **Decision taken here: build the exempted duties anyway where they
are cheap**, because exemptions end once Boekkring grows and retrofitting is expensive.
Marked "good practice while small" below.

## Register

| # | Law | What it requires from Boekkring | Applies at launch? | Stories |
|---|---|---|---|---|
| 1 | **Consumer rights** (Directive 2011/83/EU; Dutch Civil Code Book 6 and 7) | Pre-contract information; 14-day right of withdrawal with model form; refund within 14 days incl. standard shipping; goods must match the description (conformity) | Yes (sellers are traders, buyers consumers) | 16.3, 16.5, 12.x, 15.1 |
| 2 | **Omnibus Directive** (2019/2161) — marketplace transparency | Show whether the seller is a trader; how responsibility is split between marketplace and seller; main ranking parameters and their relative importance; disclose paid ranking; verified-review disclosure; lowest prior 30-day price for discounts | Yes | 16.2, 16.3, 16.4, 16.6, 9.13, 17.6 |
| 3 | **Digital Services Act** (2022/2065) — all hosting services | Terms incl. content moderation (Art. 14); contact points for authorities and users (Art. 11–12); notice-and-action for illegal content (Art. 16); statement of reasons for every restriction (Art. 17); report suspected serious crimes (Art. 18); yearly transparency report (Art. 15, light for small) | Yes, regardless of size | 16.7, 16.8, 16.10, 16.11, 15.1 |
| 4 | **DSA** — online platforms and marketplaces (Art. 20–32) | Internal complaint handling, trader traceability (KYBC, Art. 30), compliance by design (Art. 31), right to information (Art. 32) | **Exempt while micro/small**; good practice while small | 16.9, 16.12, 5.6, 5.8 |
| 5 | **P2B Regulation** (2019/1150) — towards sellers | Plain-language seller terms; ≥ 15 days' notice of changes; statement of reasons before restriction/suspension, ≥ 30 days before termination; ranking parameters in terms; internal complaint handling and mediators (Art. 11–12 exempt while small) | Yes (Art. 11–12: good practice while small). Note: an EU proposal may fold P2B into the DSA — lawyer to confirm status | 16.4, 16.8, 16.9, 16.11 |
| 6 | **DAC7** (Directive 2021/514; Dutch implementation) | Collect and verify seller data; report reportable sellers (≥ 30 sales or > €2,000 per year for goods) to the Belastingdienst by **31 January**; give each seller a copy first | Yes, from the first year with reportable sellers | 5.7, 5.8, 14.19 (raised from S to M) |
| 7 | **VAT** (Wet OB) | Sellers (EU-established, goods shipped within the EU) are responsible for VAT on their sales — the marketplace "deemed supplier" rule does not apply to them; books 9%; margin scheme invoices show no VAT; Boekkring charges 21% VAT on its commission | Yes | 16.14, 10.16, 13.x |
| 8 | **GDPR (AVG)** + Dutch implementation | Lawful bases, privacy statement, register of processing, processor agreements, DPIA screening, data-subject rights (access, export, deletion), retention limits, breach notification to the AP within 72 h. Documents: [processing register](processing-register.md), [processors](processors.md), [DPIA screening](dpia-screening.md) | Yes | 3.12, 3.13, 14.18, 16.15, 16.16, 16.17, 15.1 |
| 9 | **Cookie rules** (Telecommunicatiewet art. 11.7a) | Consent before non-essential cookies; no cookie walls; analytical cookies with little privacy impact and functional cookies need no consent | Yes | 15.2, 15.9 |
| 10 | **Email marketing** (Telecommunicatiewet spam rules) | Opt-in for marketing email; unsubscribe in every message | Yes | 16.19, 3.11 |
| 11 | **European Accessibility Act** (Dutch Implementing Act, from 28 June 2025) | E-commerce services must be accessible (WCAG-based), with an accessibility statement; enforced by the ACM | **Micro-enterprises are exempt** for services; good practice from day one (WCAG 2.2 AA) | 15.5, 16.18, docs/ux/responsive.md |
| 12 | **General Product Safety Regulation** (2023/988) — online marketplaces, incl. second-hand goods | Single contact point for authorities; registration in the Safety Gate portal; act on authority orders and recalls; interface lets sellers give required product information | Yes (books are low-risk but in scope) | 16.13 |
| 13 | **Geo-blocking Regulation** (2018/302) | No unjustified blocking or redirecting of EU visitors; may limit delivery to NL but must let EU customers buy with NL delivery | Yes | 16.20 |
| 14 | **E-commerce information duties** | Boekkring's own company details (name, address, KVK, BTW, email) easily accessible | Yes | 16.10 |
| 15 | **Payments** (PSD2, AML) | Strong customer authentication, seller identity checks (KYC) | Handled by the payment provider; Boekkring stores no card data | 5.9, 10.9–10.11 |
| 16 | **Fiscal record keeping** | Keep financial records 7 years | Yes | 16.16 |

**Not needed any more:** a link to the EU Online Dispute Resolution (ODR) platform — the
platform closed on 20 July 2025 and the link duty ended (story 16.10 checks it is absent).

## Open legal questions (for the lawyer / accountant)

1. Exact pre-contract and withdrawal texts; whether sellers may charge return shipping (brief decision #14).
2. Who issues the buyer invoice (seller, or Boekkring on the seller's behalf) and the margin-scheme wording (decision #36).
3. DAC7 field list, TIN verification and report format (decision #20).
4. Content moderation policy and statement-of-reasons templates.
5. Whether to join a Dutch dispute committee (e.g. a sector Geschillencommissie) voluntarily.
6. Current status of the P2B / DSA consolidation proposal.
7. Retention periods per data type for the GDPR register.

## Sources

- DSA small-enterprise exemptions and marketplace duties: Commission and national regulator pages (e.g. CCPC Ireland, AKOS Slovenia), Taylor Wessing and Allen & Overy overviews.
- Omnibus marketplace duties: iubenda, Altius, EU Parliament summary.
- P2B: EUR-Lex summary, Bundesnetzagentur, CEDR guide (small-enterprise exemption for Art. 11–12).
- DAC7: belastingdienst.nl (platform operators), Deloitte NL, Houthoff.
- EAA: acm.nl, business.gov.nl.
- GPSR: European Commission GPSR guidelines (C/2025/6233), Osborne Clarke, Eurofins.
- ODR closure: Regulation (EU) 2024/3228, CMS.
- Cookies: rijksoverheid.nl, ondernemersplein.overheid.nl.
- VAT deemed supplier: bol partner platform, KVK.
