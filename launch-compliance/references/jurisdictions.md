# Jurisdiction notes

Not legal advice: pointers to the rule an item is measured against, so a finding can cite it.
A lawyer reviews texts and borderline judgements. Each fact below was read in the linked primary
source on 2026-11-10 and cross-checked by two other model families (see "Verification" at the end).
Law moves: re-open the link before relying on a date or threshold in a launch decision.

Apply a section when the product has users there or targets them; several usually apply at once.

## EU: GDPR + ePrivacy

- **Cookies and similar storage** need prior consent unless strictly necessary for the service
  the user asked for (ePrivacy Directive 2002/58 Art. 5(3), as amended 2009).
  [EUR-Lex consolidated](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02002L0058-20091219)
  National transpositions differ in detail; the banner rules in checklist item 5 follow the
  common EU reading.
- **Consent** is unambiguous and active: silence, pre-ticked boxes or inactivity are not consent;
  withdrawing must be as easy as giving (GDPR Recital 32, Art. 7(3)).
  [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)
- **Children**: consent-based processing for information society services offered directly to a
  child needs parental consent below 16; a member state may set a lower age, not below 13
  (GDPR Art. 8(1)). Check the member state's age for each target country.
- **Data subject requests** (access, erasure, portability...) are answered within one month,
  extendable by two months (GDPR Art. 12(3)).

## UK: UK GDPR + PECR

- **Children**: the UK GDPR age is 13 (UK GDPR Art. 8(1)).
  [legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/article/8)
- **Cookies**: PECR reg. 6 requires consent for non-essential storage, as in the EU. The Data
  (Use and Access) Act 2025 adds exemptions (e.g. some analytics); read the current ICO cookie
  guidance before relying on one. Not verified here (ICO site blocked automated reading).

## US: CCPA/CPRA (California), COPPA, CAN-SPAM

- **CCPA/CPRA**: selling or sharing personal information of a consumer known to be under 16 needs
  opt-in; under 13 the opt-in must come from a parent or guardian. Businesses that sell or share
  need a "Do Not Sell or Share My Personal Information" link and a notice at collection.
  Applicability thresholds (revenue, volume) apply: check before assuming it covers the product.
  [California AG, CCPA](https://oag.ca.gov/privacy/ccpa)
- **COPPA** (16 CFR Part 312): applies to services directed to children under 13 or with actual
  knowledge of collecting from them; verifiable parental consent before collection. The 2025
  amendments (published 22 April 2025) have a general compliance date one year after publication,
  i.e. 22 April 2026, and add separate consent for disclosure to third parties such as targeted
  advertising. [eCFR](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312),
  [Federal Register 2025](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)
- **CAN-SPAM** (commercial email): clear opt-out mechanism; physical postal address; the opt-out
  must keep working at least 30 days after sending; honour opt-outs within 10 business days;
  no fee or extra personal data to opt out.
  [FTC compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- **Mailbox-provider rule (not law)**: Gmail requires one-click unsubscribe for marketing and
  subscribed messages from bulk senders (about 5,000 messages a day to personal Gmail accounts), via `List-Unsubscribe-Post:
  List-Unsubscribe=One-Click` plus a `List-Unsubscribe` header with an HTTPS URL (RFC 8058), and a visible
  unsubscribe link in the body.
  [Gmail sender guidelines](https://support.google.com/a/answer/81126)
- **Reviews**: the FTC rule on consumer reviews and testimonials (16 CFR Part 465) bans fake
  reviews and testimonials. [FTC](https://www.ftc.gov/legal-library/browse/federal-register-notices/16-cfr-part-465-trade-regulation-rule-use-consumer-reviews-testimonials-final-rule)

## Russia: 152-FZ (personal data), 38-FZ (advertising)

- **Localisation** (152-FZ Art. 18(5)): when collecting RU citizens' personal data (including
  online), recording, systematisation, accumulation, storage, update and retrieval using
  databases outside Russia is not allowed, except Art. 6(1) points 2, 3, 4 and 8 (text as amended by 23-FZ of 28.02.2025). Collect RU users' data into a primary
  database in Russia. [Art. 18](https://www.consultant.ru/document/cons_doc_LAW_61801/cbf4e15b7c330f9372e876cdf2bc928bad7950ef)
- **Notification** (Art. 22(1)): the operator notifies Roskomnadzor before starting processing,
  except the cases in Art. 22(2), which 266-FZ (2022) narrowed to few cases (mainly non-automated
  processing): assume a commercial product must notify. [Art. 22](https://www.consultant.ru/document/cons_doc_LAW_61801/d996966e22e1320c9de1ab82d9f6be12c3d9d765)
- **Policy** (Art. 18.1(2)): an operator collecting data online publishes its personal-data
  processing policy and information on the protection measures it applies on the site pages
  where data is collected.
  [Art. 18.1](https://www.consultant.ru/document/cons_doc_LAW_61801/eeeebe22bf738fd65bb66b95cc278911ae2525ee)
- **Consent** text and form: `needs lawyer`. Consent rules were amended in 2025 (156-FZ of
  24.06.2025 is in the law's amendment list); the details were not verified here.
- **Advertising** (38-FZ Art. 18.1): internet ads carry the label "реклама" and the advertiser or a
  link to advertiser information (part 16); they get an identifier (erid) from an advertising data
  operator and are reported to Roskomnadzor. Applies to banners, paid posts, influencer
  placements and ad emails aimed at users in Russia.
  [Art. 18.1](https://www.consultant.ru/document/cons_doc_LAW_58968/2c4537e4796f6ff8b2736ed1b0d4fef08e14458e)

## EU and Spain: consumer contracts (refunds, withdrawal, reviews, business details)

- **Withdrawal**: 14 days for distance contracts (Consumer Rights Directive 2011/83 Art. 9).
  Digital content not on a tangible medium: the right ends once performance has begun and, if
  the consumer must pay, only if they gave prior express consent, acknowledged losing the right,
  and got confirmation (Art. 16(m) as amended by 2019/2161); paid services similarly need express consent and
  acknowledgement (Art. 16(a)). Without these, the consumer may withdraw and owe nothing for
  digital content. [CRD consolidated](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02011L0083-20220528)
- **Withdrawal button**: Directive 2023/2673 adds Art. 11a: contracts concluded through an online
  interface need a prominent, continuously available withdrawal function labelled "withdraw from
  contract here" (or equivalent); member states apply it from 19 June 2026.
  [Directive 2023/2673](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023L2673)
- **Spain**: TRLGDCU (RDL 1/2007) Art. 71: minimum 14 calendar days to withdraw.
  [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-2007-20555)
- **Business details**: name, geographic address, email and register/VAT details easily and
  permanently accessible (e-Commerce Directive 2000/31 Art. 5; Spain LSSI Art. 10).
  [Directive 2000/31](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32000L0031),
  [LSSI](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758)
- **Reviews**: the 2019/2161 "Omnibus" amendments to the Unfair Commercial Practices Directive ban
  submitting or commissioning fake reviews and claiming reviews come from real users without
  reasonable and proportionate checks.
  [Directive 2019/2161](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L2161)

## Accessibility (EU + WCAG)

- **European Accessibility Act** (Directive 2019/882): member states apply it from 28 June 2025;
  covers e-commerce services; microenterprises providing services are exempt.
  [Directive 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng)
- **WCAG 2.2 AA**: text contrast 4.5:1, large text 3:1 (SC 1.4.3); UI components and graphics
  3:1 (SC 1.4.11). [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## Verification

Checked 2026-11-10. Method: each fact read in the linked primary source (EUR-Lex,
legislation.gov.uk, eCFR / Federal Register, California AG, FTC, Gmail help, ConsultantPlus
article pages, BOE, W3C); then an independent check by Gemini (3.8 Flash High) and
GPT (6.1) on 15 claims, both with web access. Both independent families confirmed
all 15; GPT flagged missing qualifications on the GDPR child age, Gmail bulk-sender scope, 152-FZ
localisation exceptions and CRD Art. 16(m), which are now in the text above.

Primary-source confirmed: GDPR Art. 8, 7(3), 12(3), Recital 32; UK GDPR Art. 8; ePrivacy Art.
5(3); COPPA under-13 and 22 April 2026 compliance date; CCPA under-16 opt-in; CAN-SPAM 10 business
days, 30 days, postal address; Gmail one-click headers; 152-FZ Art. 18(5), 18.1(2), 22(1); 38-FZ
Art. 18.1(16) and reporting; CRD Art. 9 and 16(m); Directive 2023/2673 Art. 11a and 19 June 2026;
TRLGDCU Art. 71; e-Commerce Directive Art. 5; LSSI Art. 10; Omnibus fake-review recitals; EAA 28
June 2025; WCAG 2.2 SC 1.4.3 and 1.4.11.

Cross-model only (not read in the primary source here): EAA microenterprise exemption (Art. 4(5));
38-FZ erid identifier (part 17); 266-FZ narrowing of notification exceptions; Annex I points
23b/23c wording.

Not verified: UK PECR and Data (Use and Access) Act 2025 cookie exemptions (ICO site blocked
automated reading); 156-FZ consent changes; FTC Part 465 details beyond its existence; CCPA
applicability thresholds. The FTC URLs answer 404 to plain curl (bot filter) but load in a
browser reader.
