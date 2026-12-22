# Headlines over REAL screenshots of the live system (sample data; no AI images). Social writer, 23 Dec 2026.
# Sources in src/ are copied read-only from ai-office-flow web/public/ecosystem/interface/ (e08, e09, e10, e17, e31)
# and social/fb-quote-form-2026-12/src/form.png (the latest quote form). stone-combined.png = e08 over a crop of e09.
import asyncio, base64, io, pathlib
from PIL import Image
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def crop(src, box):
    im = Image.open(H/"src"/src); im = im.crop(box) if box else im
    buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()
FONTS = f"""@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}"""
JOBS = [("01-type-it-once.png", "form.png", (0, 0, 1500, 1294), "Still typing the same", "kitchen three times?"),
        ("02-stone-quote.png", "stone-combined.png", None, "Still waiting on", "the stone quote?"),
        ("03-chipped-on-delivery.png", "e31-damaged.png", (0, 0, 1000, 534), "Chipped door on delivery.", "Who's paying?"),
        ("04-cut-list.png", "e17-packs.png", (0, 0, 860, 1000), "Who's got", "the cut list?"),
        ("05-design-file-to-programmer.png", "e10-programmer.png", (360, 0, 1240, 1000), "Your design file,", "straight to the programmer.", 60)]
T = """<html><head><style>{fonts}</style></head><body style="margin:0"><div style="width:1080px;height:1080px;background:#0A0A0A;
box-sizing:border-box;padding:70px 40px 0;display:flex;flex-direction:column;font-family:P;color:#fff;overflow:hidden">
<div style="padding:0 30px;font:700 {fs}px/1.08 P;letter-spacing:-1px">{a}<br><span style="color:#C1683A">{b}</span></div>
<img src="data:image/png;base64,{img}" style="display:block;margin:{mt} 0 {mb};width:1000px;border-radius:{br};background:#fff"></div></body></html>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width":1080,"height":1080})
        for out, src, box, a, b, *fs in JOBS:
            d = "damaged" in src; mt, mb, rad = ("auto", "auto", "14px") if d else ("50px", "0", "14px 14px 0 0")
            await pg.set_content(T.format(fonts=FONTS, a=a, b=b, fs=(fs or [70])[0], mt=mt, mb=mb, br=rad, img=crop(src, box))); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(H/out))
        await br.close()
asyncio.run(main())
