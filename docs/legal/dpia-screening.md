# DPIA screening

**Status: draft prepared by the development team, not legal advice.** A Dutch lawyer must
review it before launch (story 16.1).

A data protection impact assessment (DPIA) is a deeper study of the risks for people. It is required
when processing is likely to bring a high risk (GDPR Art. 35). This screening checks the planned
features against the three cases in GDPR Art. 35(3) and the 17 types on the list of the Dutch
regulator, the Autoriteit Persoonsgegevens (AP). The data itself is described in
[processing-register.md](processing-register.md).

"Yes" means that a planned feature falls under the type, or probably does. "Large scale" has no fixed
number in the law, and the number of sellers and buyers at launch is not decided (open decision 39).

## Article 35(3) cases

| Case | Answer | Reason |
|---|---|---|
| Systematic and extensive evaluation of personal aspects based on automated processing, including profiling, with decisions producing legal or similarly significant effects | no | No planned feature scores people and then decides about them automatically. Staff approve shops, suspend accounts and decide disputes. A held message is reviewed by staff. Payouts can pause automatically, but because of a missing form, an open dispute or a review, not because of a personal evaluation |
| Large-scale processing of special categories of personal data or personal data relating to criminal convictions and offences | no | Boekkring does not ask for this data. Close call: likes, orders and messages about books can hint at health, religion, politics or sexuality. Boekkring does not derive such things and must not start doing so. The lawyer should confirm this answer |
| Large-scale systematic monitoring of a publicly accessible area | no | This is about places open to the public. Boekkring has no cameras or sensors. The phone camera is only used to scan a barcode |

## AP list

The titles are the exact Dutch titles of the AP list.

| AP type | Answer | Reason |
|---|---|---|
| Heimelijk onderzoek | no | No secret investigations. The message filter is not secret: the sender sees why a message is held, and the privacy statement must explain it |
| Zwarte lijsten | no | Suspended users and shops are recorded for Boekkring only and are not shared with other companies |
| Fraudebestrijding | no | Close call. Boekkring plans no separate fraud monitoring. Stripe checks payments and sellers as a controller of its own. The message filter also protects against scams; it is counted under Communicatiegegevens |
| Creditscores | no | Nobody's creditworthiness is estimated |
| Financiële situatie | no | Close call. Boekkring counts sales and revenue of every seller per year for DAC7 and keeps ledgers and payouts. For a sole trader this shows a part of their income. It covers only sales on Boekkring and serves legal duties and payouts. The answer can change when the number of sellers grows |
| Genetische persoonsgegevens | no | Not processed |
| Gezondheidsgegevens | no | Not asked for. A buyer could mention health in a message, but that is not large-scale processing of health data |
| Samenwerkingsverbanden | no | No partnership with public bodies that exchanges sensitive data. The DAC7 report is a legal duty towards the tax authority |
| Cameratoezicht | no | No cameras |
| Flexibel cameratoezicht | no | No cameras |
| Controle werknemers | no | Close call. All admin actions and views of contact details are logged by name. The purpose is accountability, not measuring staff, and the team is small. Staff must be told about the logs. Using them to judge performance would change this answer |
| Locatiegegevens | no | Boekkring stores delivery addresses and tracking codes, but does not follow where people are |
| Communicatiegegevens | yes | Every message between buyers and sellers will be checked automatically for phone numbers, email addresses, IBANs and payment links, and can be held for staff review (story 12.13, key `12-13-contact-detail-filter`, open decision 57). That is systematic monitoring of communication. The exception for network security does not seem to fit, because the goal is to prevent scams and payment outside the platform. The same filter also checks listing descriptions (story 6.14). Those are public texts of sellers, not private communication, so they weigh less and would probably not lead to this answer on their own |
| Internet of things | no | No connected devices |
| Profilering | no | Close call. At launch the Recommended list is picked by staff, and likes are only counted. In phase 2, story 7.17 will recommend books based on a user's likes. That is a simple use of interests, but it needs a new screening first |
| Observatie en beïnvloeding van gedrag | no | No behavioural advertising. Page views are counted per listing per day without storing who looked. Analytics must work without personal data (story 15.9). Phase 2 recommendations need a new screening |
| Biometrische gegevens | no | Boekkring processes none. With security keys or passkeys, a fingerprint or face scan stays on the user's device. If Stripe uses such data in its identity check, it does so outside Boekkring's systems |

## Conclusion

Conclusion: A full DPIA is needed before the message filter (story 12.13, key 12-13-contact-detail-filter) goes live, because automatic checks of all buyer and seller messages probably fall under the AP type Communicatiegegevens. The same filter also checks listing descriptions; that is less sensitive, because the text is meant to be public, but the DPIA should cover it too.
Date: 2026-12-30
Review triggers: any new or changed feature that scores, ranks, tracks or recommends to people; story 7.17 (recommendations from likes); a change to the message filter or its review; choice of the email or analytics provider; a new processor or data outside the EU; start of selling in Belgium; strong growth in sellers or buyers; a data breach; a change of the AP list or the law; at the latest one year after the date above.

How sure we are:

- **The "yes" is a judgement.** One can argue that the AP type is meant for telecom data, or that the
  scale at launch is small. But the AP text also covers systematic monitoring without large scale,
  and the filter reads private messages. We therefore chose the careful answer. The lawyer decides.
- **The rest of the platform** does not seem to need a DPIA at launch. Several answers are close calls.
  We advise to cover the seller financial data, the TIN that may be a BSN, the staff logs and the
  hints in likes and orders in the same DPIA. That costs little extra.
- **Story 16.22 is proposed for the DPIA itself** (issue #70). It must be finished before the message
  filter (story 12.13, key `12-13-contact-detail-filter`) goes live. The PO still has to approve it.

Public reviews were also considered. They can affect a sole trader's reputation, but only buyers with a
completed order can write one, people write them and not an algorithm, and rule-breaking reviews can be
removed. No AP type fits them.

## Sources checked on 2026-12-30

- AP list of processing that requires a DPIA, Staatscourant 2019, nr. 64418: https://www.autoriteitpersoonsgegevens.nl/uploads/imported/stcrt-2019-64418.pdf
- GDPR Art. 35: https://gdpr-info.eu/art-35-gdpr/ (unofficial copy of the regulation text)
- Project sources: `epics.md`, `open-decisions.md`, `data-model.md`, `algorithms.md`, `flows.md`, ADR-0002
