# One-page approval PDF of the pack. Social writer, 16 Dec 2026.
import asyncio, base64, pathlib, html
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
P = [
 ("1","Which job's gone quiet this week?","01-stuck-jobs.png",None,"stuck-jobs","cabinet-makers-australia",
  "Every shop has one. The job nobody's touched for a week. The check measure didn't get booked. The quote's sitting in someone's drafts. Nobody notices until the customer rings. In AI Office Flow every job has a next step and a name against it. When the work's done, it moves to the next person's list by itself. If nothing's moved for 5 days, it goes red at the top of the screen, with whose turn it is. That's a real screen from the system (sample jobs), not a mock-up."),
 ("2","App or office software? Both.","02-app-or-office-software.png",None,"app-or-office-software","cabinet-makers-australia",
  "Someone asked under one of my posts: is this an app or office software? Fair question. It's both. The office and factory run it on a screen like this: won jobs by factory week, hours booked against what the factory can do, each step ticked as it's cut, edged and built. Install dates go into your Google Calendar with your installers and trades. Your customers and installers get it as an app on their phone, with your logo on it. One system, from the first enquiry to the final payment."),
 ("3","Plumber, sparky, stone. Who's on when?","03-trade-schedule.png",None,"trade-schedule","cabinet-makers-shopfitters",
  "Plumber Tuesday, sparky Wednesday, stone templated Thursday. Unless someone forgot to ring the plumber. On most jobs the trade schedule lives on a whiteboard or in one person's head. Here it's on the job: every step in order, who does it, their number and the date. It goes into the job pack for the factory and site, and the customer's app shows who's coming when. Nobody rings the office to ask."),
 ("4","Back in January. Same old folders?","04-back-in-january.png",None,"back-in-january","mnc-business",
  "First week back. The phone and inbox are full of enquiries that came in over the break. Where do they go? The diary, a notepad, someone's memory. Here every enquiry gets a job number the minute it lands, from the website chat or reception, even at 10pm on a Saturday. Who it's with, what they're after, the budget and what happens next. One list. If this is the year the office catches up with the factory, have a look. Builds start at $6,990. Support plans start at $199 a month."),
 ("5","Paper in the office. CNC in the factory.",None,"YOUR PHOTO: your CNC mid-cut, or the factory floor with the machine in shot. Caption already APPROVED (pack 1, 4 Dec); headline is new.","cnc-vs-paper-photo","cabinet-makers-shopfitters",
  "Walk through most kitchen factories and you'll see a CNC worth more than a house. Walk into the office and it's job folders, a whiteboard and a phone that won't stop. We fix the office side, so it runs as well as the factory."),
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
<div class="sub">Social writer, Wed 16 Dec 2026 &middot; pack 4, for January (from Tue 12 Jan) &middot; NEW DRAFTS (post 5 caption already approved) &middot; full text + links in social/group-posts-2026-12-23/posts.md</div>
<div class="rule"><b>Real content only (your 7 Dec rule).</b> 4 of 5 are ready now: headlines on real screens of the live system (sample data). Post 5 re-uses the approved "CNC vs paper" caption over a real photo of your CNC. Post 2 answers the "app or office software?" question asked under your CMA post. <b>Bonus:</b> pack 3 post 5 (chasing payments) now has a real Payments screenshot ready (06-chasing-payments-screen.png).</div>
{''.join(card(*p) for p in P)}
<div class="g"><b>Groups:</b> Cabinet Makers Australia <code>cabinet-makers-australia</code> &middot; Cabinet makers &amp; shopfitters <code>cabinet-makers-shopfitters</code> &middot; Joinery Business Hub <code>joinery-business-hub</code> (check link rules) &middot; your Mid North Coast group <code>mnc-business</code>.
<b>Order (7-9pm):</b> Tue 12 Jan #4 (MNC) &middot; Thu 14 Jan #2 (CMA) &middot; Tue 19 Jan #1 (CMA) &middot; Thu 21 Jan #3 (CM&amp;S) &middot; Thu 28 Jan #5 (CM&amp;S, once you have the photo). Reply to every comment same day; tell the chat where each went and views after 3 days.
<br>Link: ecosystem.measureflow.com.au/?source=fb-group&amp;utm_source=facebook&amp;utm_medium=group&amp;utm_campaign=&lt;group&gt;&amp;utm_content=&lt;post&gt;</div>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>"); await pg.wait_for_timeout(500)
        await pg.pdf(path=str(H/"05-group-posts-for-approval.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
