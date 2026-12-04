# The 20 checks

Commands assume the repo root as cwd, `$URL` as the live or local base URL and `rg` (ripgrep);
fall back to `grep -rn` if it is missing. Run any `npx` tool with `--help` first if a flag is in
doubt. Paths and route names differ per stack: treat the patterns as starting points.

## Inventory first

```bash
git rev-parse --short HEAD
# Pages and routes (SPA routers, file-based routes, server routes)
rg -n --glob '!node_modules' -e 'path:\s*["'"'"']/' -e 'createRoute|createFileRoute|@app\.(get|route)|router\.(get|post)' | head -100
ls -d app pages src/pages src/routes apps/*/src/pages apps/*/src/routes 2>/dev/null
# Footer / legal links
rg -n -i --glob '!node_modules' -e 'privacy|terms|refund|cookie|imprint|impressum|aviso legal|legal' -g '*.{tsx,jsx,vue,svelte,astro,html,md,mdx}' | head -60
# Forms and data fields
rg -n --glob '!node_modules' -e '<form|<input|type="email"|type="tel"|z\.object\(' | head -80
# Third-party code: manifests
cat package.json */package.json apps/*/package.json 2>/dev/null | rg -i -e 'posthog|segment|gtag|google-analytics|@vercel/analytics|hotjar|clarity|intercom|crisp|sentry|stripe|facebook|meta-pixel|tiktok|linkedin|yandex|metrika|amplitude|mixpanel|hubspot|recaptcha|hcaptcha|turnstile|fonts' 
cat pyproject.toml requirements*.txt 2>/dev/null | rg -i -e 'sentry|posthog|segment|stripe|analytics'
# Third-party code: hard-coded script/style hosts
rg -n -o --glob '!node_modules' -e 'https://[a-z0-9.-]+\.(com|io|net|ru|org|ai|app)' -g '*.{html,tsx,jsx,ts,js,astro,vue,css}' | sort -u | head -80
# Email sending
rg -n -l --glob '!node_modules' -e 'nodemailer|smtplib|sendgrid|postmark|resend|mailgun|ses|List-Unsubscribe'
```

**Live network inventory** (what actually loads, before and after consent): open `$URL` in the
`agent-browser` (or `mac-browser`) DevTools MCP in a fresh context, list network requests and
cookies **before clicking anything** in the banner, then again after "Reject" and after
"Accept". Record each third-party host. Without the MCP, Playwright does the same:
`page.on('request')` plus `context.cookies()` per state.

---

## A. Documents and consent

### 1. Privacy policy
- Evidence: a `/privacy` (or equivalent) page linked from the footer of every page and from
  every form that collects personal data; last-updated date; controller identity and contact.
- Check: `curl -s -o /dev/null -w '%{http_code}' $URL/privacy`; footer grep above; compare the
  policy's list of processors and data categories with the SDK inventory (item 8) and the form
  fields (item 6).
- Pass: reachable (200) from every page and at each collection point; names the controller,
  purposes, legal bases, processors/recipients, international transfers, retention, rights and
  how to exercise them, and every third party seen in the live network inventory. RU users:
  a separate personal-data processing policy published on the site (152-FZ Art. 18.1).
  Text is `needs lawyer` unless already reviewed.

### 2. Terms of service
- Evidence: `/terms` page, link at sign-up and checkout, acceptance record (timestamp + terms
  version) in the DB.
- Check: route and footer grep; sign-up form shows the link; `rg -n -i 'terms_?(version|accepted)|accepted_?terms'` in schema/migrations.
- Pass: reachable, versioned, linked at the point of agreement, acceptance stored with version
  and time. Text `needs lawyer`.

### 3. Refund policy
- Evidence: a refund / cancellation page, linked from pricing and checkout; consumer withdrawal
  flow if selling to EU/UK consumers.
- Check: route grep for `refund|cancel|withdraw|desist`; read the checkout flow.
- Pass: states the refund terms and how to request one; for EU consumers states the 14-day
  withdrawal right or, for digital content/services started early, collects the express consent
  and acknowledgement and sends confirmation (see jurisdictions: EU consumer). From 19 June 2026
  EU online contracts also need a visible "withdraw from contract here" function.

### 4. Cookie policy
- Evidence: a cookie page (or privacy section) listing each cookie/storage key, its purpose,
  provider, duration and category (necessary / analytics / marketing).
- Check: compare the list with the cookies and `localStorage` keys recorded in the live
  inventory (all three consent states).
- Pass: every cookie and storage key observed is listed; nothing listed as "necessary" is
  actually analytics or marketing.

### 5. Cookie consent banner
- Evidence: banner component, consent state storage, conditional loading of non-essential SDKs.
- Check: live inventory before any click must show **no** non-essential cookies or requests to
  analytics/ads hosts; after "Reject" the same; after "Accept" they may load. Check "Reject" is
  as easy as "Accept" (same layer, same prominence), consent can be changed later (footer
  "Cookie settings" link), and the choice is remembered.
- Pass: no non-essential storage or tracker requests before consent (EU/UK ePrivacy/PECR);
  equal-weight reject; withdraw as easy as giving. If the only cookies are strictly necessary,
  `n/a` for the banner with that evidence.

### 6. Form consents
- Evidence: each form that collects personal data (sign-up, contact, newsletter, waitlist,
  checkout, booking).
- Check: for each form, list fields, the privacy link next to it, and any consent checkbox.
  `rg -n -e 'defaultChecked|checked=\{true\}|checked="checked"|checked: true'` near consent
  inputs; check the DB stores consent with time, text version and source.
- Rule for every project: every consent checkbox (terms, privacy or
  personal data, marketing, any other) starts unticked; a pre-ticked consent box is a `fail`.
- Pass: privacy link at the form; marketing consent is a separate, unticked, optional checkbox
  (not bundled with terms, not required to use the service); consent record stored. RU: consent
  to processing obtained as a separate document/checkbox, not buried in terms (`needs lawyer`).

## B. Data and honesty

### 7. No unnecessary data
- Evidence: form fields, DB schema columns holding personal data, analytics event properties,
  logs.
- Check: for each personal-data field write the purpose; flag fields with none (birth date,
  phone, address, gender "for later"); `rg -n -i 'email|phone|name|address|ip' ` in analytics
  calls and log statements.
- Pass: every collected field has a stated purpose used by the product; analytics and logs carry
  ids, not emails or free text; retention defined for each store.

### 8. Audit third-party SDKs
- Evidence: the manifest and live network inventories above.
- Check: for each third party record: what it receives, where it is hosted (EU/US/RU), whether a
  DPA exists, whether it is listed in the privacy and cookie policies, whether it waits for
  consent, and its licence. `pnpm licenses list` / `npx license-checker --summary` /
  `pip-licenses` for packages.
- Pass: every third party is needed, listed, consent-gated if non-essential, and covered by a
  DPA or terms the owner has accepted. Unknown hosts in the network log are `fail` until
  identified.

### 9. No dark patterns
- Evidence: sign-up, checkout, upgrade, cancellation and consent screens (screenshots).
- Check: walk the flows. Look for: pre-ticked boxes, confirmshaming copy ("No, I don't want to
  save money"), cancellation harder than sign-up (sign-up online but cancel only by email or
  call), hidden reject option, fake countdowns or "only 2 left" without data, nagging repeat
  prompts, disguised ads.
- Pass: none of the above; cancelling takes no more steps than subscribing.

### 10. No hidden fees
- Evidence: pricing page, checkout, invoice/receipt templates, terms.
- Check: compare the price shown first with the total charged (taxes, setup, payment, currency
  conversion, per-seat or overage fees); check auto-renewal and trial-to-paid disclosure before
  payment; `rg -n -i 'fee|surcharge|setup|overage|auto-?renew'`.
- Pass: total price (or how it is calculated) shown before commitment; renewal terms, period and
  price stated next to the pay button; no add-on pre-selected.

### 11. No fake reviews
- Evidence: testimonials, ratings, logos, "trusted by", case studies, review widgets.
- Check: `rg -n -i 'testimonial|review|rating|stars|trusted by|customers'` in site content; ask
  the owner for the source of each item.
- Pass: each testimonial/logo is real, attributable and permitted (written consent or public
  review); incentivised reviews disclosed; no invented customers or placeholder quotes left in
  production; review display does not hide negatives.

### 12. No unsupported claims
- Evidence: marketing copy, meta descriptions, ads, emails.
- Check: `rg -n -i -e '#1|number one|best|leading|guarantee|certified|compliant|GDPR-compliant|ISO|SOC ?2|HIPAA|[0-9]+ ?%|[0-9]+x faster|AI-powered|secure'`
  across site content; for each hit ask for the evidence (benchmark, certificate, study).
- Pass: every factual, comparative or certification claim has evidence on file; no "compliant"
  or "certified" without the certificate; environmental claims avoided unless substantiated.

## C. Accessibility

Tools: run against each key page (home, pricing, sign-up, checkout, app shell).
`npx pa11y --runner axe $URL/page`, `npx @axe-core/cli $URL/page`, or Lighthouse's
accessibility category; in Playwright projects `@axe-core/playwright` in e2e. Automated tools
miss many issues, so items 13-15 also need the manual checks below.

### 13. Alt text
- Check: axe rules `image-alt`, `input-image-alt`, `svg-img-alt`;
  `rg -n -e '<img(?![^>]*\balt=)' --pcre2` in templates.
- Pass: every informative image has meaningful alt; decorative images have `alt=""`; icon-only
  buttons have an accessible name.

### 14. Color contrast
- Check: axe `color-contrast` in light and dark themes; spot-check states (hover, disabled,
  placeholder, focus ring) by hand.
- Pass: WCAG 2.2 AA: text at least 4.5:1, large text at least 3:1; UI component and focus
  indicators at least 3:1 (SC 1.4.11).

### 15. Keyboard navigation
- Check by hand: Tab through each key page and flow, including the cookie banner, menus,
  dialogs and checkout. Focus is visible, order is logical, no trap, Escape closes dialogs, a
  skip link exists on long pages, every action works without a mouse.
- Pass: whole sign-up and checkout completed by keyboard alone. EU: the European Accessibility
  Act applies to e-commerce services (not microenterprises) from 28 June 2025.

## D. Business and operations

### 16. Business details
- Evidence: footer, imprint/"legal notice" page, terms, invoices, emails.
- Check: grep for the legal entity name, registration number, VAT/tax id, geographic address and
  contact email.
- Pass: legal name, geographic address, contact email, company register and number, VAT id where
  applicable, shown on the site (EU e-Commerce Directive Art. 5; Spain LSSI Art. 10) and in
  marketing email (CAN-SPAM postal address). RU: operator name and address in the
  personal-data policy; ads carry advertiser details (38-FZ).

### 17. Age consent for kids' data
- Evidence: terms age clause, sign-up age gate or date-of-birth field, product audience.
- Check: does the product target or attract children (games, education, social)? Is age asked
  neutrally (no pre-filled adult default)? What happens under the threshold?
- Pass: either clearly adult/B2B with an age clause in terms (`n/a` for gating), or an age gate
  at the jurisdiction's threshold (EU 16 or the member state's lower age, minimum 13; UK 13; US
  COPPA under 13; CCPA sale/share opt-in under 16) with parental-consent flow. Anything
  child-directed is `needs lawyer`.

### 18. Unsubscribe link
- Evidence: email templates, sending code, the raw headers of a real marketing email.
- Check: send a test campaign to Mailpit/test inbox and read the raw source:
  `rg -n -i 'List-Unsubscribe'` in sending code; in the raw message expect
  `List-Unsubscribe: <https://...>, <mailto:...>` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`.
  Test the one-click endpoint: `curl -s -o /dev/null -w '%{http_code}' -X POST -d 'List-Unsubscribe=One-Click' '<https-url-from-header>'`
  (expect 2xx, no login, no confirmation page needed) and check the address is suppressed
  afterwards. Check a visible unsubscribe link in the body and the postal address.
- Pass: every marketing email has a visible unsubscribe link and the two headers (required by
  Gmail for bulk senders, about 5,000 messages a day; good practice for everyone); opt-out processed without login, honoured
  within 10 business days at most (CAN-SPAM; aim for immediate); transactional mail does not
  carry marketing.

### 19. Licensed fonts and images
- Evidence: font files and `@font-face`/Google Fonts links, image and icon sources, stock photos,
  AI-generated media.
- Check: `rg -n -e '@font-face|fonts.googleapis|fonts.gstatic|typekit' `; list `*.woff2|*.ttf|*.otf`;
  for each font record its licence (OFL, commercial licence covering web embedding and the
  traffic level); for images the source and licence or the generation tool's terms. Note:
  loading Google Fonts from Google's CDN sends visitor IPs to Google (EU risk); self-host instead.
- Pass: every font and image has a recorded licence that covers this use; no "free for personal
  use" fonts; no images copied from search results; attribution present where the licence
  requires it.

### 20. Data deletion option
- Evidence: account settings "delete account", a privacy request route or email, the deletion
  job, backups and third-party deletion.
- Check: find the UI and API (`rg -n -i 'delete.?account|erase|deletion|privacy.?request|gdpr'`);
  run it on a test account and query the DB afterwards; check processors (analytics, CRM, email
  tool) get a deletion call or have retention limits.
- Pass: a user can request deletion without contacting support by phone; the request is
  answered within one month (GDPR Art. 12(3); extendable by two months when complex) and
  carried out in processors too; backups age out on a stated
  schedule; an export option exists (access/portability).
