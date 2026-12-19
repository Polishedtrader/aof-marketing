# Signed-off campaigns and scripts

Paul signs these off at the Friday sales meeting. Once listed here, the team runs them without asking again.
Newest first: date approved, what, where the copy is, start date.

- 7 Dec 2026 - NO AI IMAGES (Paul). Real content is the clear winner: same group (Cabinet Makers Australia) real kitchen photo 824 views (23 Nov) vs AI-made ad image 342 (5 Dec); real photo in Cabinet makers & shopfitters 431 (26 Nov). All posts and ads use REAL photos of real kitchens/jobs/workshops (Paul's) or real screenshots of the live system. No AI-generated people, offices or scenes. Short headline on the photo is fine.
  Why (Paul): the internet is swollen with AI images - they all look the same, with the same branding, and people scroll past. Standing out = looking real. Avoid the generic AI-ad look (glowing lines, stock 'stressed vs relaxed' people, busy feature posters). REAL PHOTOS ONLY - no kitchen renders in posts either (Paul, 7 Dec: renders have been a shortfall in the industry for years; the trade doesn't trust them as marketing). Real finished jobs, real sites, the real workshop, real screenshots of the system.
- 4 Dec 2026 - PHONE HOUR (Proposal A, 4 Dec): Paul rings the owners who've had both emails, Tue 8 / Wed 9 Dec 7-8am, books 30-min sit-downs for 18-29 Jan; script in strategy/proposals/2026-12-04.md. From 18 Jan the sales meeting gives Paul a weekly ring list (~15) of owners whose follow-up has gone.
- 4 Dec 2026 - PODCAST (Proposal B): Paul joins the "Joinery Business Hub" Facebook group now; team drafts a 120-word guest pitch for The Joinery Business Podcast, Paul sends week of 11 Jan. Drop if no reply after one nudge by 5 Feb.
- 4 Dec 2026 - PAID ADS: stay on hold (sales manager's recommendation). Paul opens a Google Ads account before the break only to get free search volumes (Keyword Planner).
- 4 Dec 2026 - SOCIAL PACKS 1 (social/group-posts-2026-12/, 10 posts) and 2 (social/group-posts-2026-12-09/, 5 posts) APPROVED for posting. Plan: 2 a week before the break (Tue + Thu evenings), starting "CNC vs paper" and "Where are we up to?".
- 4 Dec 2026 - LIST: Designer Living Kitchens = chain (last); Logan Leigh = not a fit, never add.
- 4 Dec 2026 - LOGO FORMAT FIX: email pictures convert any non-PNG/JPG logo (GIF, WebP, SVG) to PNG first (build_apps.py art_logo). Viison's first email had a blank badge; its follow-up was rebooked for 9 Dec 8:30am with the logo fixed.
- 1 Dec 2026 - VOLUME: 3 new businesses a day from Mon 18 Jan 2027 (Paul: "Start that next year. Everyone has had enough"). Until the Christmas pause it stays 1 a day. Each of the 3 gets its own follow-up 3 working days later at 8:30am. - from 18 Jan 2027 (Paul, 1 Dec: restart moved from 12 to 18 Jan).
- 27 Nov 2026 - PAID ADS ON HOLD (Paul). Channel = cabinet-maker Facebook group posts, packs ready to approve and load with tracked links. First pack: social/group-posts-2026-12/ (10 posts) - awaiting Paul's OK.
- 27 Nov 2026 - CHRISTMAS PAUSE: last new first emails Fri 11 Dec; NO new first emails Mon 14 Dec - Fri 15 Jan (follow-ups already booked still go). Restart Mon 18 Jan (moved from 12 Jan by Paul, 1 Dec). - running from 14 Dec.
- 27 Nov 2026 - SEND TIME: first emails go at about 7:30am Sydney (Email writer runs 7:27am weekdays). Follow-ups stay 8:30am. - from Mon 30 Nov.
- 27 Nov 2026 - SUBJECT TEST: next 10 queued businesses alternate A (current subject) / B ("<Business>'s own customer app") - list in `campaign/subject-test.csv`, built by `build_apps.py`. Report opens/clicks/replies A vs B in the weekly Email report. - from Mon 30 Nov.
- 27 Nov 2026 - "I'M LOCAL TOO" LINE for Mid North Coast businesses (queue priority "0 Mid North Coast", Coffs Harbour to Taree), first email only: "I'm local too, based in Beechwood on the Mid North Coast, so if it's easier I'm happy to drop in and show you in person." - built by `build_apps.py` - from Mon 30 Nov.
- 27 Nov 2026 - WARM LIST (Proposal B): CabinetCare partners and MeasureFlow customers never get cold email - mark them "warm - Paul" in queue.csv (status skipped, reason warm - Paul) once Paul gives the list; Paul contacts them himself.
- 27 Nov 2026 - DROP-IN MORNING (Proposal A) + visit script in `strategy/proposals/2026-11-27.md`; visit list in `reports/visits.md`.
- 27 Nov 2026 - WEEKLY CABINET-MAKER FACEBOOK GROUP POST: Social writer drafts one a week in Paul's style with a tagged booking link (source=fb-group, utm_campaign=<group>); Paul posts.
- 27 Nov 2026 - Proposals 1 (customer proof + intros, Paul asks), 2 (two supplier reps, Paul's coffees, thank-you per sale), 3 (paid ads 4-week capped test from 12 Jan, max $1,200) and a founding-customer offer for January (terms from Paul) - approved in principle; see `strategy/proposals/2026-11-27.md`.
- 19 Nov 2026 - First email (customer + installer apps with their logo, TEST 6 design) - `campaign/emails/`, built by `campaign/build_apps.py` - running.
- 18 Nov 2026 - Follow-up, one only, 3 working days later at 8:30am Sydney - built by `campaign/followup.py` - running.

## 17 Dec 2026 - Christmas pause confirmed (Paul)
- Paul didn't know the last send was 11 Dec. Asked: restart next week or hold? Paul: "Jan". Pause holds; first emails restart Mon 18 Jan 2027 at 3 a day.
- Rule for the team: before any pause or change in volume starts, tell Paul the day before ("last send tomorrow").

## 17 Dec 2026 - Practice-quote follow-up (layout approved by Paul, test v3)
- Paul: "That's our follow up to send out after" / "Follows the first two emails" = a THIRD email, after the first email and the existing follow-up (default: 3 working days after the follow-up, 8:30am). Applies to the businesses already emailed once it is live. Layout: their quote on their own letterhead (real screenshot, their logo) at the very top, then the short intro, the form screenshot, and one button to their practice quote link.
- Not live yet: it needs the per-business letterhead picture from officeflow (brief: strategy/briefs/2026-12-17-email-art-quote-letterhead.md, for the Service Graph Ai chat).

## 19 Dec 2026 - NEW FOLLOW-UP TEMPLATE: copies the Facebook ad (Paul approved)
- Paul: the follow-up should copy the FB ad ("it's hitting the mark with the hook"); "use this, change to this year if after Jan 1".
- `python3 campaign/followup.py <address>` now builds the ad follow-up (build_apps.py build_follow_ad): the ad image at the top, ad wording personalised with first name and business, button to crm.measureflow.com.au/try?utm_source=email&utm_medium=followup&utm_campaign=jan-2027&utm_content=<business>, reply / Not for us / unsubscribe as before.
- Image: before 1 Jan "Time for a well-earned break. Next year, quote quicker."; from 1 Jan "Back from a well-earned break? This year, quote quicker." (social/fb-xmas-2026-12/new-year-quote-quicker-1080x1350.png). Subject: "<Business>: quote quicker this year".
- LOGO RULE for this follow-up: it has NO logo pictures (it's the ad image, same for everyone). The logo check (a)-(d) applies to the FIRST email only; don't hold this follow-up for logo checks. The business still needs a logo to get the first email.
- Applies from 18 Jan 2027, including the 3 held follow-ups (Coffs Harbour Kitchens, G & A Cabinets, Coffs Joinery): rebuild them with followup.py before booking.
- 19 Dec update (Paul: "What happened to personalising"): the follow-up is personalised again. Under the ad image: a white strip with the business's real logo, "We've set it up for <Business>. Your name and logo on the quote letterhead." The button opens THEIR practice quote (officeflow /quote/?try=standard&k=..., their name + logo, works 45 days, no sign-up). The logo check (a)-(d) applies to the follow-up again: the strip uses the logo from contacts.csv. Falls back to /try only if there's no logo.
- 19 Dec, Paul: "Just put logo under quicker" - the ad image is split (-top.png headline, -bottom.png screenshots) with the business logo badge (/email-art k=badge) between them, straight under "quote quicker". No text strip.
- 19 Dec, Paul: "why is the link not going through the form for funnel" - every link in the follow-up now goes to crm.measureflow.com.au/try with utm tags + business, website and logo (prefill). Personal details (name, email) are NOT put in the link. Needs the CRM to read the prefill (brief 2026-12-19-try-prefill-from-email.md); until then the form just opens blank and still captures them.

## 19 Dec 2026 - ALL email links go to the /try form (Paul: "make the link go to the form")
- First email: the 3 app-preview links and 2 demo links now go to crm.measureflow.com.au/try (utm_medium=first-email, utm_content=<business>, prefilled business/website/logo). Labels changed to "Try the <Business> quote form" / "Try it yourself". The app pictures still show their logo (logo rule unchanged; check (c) now applies to /email-art links only - there are no /preview/apps links any more).
- Follow-up: same, utm_medium=followup. Third (practice-quote) email, when built: same rule.
- No name or email in links. mailto reply / no thanks / unsubscribe unchanged.

## 19 Dec 2026 - LOCKED IN by Paul: "lock in follow up with form link"
- The follow-up (build_follow_ad) is APPROVED and final: personalised hook ("Back from a well-earned break, <first>? <Business>, quote quicker this year."), their logo badge under it, the real screenshots, ad wording, and every link to crm.measureflow.com.au/try with utm_source=email&utm_medium=followup&utm_content=<business> plus business/website/logo prefill.
- Email writer uses it for every follow-up from Mon 18 Jan 2027, starting with the 3 held ones (Coffs Harbour Kitchens, G & A Cabinets, Coffs Joinery). No changes without Paul.
