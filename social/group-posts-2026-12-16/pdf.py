# One-page approval PDF of the pack. Social writer, 9 Dec 2026.
import asyncio, base64, pathlib, html
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
P = [
 ("1","What did you make on that kitchen?","01-job-profit-screen.png",None,"job-profit-screen","cabinet-makers-shopfitters",
  "What did you actually make on your last kitchen? Most owners find out months later when the accountant tells them. Or never. The stone came in dearer, the install ran an extra day, and none of it got written against the job. In AI Office Flow every job has its own P&L: contract, spent so far, still to come and the margin, on one screen, while the job's still running. That's a real screen from the system (sample job), not a mock-up."),
 ("2","Enquiries still on the back of a docket?","02-enquiry-on-a-docket.png",None,"enquiry-on-a-docket","mnc-business",
  "Where does a phone enquiry go in your place when you're out on site? Back of a docket. A sticky note on the screen. Whoever answered remembers it. Maybe. Here, reception types it into one screen: name, address, what they're after, what times suit. It gets a job number on the spot and goes to the designer's diary. You OK the booking, and the customer gets a text with their time. Nothing lost in someone's pocket."),
 ("3","Everyone wants it in before Christmas.",None,"YOUR PHOTO: a finished kitchen of yours, island in front, natural light (the 824-view kind). No client faces or house numbers.","before-christmas","cabinet-makers-australia",
  "Every client wants their kitchen in before Christmas. Every year. So December's the month the phone doesn't stop. \"Are we still on for the 18th?\" \"When's the stone coming?\" In AI Office Flow the client's app shows their install date and who's coming when, under your logo. It reminds them what's needed before you turn up: selections signed off, payment, site ready. You build. The app takes the \"where are we up to?\" calls."),
 ("4","What's costing you the most time?",None,"YOUR PHOTO: your own office desk or workshop wall as it really is - job folders, diary, whiteboard schedule. No customer names readable.","what-costs-you-time","joinery-business-hub",
  "Genuine question for the owners in here: what's costing you the most time right now? For a lot of us it's not the factory. It's the office. Job folders, the diary, the whiteboard, ringing installers at night, typing the same measurements in three times. I ran a kitchen business for over 25 years, and that's why I built AI Office Flow. But I'd like to hear yours. Drop it in the comments - I read every one."),
 ("5","Still chasing the next payment?",None,"YOUR PHOTO: a job on site mid-install - cabinets in, benchtops not on yet.","chasing-payments","cabinet-makers-australia",
  "Chasing the next payment is the worst job in a kitchen business. The deposit's easy. It's the next stage - before delivery, before install - where it gets awkward, and you're the one ringing. In AI Office Flow the payment stages are set on the job. Each invoice goes into Xero or MYOB at the right step, and the client's app shows what's due and when. The reminders come from the system, not from you. Builds start at $6,990. Support plans start at $199 a month."),
]
def card(n,h,img,brief,slug,camp,cap):
    pic = f'<img src="data:image/png;base64,{b64(H/img)}">' if img else f'<div class="ph">{html.escape(brief)}</div>'
    tag = "REAL SCREENSHOT - ready" if img else "PAUL'S REAL PHOTO needed"
    return f'''<div class="c"><div class="pic">{pic}</div><div class="t"><div class="n">{n}. {html.escape(h)}</div>
<div class="tag">{tag}</div><div class="cap">{html.escape(cap)}<br><i>MeasureFlow - Measure. Manage. Build. Grow.</i></div>
<div class="lk">utm_campaign=<b>{camp}</b> &middot; utm_content=<b>{slug}</b></div></div></div>'''
CSS = f"""@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}
@font-face{{font-family:I;font-weight:400;src:url(data:font/woff;base64,{b64(F/'inter-latin-400-normal.woff')})}}
@font-face{{font-family:I;font-weight:700;src:url(data:font/woff;base64,{b64(F/'inter-latin-700-normal.woff')})}}
@page{{size:A4;margin:10mm}} body{{margin:0;font:400 8.3pt/1.35 I;color:#0A0A0A;background:#FAF8F4}}
h1{{font:700 15pt P;margin:0}} .sub{{color:#555;margin:2px 0 6px}} .rule{{background:#fff;border-left:3px solid #C1683A;padding:4px 8px;margin-bottom:6px}}
.c{{display:flex;gap:9px;background:#fff;border:1px solid #ddd;border-radius:6px;padding:6px;margin-bottom:5px}}
.pic{{flex:0 0 108px}} .pic img{{width:108px;height:108px;border-radius:4px}}
.ph{{width:108px;height:108px;box-sizing:border-box;border:1.5px dashed #C1683A;border-radius:4px;padding:5px;font-size:6.8pt;color:#8a4a29;background:#fbf1eb}}
.n{{font:700 10pt P}} .tag{{font-size:6.8pt;font-weight:700;color:#C1683A;letter-spacing:.5px}} .lk{{font-size:7pt;color:#555;margin-top:2px}}
.g{{font-size:7.6pt;background:#fff;border:1px solid #ddd;border-radius:6px;padding:5px 8px}}"""
body = f"""<h1>5 Facebook group posts - ready for your OK</h1>
<div class="sub">Social writer, Wed 9 Dec 2026 &middot; for the week of 14 Dec and January &middot; NEW DRAFTS &middot; full text + links in social/group-posts-2026-12-16/posts.md</div>
<div class="rule"><b>Real photos only (your 7 Dec rule):</b> real kitchen 824 views vs AI image 342 in Cabinet Makers Australia. Posts 1-2 are real system screenshots with the headline on, ready to go. Posts 3-5 need one of your own photos - send it to the chat and we'll add the headline, or post it plain.</div>
{''.join(card(*p) for p in P)}
<div class="g"><b>Groups:</b> Cabinet Makers Australia <code>cabinet-makers-australia</code> &middot; Cabinet makers &amp; shopfitters <code>cabinet-makers-shopfitters</code> &middot; Joinery Business Hub <code>joinery-business-hub</code> (check link rules) &middot; your Mid North Coast business group <code>mnc-business</code>.
<b>Order:</b> Tue 15 Dec #3 (CMA) &middot; Thu 17 Dec #1 (CM&amp;S) &middot; January #4, #2, #5. 7-9pm. Reply to every comment same day; tell the chat where each went and views after 3 days.
<br>Link: ecosystem.measureflow.com.au/?source=fb-group&amp;utm_source=facebook&amp;utm_medium=group&amp;utm_campaign=&lt;group&gt;&amp;utm_content=&lt;post&gt;</div>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>"); await pg.wait_for_timeout(500)
        await pg.pdf(path=str(H/"06-group-posts-for-approval.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
