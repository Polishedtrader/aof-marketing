# One-page approval PDF of pack 6. Social writer, 30 Dec 2026. Captions are read from posts.md.
import asyncio, base64, pathlib, html, re
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
md = (H/"posts.md").read_text()
P = []
for blk in re.split(r"\n## (?=\d\. )", md)[1:6]:
    head = blk.split("\n")[0]; n, rest = head.split(". ", 1)
    title, slug = re.match(r"(.*) \(`([^`]+)`\) - (.*)", rest).group(1, 2); kind = rest.rsplit(" - ", 1)[1]
    img = re.search(r"`(\d\d-[^`]+\.png)`", blk).group(1)
    cap = " ".join(l.strip("> ").strip() for l in blk.split("**Caption:**")[1].split("- **Try")[0].splitlines()
                   if l.strip().startswith(">") and l.strip("> ").strip() and "Measure. Manage" not in l)
    camp = re.search(r"utm_campaign=([a-z0-9-]+)", blk).group(1)
    P.append((n, title, img, slug, camp, kind, cap))
def card(n,h,img,slug,camp,kind,cap):
    return f'''<div class="c"><div class="pic"><img src="data:image/png;base64,{b64(H/img)}"></div><div class="t"><div class="n">{n}. {html.escape(h)}</div>
<div class="tag">REAL SCREENSHOT - ready &middot; {kind}</div><div class="cap">{html.escape(cap)}<br><i>MeasureFlow - Measure. Manage. Build. Grow.</i></div>
<div class="lk">utm_campaign=<b>{camp}</b> &middot; utm_content=<b>{slug}</b></div></div></div>'''
CSS = f"""@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}
@font-face{{font-family:I;font-weight:400;src:url(data:font/woff;base64,{b64(F/'inter-latin-400-normal.woff')})}}
@font-face{{font-family:I;font-weight:700;src:url(data:font/woff;base64,{b64(F/'inter-latin-700-normal.woff')})}}
@page{{size:A4;margin:10mm}} body{{margin:0;font:400 8.3pt/1.35 I;color:#0A0A0A;background:#FAF8F4}}
h1{{font:700 15pt P;margin:0}} .sub{{color:#555;margin:2px 0 6px}} .rule{{background:#fff;border-left:3px solid #C1683A;padding:4px 8px;margin-bottom:6px}}
.c{{display:flex;gap:9px;background:#fff;border:1px solid #ddd;border-radius:6px;padding:6px;margin-bottom:5px}}
.pic{{flex:0 0 100px}} .pic img{{width:100px;height:auto;border-radius:4px}}
.n{{font:700 10pt P}} .tag{{font-size:6.8pt;font-weight:700;color:#C1683A;letter-spacing:.5px}} .lk{{font-size:7pt;color:#555;margin-top:2px}}
.g{{font-size:7.6pt;background:#fff;border:1px solid #ddd;border-radius:6px;padding:5px 8px}}"""
body = f"""<h1>5 Facebook group posts - ready for your OK</h1>
<div class="sub">Social writer, Wed 30 Dec 2026 &middot; pack 6, "the winning post in 5 rooms", Tue 12 - Sat 16 Jan &middot; NEW DRAFTS &middot; full text + links in social/group-posts-2027-01-06/posts.md</div>
<div class="rule"><b>Proposal B as a ready pack:</b> your 19 Dec quote-form post with "try it yourself" got 2 enquiries in the first hour. One post is one data point, so this repeats the recipe in 5 owner groups, one a day, each caption different. All 5 are real screens of the live quote form (sample data, no AI images). <b>Ready now - no photo needed.</b> If OK, pack 4 moves to start Tue 19 Jan.</div>
{''.join(card(*p) for p in P)}
<div class="g"><b>Order (7-9pm, Sat 8-10am):</b> Tue 12 #1 Cabinet makers &amp; shopfitters <code>cabinet-makers-shopfitters</code> &middot; Wed 13 #2 Joinery Business Hub <code>joinery-business-hub</code> (check link rules) &middot; Thu 14 #3 your Mid North Coast group <code>mnc-business</code> &middot; Fri 15 #4 a 5th owner group you pick <code>group-5</code> (rename) &middot; Sat 16 #5 Cabinet Makers Australia <code>cabinet-makers-australia</code>.
<br><b>Link (what worked 19 Dec):</b> crm.measureflow.com.au/try?utm_source=facebook&amp;utm_medium=group&amp;utm_campaign=&lt;group&gt;&amp;utm_content=&lt;post&gt;
<br><b>Test:</b> drop a group with 0 unlocks; keep going if 4+ unlocks across the 5. Ring unlocks inside 5 min if you can. Tell the chat where each went, views after 3 days, and unlocks.</div>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page()
        await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>"); await pg.wait_for_timeout(500)
        await pg.pdf(path=str(H/"06-group-posts-for-approval.pdf"), format="A4", print_background=True, margin={"top":"10mm","bottom":"10mm","left":"10mm","right":"10mm"})
        await br.close()
asyncio.run(main())
