# Practice quote links: brief for the MeasureFlow marketing build

**From:** Paul · 17 Dec 2026
**For:** MeasureFlow's own system (MeasureFlow CRM, `Polishedtrader/measureflow-crm`), built in its own chat. Nothing here changes the AI Office Flow main code.

## What it is

A live, working copy of the AI Office Flow quote form that a kitchen business can open in their browser and try. Their own name and logo are on the letterhead, so it looks like their system. Nothing is saved or sent: it's a practice quote with a made-up customer, watermarked PRACTICE QUOTE, and it stops working after the end date set on the link.

It's already live in the AI Office Flow main code.

## The link

Make each link at **`https://officeflow.measureflow.com.au/quote/?try=standard&make=1`**:

1. Fill in the business name, website, logo image address, how many days it works for (default 14), and who to contact when it ends (e.g. "Paul at MeasureFlow, 04xx xxx xxx").
2. Use **Copy link**. It gives `https://officeflow.measureflow.com.au/quote/?try=standard&k=<code>`.

The code holds the letterhead, the end date and the contact, packed into one value so it can't be casually edited. After the end date, the link shows only "This practice quote has ended… contact <who you entered>", not the quote form.

**Everything is watermarked:** "PRACTICE QUOTE" shows across the screen and on every printed or saved PDF page (quote, contract, factory sheet), so it can't be used for real quotes.

`https://officeflow.measureflow.com.au/quote/?try=standard` (no code) opens it as "Your kitchen business", also watermarked.

**For the tracked short link (below):** MeasureFlow's system can make the same code itself: base64url of the JSON `{"n": name, "l": logo https URL, "w": website, "x": "YYYY-MM-DD" end date, "c": contact}`. Or store a link copied from the page above against the prospect.

**Getting a logo address:** on the business's website, right-click their logo, choose **Copy image address**, and paste it in. If the logo is an SVG or doesn't show, use a PNG or JPG from their Facebook page or Google Business profile instead.

## What they see

1. A short note at the top: "Practice quote: try the new quote form…". It tells them nothing is saved and what to try.
2. Job and customer: a made-up customer (Sarah Mitchell, Port Macquarie).
3. The standard Kitchens form:
   - **Door and panel lines:** Doors style 1–3, Panel style 1, Panel style breakfast bar, kick faces, bulkheads, and carcase with edging.
   - **Included in the cabinetry price:** handles, installation and delivery.
   - **Drawer systems:** Supplier · Type · Colour · Closing mechanism.
   - **Benchtops:** their own section with six boxes.
   - **Also:** the full appliance list, kickboards after new floors, and trade works as one price.
4. **Preview**: the printed quote, showing their name and logo.

**Best on a desktop or laptop.** It also opens on an iPad.

## What to build in MeasureFlow's system: tracking who opens it

The practice quote doesn't record visits. Track opens in MeasureFlow's own system with a **tracked short link**, so every open is logged before the visitor lands on the quote:

1. **A list of prospects** (or use the existing jobs/prospects), each with: business name, logo address, website, the person's name, and a short code.
2. **A short link per prospect**, e.g. `https://crm.measureflow.com.au/go/smith-k7`. When it's opened, MeasureFlow's system:
   - **logs the open:** prospect, date and time, phone or desktop, how many times opened. Use the existing visit log (`demo_visits` and the `visit` function) or a new table.
   - **alerts Paul:** a text or bell notification, e.g. "Smith Kitchens opened the practice quote (2nd time, desktop)". Only the first open each day, to avoid spam.
   - **redirects** (302) to the practice quote link above, with their name, logo and website filled in.
   - after the prospect's end date, it can show MeasureFlow's own "contact us" page instead.
3. **On the prospect's page:** a **Copy practice quote link** button and the open history.
4. **Opens that count:** ignore link-preview bots (Outlook, Gmail, iMessage, Slack, Facebook) so a preview doesn't count as an open. Check the user agent, and only count a GET from a real browser.

**Don't:** add tracking code to the AI Office Flow main code (`Polishedtrader/ai-office-flow`) or point anything at its Supabase. All tracking lives in MeasureFlow's system, and the practice quote stays a plain public page.

## Also useful (optional)

- **Marketing email or SMS template:** "Hi {name}, here's how quoting would look in your own system, with your logo: {short link}. Have a play; nothing is saved."
- **Follow-up:** if they opened it and spent time on it, put a follow-up on Paul's To do list for the next day.
- **The guide page** (how the quote form works, with pictures): `https://officeflow.measureflow.com.au/demo/quote-guide.html`. It's written for Keena Kitchens. A general version could live on the MeasureFlow site.
