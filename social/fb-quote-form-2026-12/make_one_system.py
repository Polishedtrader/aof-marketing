# "All built into one system" - REAL screenshots of the live system (sample data, no AI images). 19 Dec 2026.
import asyncio, base64, io, pathlib
from PIL import Image
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def crop(src, box=None):
    im = Image.open(H/"src"/src); im = im.crop(box) if box else im
    buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()
FONTS = f"@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}"
TILES = [("1  Quote", crop("form.png", (0, 0, 2316, 1294))),
         ("2  Printed quote", crop("printed-latest.png", (0, 0, 1592, 1150))),
         ("3  TBC items flagged", [crop("e21-todo.png", (368, 840, 1232, 1050)), crop("e18b-board-card.png", (25, 225, 1000, 400))]),
         ("4  Payments", crop("e07-payments.png"))]
tile = lambda t, img, pad='': f'''<div style="background:#1a1a1a;border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
<div style="font:700 26px P;color:#C1683A">{t}</div>
<div style="flex:1;border-radius:10px;overflow:hidden;background:#F7F5F0;display:flex;flex-direction:column;gap:10px;{pad}">{"".join(f'<img src="data:image/png;base64,{i}" style="width:100%;display:block;border-radius:6px">' for i in (img if isinstance(img,list) else [img]))}</div></div>'''
HTML = f"""<html><head><style>{FONTS}</style></head><body style="margin:0"><div style="width:1080px;height:1350px;background:#0A0A0A;box-sizing:border-box;
padding:64px 40px 40px;display:flex;flex-direction:column;font-family:P;color:#fff">
<div style="padding:0 20px;font:700 66px/1.08 P;letter-spacing:-1px">AI Office Flow.<br><span style="color:#C1683A">All built into one system.</span></div>
<div style="padding:18px 20px 0;font:700 30px/1.3 P;color:#bbb">Type the kitchen in once - quote, contract, factory and payments all carry it.</div>
<div style="margin-top:34px;flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:20px">
{''.join(tile(t,i,'padding:10px' if isinstance(i,list) else '') for t,i in TILES)}</div></div></body></html>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(HTML); await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(H/"one-system-1080x1350.png")); await br.close()
asyncio.run(main())
