# Brief: track every visit to /try, not just sign-ups

**From:** Paul, MeasureFlow · 19 Dec 2026 ("we need tracking or we are flying blind")
**For:** the MeasureFlow CRM chat (`Polishedtrader/measureflow-crm`). Paste this in, together with the 19 Dec prefill brief.

## The gap

Right now the CRM only knows about someone once they've confirmed their mobile. Anyone who clicks an ad or email, looks at the form and leaves is invisible.

From our follow-up emails that's a big loss: each email link carries `utm_content=<business>`, so we know which business clicked, even if they never fill the form in.

## What to build

1. **Log every visit to `/try`** on the server, before the form shows. Record:
   - date and time
   - every `utm_*` value
   - `business` and `website` if they're in the link
   - phone or desktop
   - a visit id stored in a first-party cookie, so repeat visits count once per person per day

   Skip link-preview bots (Outlook, Gmail, iMessage, Slack and Facebook previews).
2. **Funnel steps on the same visit id:**
   1. visited
   2. started the form
   3. code sent
   4. code confirmed (unlocked)
   5. opened Preview on the quote

   The steps should line up with the funnel brief's stages: Unlocked, Texted, Replied, Call booked, and so on.
3. **Warm alert to Paul when an email link is clicked but not finished.** If a visit has `utm_source=email` and a `business`, but nobody unlocks within 30 minutes, send Paul a text and a bell alert: "Coffs Joinery clicked the follow-up email but didn't finish (desktop, 9:42am)". One alert per business per day. Paul can ring them: he knows who they are from the email list.
4. **Meta Pixel on `/try`** (dataset 1179568654407034, the same as the ecosystem site):
   - fire `PageView` on visit
   - fire `Lead` on unlock

   This lets Facebook show which posts bring people who actually sign up, and later retarget visitors who didn't finish. Only fire it after the page's own consent and privacy notice, as on the ecosystem site.
5. **Add to the Excel export and the weekly numbers page,** by `utm_source`, `utm_campaign` and `utm_content`:
   - visits
   - started
   - code sent
   - unlocked
   - Preview opened
   - texted
   - replied
   - booked
   - won

   Add a separate tab: "Clicked but didn't finish", listing the business (from email links) with date and time.

## Privacy

- Don't store a name, mobile or email until the person types it in.
- Keep the IP address only as long as you need it for bot checks.
- Add a line to the `/try` page saying visits are counted to improve the service.

## Done when

1. Clicking the test email link without signing up shows a visit in the CRM tagged Coffs Joinery, and Paul gets the "didn't finish" alert after 30 minutes.
2. Signing up moves the same visit through every step.
3. The Pixel test tool in Events Manager shows `PageView` and `Lead`.
