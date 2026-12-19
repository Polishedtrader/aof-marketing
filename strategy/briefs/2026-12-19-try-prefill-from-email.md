# Brief: /try prefilled from our emails (business name, website, logo)

**From:** Paul, MeasureFlow · 19 Dec 2026
**For:** the MeasureFlow CRM chat (`Polishedtrader/measureflow-crm`). Paste this in.

## Why

From 18 Jan, our follow-up email sends every click through the `/try` form, so each one becomes a CRM contact in the funnel. The email is personalised with the prospect's logo, and the quote they unlock should be too.

## What the email link looks like

`https://crm.measureflow.com.au/try?utm_source=email&utm_medium=followup&utm_campaign=jan-2027&utm_content=coffs-joinery&business=Coffs%20Joinery&website=coffsjoinery.com.au&logo=<encoded PNG URL>`

## What to build

1. **Prefill the form.** If `business` and `website` are in the link, fill those boxes in. The person can still edit them. They still type their own name and mobile, tick the contact box, and confirm the text code, the same as now.
2. **Use their logo.** If `logo` is in the link (an https PNG/JPG URL, usually through `officeflow.measureflow.com.au/.netlify/images`), the quote that opens after the code shows that logo on the letterhead, not just the business name. Pass it into the practice quote code as `l`.
3. **Keep the source.** Save `utm_source`, `utm_medium`, `utm_campaign` and `utm_content` on the prospect, as now. Show "Email follow-up, Coffs Joinery" in the alert to Paul.
4. **Safety.** Only accept a `logo` URL that starts with `https://` and is an image. If it fails to load, show the business name instead.

## Done when

Opening the example link shows the form with Coffs Joinery and coffsjoinery.com.au filled in. After the code, the quote shows the Coffs Joinery logo. The CRM export shows the email source.
