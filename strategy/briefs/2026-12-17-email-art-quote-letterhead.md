# Brief: quote letterhead picture for marketing emails

**From:** Paul · 17 Dec 2026
**For:** the "Service Graph Ai" chat (officeflow, `ai-office-flow`). Paste this in.

## Why

Our new follow-up email opens with a picture of a practice quote on the prospect's own letterhead, with their logo. It's the hook. Paul approved the layout on 17 Dec (test v3). To send it to every business automatically, officeflow needs to produce that picture for any business, the same way `/email-art` already makes the app pictures.

## What to build

### 1. `/email-art?k=quote` (one picture per business)

- **Parameters:** the same as the other `/email-art` pictures: `n` (business name), `l` (logo URL), plus `w` (website).
- **Returns:** a PNG about **1072 × 580 px** (2x for a 536 px email column). It shows the top of the real `/quote` Preview:
  - the letterhead: business name, logo, WEB + website
  - **QUOTATION** with the quote number and date
  - the Prepared for (Sarah Mitchell) and Site address (Port Macquarie NSW) boxes
  - the **PRACTICE QUOTE** watermark
- **Must be the real quote layout**, drawn from the same code and styles as the `/quote` Preview, not a mock-up. Paul's rule: real screenshots only, no AI or made-up images.
- **No "ABN required" / "Licence no. required" text.** Leave those lines blank in this picture.
- Logo handling as now: SVG, WebP or GIF logos go through `/.netlify/images ... &fm=png`. If the logo fails to load, return an error rather than a picture without the logo. The Email writer won't send without a logo.
- **Caching:** cache for a long time. The same URL will be loaded every time the email is opened.

### 2. `/email/quote-form.png` (one fixed picture)

A real screenshot of the Fill in tab for the email body: the Cabinetry & doors section, with Doors style 1 set to "Shaker, 60mm frame" and the Material list open (18mm MDF 2-pac, Polytec Melamine, Laminex Melamine and so on). About 1072 px wide. The same picture is used for every business.

## Example URL

`https://officeflow.measureflow.com.au/email-art?k=quote&n=Coffs%20Joinery&w=coffsjoinery.com.au&l=<encoded logo URL>`

## Done when

Opening the example URL in a browser shows the Coffs Joinery letterhead quote as a PNG. Reply with the two URLs and the marketing team will wire them into the follow-up email.

**Don't** add tracking or anything else to `/quote` for this. The pictures are separate files.
