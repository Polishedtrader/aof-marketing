# Headline over a REAL screenshot of the live system (no AI images). Social writer, 9 Dec 2026.
import asyncio, base64, pathlib
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]
F = R/"web/public/email/fonts"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FONTS = f"""@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}
@font-face{{font-family:I;font-weight:500;src:url(data:font/woff;base64,{b64(F/'inter-latin-600-normal.woff')})}}"""
JOBS = [("01-job-profit-screen.png", "web/public/email/screen-pnl.jpg", "What did you make", "on that kitchen?"),
        ("02-enquiry-on-a-docket.png", "web/public/email/screen-reception.jpg", "Enquiries still on the", "back of a docket?")]
T = """<html><head><style>{fonts}</style></head><body style="margin:0"><div style="width:1080px;height:1080px;background:#0A0A0A;
box-sizing:border-box;padding:70px 40px 0;display:flex;flex-direction:column;font-family:P;color:#fff;overflow:hidden">
<div style="padding:0 30px;font:700 70px/1.08 P;letter-spacing:-1px">{a}<br><span style="color:#C1683A">{b}</span></div>
<img src="data:image/jpeg;base64,{img}" style="display:block;margin-top:auto;width:1000px;border-radius:14px 14px 0 0"></div></body></html>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width":1080,"height":1080})
        for out, src, a, b in JOBS:
            await pg.set_content(T.format(fonts=FONTS, a=a, b=b, img=b64(R/src))); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(pathlib.Path(__file__).parent/out))
        await br.close()
asyncio.run(main())
