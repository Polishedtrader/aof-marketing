# Brief: complete the practice-quote funnel (automatic follow-up)

**From:** Paul, MeasureFlow · 19 Dec 2026
**For:** the MeasureFlow CRM chat (`Polishedtrader/measureflow-crm`). Paste this in. Nothing here changes the AI Office Flow main code.

## Why

The `/try` practice quote went live on 19 Dec. The first lead came in an hour after the Facebook post: Warren Magdziarz, Qld Kitchen Centre, job 1011-MAGDZIARZ.

The CRM already captures the lead, alerts Paul and sets a call reminder. What's missing is everything after that: the prospect hears nothing until Paul gets to them. This brief closes the gap so every unlock moves towards a booked call:

**Ad or post → /try unlock → 2 days to test it → automatic text → Paul's call → booked demo → proposal → sale**

## 1. Automatic text to the prospect, 2 days after unlock

**Paul, 19 Dec 2026:** give them about 2 days to try the quote form before the first message.

- **When:** 2 days after the first unlock, at about 9:30am their local time. If that lands on a weekend or a public holiday, send on the next working day.

- **Who gets it:** only people who ticked "MeasureFlow can contact me" (everyone who unlocks has), and only on their first unlock.
- **From:** the same sender as the code text. It must accept replies, and replies go to Paul (forward as a text and a bell alert).
- **Wording** (Paul's angle, 19 Dec: the time saved, not his background; final sign-off before it goes live):

> Hi {first name}, Paul from MeasureFlow. Hope you've had a chance to try the quote form. Have you got 15 min to chat about how our quote system could save {business} hours of work this coming financial year? Reply with a good time, or book here: {booking link}. Reply STOP to opt out.

- **Quiet hours:** only send 7am–7pm in the prospect's local time. Work it out from the state if known; Queensland has no daylight saving.

## 2. Booking link

- A simple page, e.g. `crm.measureflow.com.au/book/<code>`, showing Paul's free 15-minute slots for the next 5 working days.
- When they pick a slot:
  - it books it into Paul's calendar and the CRM job (stage **Call booked**)
  - it texts them a confirmation, and a reminder 1 hour before
- If a calendar connection isn't ready yet, it's OK to start with a "pick a day and morning/afternoon" form that alerts Paul to confirm.

## 3. Last follow-up, 3 working days after the text (only if nothing has happened)

Send only if they haven't replied, booked, or been marked contacted by Paul.

- **If they gave an email:** send an email with a picture of the quote preview on their letterhead and the booking link. Include an unsubscribe link and the business address.
- **If no email:** send one more text:

> Hi {first name}, Paul again. Quoting is where the hours go. 15 min is all it takes to see how much time our quote system could give {business} back: {booking link}. The quote form's still there to try: {try link}. Reply STOP to opt out.

- **That's the last automatic message.** After that it's Paul only.

## 4. What stops the automatic messages

Stop all automatic messages to a prospect straight away if any of these happen:
- they reply (any reply)
- they book
- Paul marks them **contacted**, **not interested** or **cancel**
- they text STOP, or unsubscribe from an email

STOP or unsubscribe also marks them **do not contact** for every future campaign.

## 5. For Paul in the CRM

- **Stages on the job:** Unlocked → Texted → Replied → Call booked → Demo done → Proposal sent → Won / Lost.
- **One-tap buttons:** Mark contacted, Booked, Not interested.
- **Today list, each morning:** who unlocked yesterday, who's due a call, and who replied.
- **Paul's call reminder:** move it from the next day to the working day after the automatic text, so Paul rings after they've had time to test. Keep the alert on unlock so Paul still sees every new lead straight away.
- **Alert to Paul:** keep the existing text and bell alert on unlock. Add: "{name} replied" and "{name} booked {day time}".

## 6. Weekly numbers for the marketing team

A read-only page or CSV, e.g. `crm.measureflow.com.au/reports/try-funnel?week=YYYY-MM-DD`, so the Friday sales meeting can report on the funnel. Show by `utm_source` / `utm_campaign`:
- unlocks
- texts sent
- replies
- calls booked
- demos done
- proposals sent
- won
- STOP / unsubscribes

## Rules

- **Australian mobiles only**, as now.
- **Nothing goes to anyone who didn't tick the contact box.**
- Every text names MeasureFlow and has "Reply STOP to opt out". Every email has an unsubscribe link and the business address.
- **No more than 2 automatic messages per prospect**, ever.
- **Message wording is a draft until Paul approves it.** Build it with the wording editable in settings.
- **Don't** change the AI Office Flow main code (`ai-office-flow`) or its Supabase.

## Done when

1. A test unlock with Paul's own mobile gets the text 2 days later (for testing, allow a setting to shorten the delay to a few minutes).
2. Replying to that text alerts Paul.
3. The booking link books a slot.
4. The job moves through the stages.
5. The weekly numbers page shows the test.
