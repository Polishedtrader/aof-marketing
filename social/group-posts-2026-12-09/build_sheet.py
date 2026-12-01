# Writes posts.md and the approval PDF (06-group-posts-for-approval.pdf) from posts.py. Run after make.py.
import asyncio, html, pathlib
from posts import POSTS
from playwright.async_api import async_playwright
CAMP = "cabinet-maker-groups"
def link(slug, camp=CAMP):
    return f"https://ecosystem.measureflow.com.au/?source=fb-group&utm_source=facebook&utm_medium=group&utm_campaign={camp}&utm_content={slug}"
GROUPS = [
 ("A cabinet makers / joinery group Paul already posts in (NSW)", "cabinet-makers-nsw"),
 ("An Australian cabinet makers & joiners group (national)", "cabinet-makers-australia"),
 ("A kitchen & joinery business owners group", "kitchen-business-owners"),
 ("A Mid North Coast / Port Macquarie trades & business group", "mnc-trades-business"),
 ("A shopfitters & joinery group", "shopfitters-joinery"),
]
PLAN = ["One post per group per week; rotate groups so no group sees the same post twice.",
 "Post 6-7am or 7-9pm, when owners check their phones.",
 "Reply to every comment the same day - comments push the post up in the group.",
 "Change utm_campaign in the link to the group's slug (list below) so we can see which group works.",
 "Tell the project chat which post went in which group; the team logs it and reports clicks and bookings per post on Fridays."]
md = ['---','title: "5 cabinet-maker group posts: ready to approve and load"',
 'subtitle: "AI Office Flow marketing team, 2 Dec 2026, for the week of 7 Dec. NEW DRAFTS for Paul\'s OK. Post the image with the caption and link."','---','',
 '**New angles this week:** after-hours enquiries, quoting to win, installer calls, reviews, staff training. None repeat the 27 Nov pack.','']
cards = []
for i,(a,b,c,cap,slug) in enumerate(POSTS,1):
    png = f"{i:02d}-{slug}.png"
    md += [f"## {i}. {a} {b}","",f"![]({png}){{width=55%}}","",f"**Key line:** {c}","",f"**Caption:** {cap}","",f"**Link:** `{link(slug)}`",""]
    cards.append(f'<section><h2>{i}. {html.escape(a)} <span>{html.escape(b)}</span></h2><img src="{png}"><p><b>Caption:</b> {html.escape(cap)}</p><p class=l><b>Link:</b> {html.escape(link(slug))}</p></section>')
md += ["## Posting plan",""] + [f"- {p}" for p in PLAN] + ["","## Groups to post in (NSW first)",""] + [f"- {g}: `utm_campaign={s}`" for g,s in GROUPS]
md += ["","Exact group names: Paul to say which groups he's in (the 3 that drove the 3K views first); the slugs stay the same."]
pathlib.Path("posts.md").write_text("\n".join(md)+"\n")
css = """body{font-family:Inter,sans-serif;color:#0A0A0A;background:#FAF8F4;margin:0}h1{font:800 30px Poppins;margin:0}
.sub{color:#555;margin:6px 0 0}section{page-break-before:always}h2{font:800 22px Poppins;margin:0 0 12px}h2 span{color:#C1683A}
img{width:420px;display:block;margin:0 0 14px;border-radius:6px}p{font-size:14px;line-height:1.5;margin:6px 0}.l{font-size:11px;word-break:break-all;color:#444}
li{font-size:14px;margin:4px 0}code{font-size:12px}"""
body = f"""<h1>5 cabinet-maker group posts</h1><p class=sub>Ready to approve and load. AI Office Flow marketing team, 2 Dec 2026, for the week of 7 Dec. New drafts for Paul's OK.</p>
<h3>Posting plan</h3><ul>{''.join(f'<li>{html.escape(p)}</li>' for p in PLAN)}</ul>
<h3>Groups to post in (NSW first)</h3><ul>{''.join(f'<li>{html.escape(g)}: <code>utm_campaign={s}</code></li>' for g,s in GROUPS)}</ul>
<p>Paul: tell us the exact names of the groups you're in (the 3 that drove the 3K views first). The slugs stay the same.</p>{''.join(cards)}"""
p = pathlib.Path("sheet.html"); p.write_text(f"<html><head><style>{css}</style></head><body>{body}</body></html>")
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page()
        await pg.goto(p.resolve().as_uri()); await pg.wait_for_timeout(500)
        await pg.pdf(path="06-group-posts-for-approval.pdf", format="A4", margin={"top":"18mm","bottom":"18mm","left":"16mm","right":"16mm"}, print_background=True)
        await b.close()
    p.unlink()
asyncio.run(main())
