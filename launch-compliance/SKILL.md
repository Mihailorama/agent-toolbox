---
name: launch-compliance
description: Legal and compliance launch audit for any product repo or site - 20 checks (privacy policy, terms, refund and cookie policies, consent banner, form consents, data minimisation, third-party SDK inventory, dark patterns, hidden fees, fake reviews, unsupported claims, alt text, contrast, keyboard access, business details, children's age consent, unsubscribe link and headers, font and image licences, data deletion) with evidence, pass/fail and tracker-routed fixes. Use it before any launch, a new public page, a sign-up or billing change, an email campaign, or adding a third-party SDK or tracker, and whenever someone asks "проверь на юр риски", "compliance check", "legal check", "GDPR check", "чтобы не засудили", "can we launch", or "are we compliant", even if they only mention one item such as cookies or unsubscribe.
---

# Launch compliance

Every product passes the same 20-item legal and compliance checklist before it launches or
changes a public surface.

**Not legal advice.** This is an engineering checklist that finds missing or broken evidence.
Policy and terms texts, and anything marked `needs lawyer`, go to a background legal review
(below); it does not block the launch. Never write "compliant" in a report; write "no gaps found by the checklist".

## When to run

- Before a launch, a new public page or domain, a sign-up or onboarding change, a pricing,
  checkout, refund or subscription change, an email or newsletter campaign, or adding a
  third-party SDK, pixel, chat widget, font or analytics tool.
- On request: "проверь на юр риски", "compliance check", "чтобы не засудили", "можно запускать?".
- Scope a partial run to the items the change touches (for example, an email campaign: items
  1, 6, 16, 18; a new SDK: 4, 5, 8; a pricing change: 2, 3, 10, 11, 12) and say which items
  were skipped and why.

## Shortcut for projects with their own legal gate

If the project already has an automated legal check (a script or CI step that verifies footer
links, consent defaults, cookie writes), run it first and then audit only what it cannot see:
real policy texts, real business details, the live deployment (banner behaviour, network
requests, headers) and product-specific claims.

## Procedure

1. **Scope and context.** Record: repo path and commit, live/staging URL (if any), who the users
   are (B2C/B2B, children possible?), where they are (EU, UK, US/California, RU, Spain), what is
   sold and how (one-off, subscription, free), whether marketing email is sent. These decide
   which jurisdiction rows apply (`references/jurisdictions.md`).
2. **Inventory.** Run the inventory commands in `references/checklist.md` ("Inventory first"):
   routes and pages, footer links, forms, cookies and storage writes, third-party domains in
   the code and in live network requests, email sending code, fonts and images.
3. **Check each item.** Work through the 20 items in `references/checklist.md`. For each one
   collect concrete evidence (file:line, URL, header line, screenshot path in the scratchpad,
   command output) and assign a status:
   - `pass` - evidence meets the pass criteria;
   - `fail` - evidence missing or contradicts the criteria;
   - `partial` - present but incomplete (e.g. policy exists but omits an SDK in use);
   - `n/a` - the trigger does not apply (state why, e.g. "no children's data: B2B, 18+ in terms");
   - `needs lawyer` - code side is fine but the text or a legal judgement must be reviewed.
   Prefer the live site over the code when both exist: the banner, the network requests and
   the email headers are what regulators and users see.
4. **Jurisdictions.** Apply only the rows that match step 1. Quote the specific rule in the
   evidence column (e.g. "GDPR Art. 8: EU child age 16 unless member state lower").
5. **Report** (format below), then **route fixes** to the tracker.

## Report format

Lead with one line: `N pass / N fail / N partial / N n/a / N needs lawyer`, the commit and the
URL audited, and the date. Then the table:

| # | Item | Status | Evidence | Fix | Owner |
|---|------|--------|----------|-----|-------|
| 1 | Privacy policy | partial | `/privacy` 200; omits PostHog (seen in network log) | Add PostHog to processors list | Anna |

Rules: one row per item, all 20 rows always present; evidence is checkable by someone else
(path, URL, command); a fix is one concrete task, not advice; owner is a person, not "team".
Below the table, list what could not be checked (no live URL, no email sample, login wall) and
what that means for the launch.

Where the report goes: the final reply, plus a dated file in the repo's own docs if the project
keeps audit records there (never a new top-level file in a repo that does not).

## Routing fixes

- Put one actionable item per fix into the project's tracker (issue tracker, `TODO.md` or
  `BACKLOG.md`): what, why, affected file or URL, proposed fix. Search for an existing item first,
  do not duplicate.
- Legal review runs in the background and does not block a deploy or launch. File `fail`,
  `partial` and `needs lawyer` items as one separate legal-review task. A subagent briefed as a
  privacy lawyer for the relevant jurisdictions can read the pages and code, cite primary sources
  and propose fixes; a human lawyer decides on anything that matters.
- Do not close tracker items yourself; the owner of the fix does.

## Boundaries

- Do not edit published legal texts or send anything to regulators, users or lawyers yourself.
- Do not sign up for or configure third-party consent or compliance services; recommend.
- Legal facts in `references/jurisdictions.md` were checked on 2026-11-10. If an audit depends
  on a date or threshold that may have moved, re-check the linked primary source, and cross-check
  any new internet-sourced claim with a second model before presenting it.
