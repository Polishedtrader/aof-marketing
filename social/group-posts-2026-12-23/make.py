# Headlines over REAL screenshots of the live system (sample data; no AI images). Social writer, 16 Dec 2026.
# Sources in src/ are copied from ai-office-flow web/public/ecosystem/interface/ (read only).
import asyncio, base64, io, pathlib
from PIL import Image
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def crop(src, box):
    im = Image.open(H/"src"/src); im = im.crop(box) if box else im
    buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()
FONTS = f"""@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}"""
JOBS = [("01-stuck-jobs.png", "e28-stuck.png", (360, 0, 1240, 840), "Which job's gone", "quiet this week?"),
        ("02-app-or-office-software.png", "e18-board.png", (0, 280, 1000, 1125), "App or office software?", "Both."),
        ("03-trade-schedule.png", "e16-trade-schedule.png", None, "Plumber, sparky, stone.", "Who's on when?"),
        ("04-back-in-january.png", "e03-jobs.png", (360, 280, 1240, 1125), "Back in January.", "Same old folders?"),
        ("06-chasing-payments-screen.png", "e07-payments.png", None, "Still chasing the", "next payment?")]
T = """<html><head><style>{fonts}</style></head><body style="margin:0"><div style="width:1080px;height:1080px;background:#0A0A0A;
box-sizing:border-box;padding:70px 40px 0;display:flex;flex-direction:column;font-family:P;color:#fff;overflow:hidden">
<div style="padding:0 30px;font:700 70px/1.08 P;letter-spacing:-1px">{a}<br><span style="color:#C1683A">{b}</span></div>
<img src="data:image/png;base64,{img}" style="display:block;margin-top:auto;width:1000px;border-radius:14px 14px 0 0"></div></body></html>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width":1080,"height":1080})
        for out, src, box, a, b in JOBS:
            await pg.set_content(T.format(fonts=FONTS, a=a, b=b, img=crop(src, box))); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(H/out))
        await br.close()
asyncio.run(main())
