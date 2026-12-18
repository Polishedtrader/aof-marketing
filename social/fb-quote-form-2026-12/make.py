# Facebook images of the AI Office Flow quote form: headline over REAL screenshots (sample data, no AI images).
# Sources copied read-only from ai-office-flow web/public/ecosystem/interface/ (e05 form, e06 printed quote).
import asyncio, base64, io, pathlib
from PIL import Image
from playwright.async_api import async_playwright
H = pathlib.Path(__file__).parent; R = H.parents[1]; F = R/"web/public/email/fonts"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def crop(src, box):
    im = Image.open(H/"src"/src).crop(box); buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()
FONTS = f"@font-face{{font-family:P;font-weight:700;src:url(data:font/woff;base64,{b64(F/'poppins-latin-700-normal.woff')})}}"
FORM = crop("form.png", (0, 0, 2316, 1294))      # latest form (19 Dec): Cabinetry & doors filled from the pick lists, Style list open
FORM_SIDE = crop("form.png", (20, 20, 1600, 1294))
FORM_T = crop("form.png", (20, 20, 1600, 1294))   # close-up: item, Style list open, Material, Colour (4:5)
FORM_S = crop("form.png", (20, 20, 1600, 1142))   # close-up for the square
PRINT = crop("printed-latest.png", (0, 0, 1592, 1960))  # the matching printed quote from the same form (19 Dec)
ICON = b64(H/"src"/"aof-icon-512.png")
BRAND = f"""<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:#0A0A0A;border-top:1px solid #333;display:flex;align-items:center;gap:20px;padding:0 50px;box-sizing:border-box">
<img src="data:image/png;base64,{ICON}" style="width:76px;height:76px;border-radius:16px">
<div style="font:700 46px P;color:#fff;letter-spacing:-0.5px">AI Office <span style="color:#C1683A">Flow</span></div>
<div style="margin-left:auto;text-align:right;font:700 24px/1.35 P;color:#bbb">by MeasureFlow<br><span style="color:#fff">ecosystem.measureflow.com.au</span></div></div>"""
A = "Pick it from your own lists."; B = "It prints as your quote."
ONE = """<html><head><style>{f}</style></head><body style="margin:0"><div style="width:1080px;height:{h}px;background:#0A0A0A;box-sizing:border-box;
padding:70px 40px 0;display:flex;flex-direction:column;font-family:P;color:#fff;overflow:hidden;position:relative">
<div style="padding:0 30px;font:700 68px/1.08 P;letter-spacing:-1px">{a}<br><span style="color:#C1683A">{b}</span></div>
<div style="padding:22px 30px 0;font:700 32px/1.3 P;color:#bbb">Every box has its own drop-down list - door styles, materials, finishes, edging. Pick it, don't type it.</div>
<img src="data:image/png;base64,{img}" style="display:block;margin:auto 0 160px;width:1000px;border-radius:14px">{brand}</div></body></html>"""
TWO = """<html><head><style>{f}</style></head><body style="margin:0"><div style="width:1080px;height:1350px;background:#0A0A0A;box-sizing:border-box;
padding:70px 40px 0;position:relative;font-family:P;color:#fff;overflow:hidden">
<div style="padding:0 30px;font:700 68px/1.08 P;letter-spacing:-1px">{a}<br><span style="color:#C1683A">{b}</span></div>
<img src="data:image/png;base64,{form}" style="position:absolute;left:40px;top:330px;width:640px;border-radius:14px">
<img src="data:image/png;base64,{pr}" style="position:absolute;right:40px;top:500px;width:560px;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.6)">
{brand}</div></body></html>"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for name, h, html in [("quote-form-1080x1350.png",1350,ONE.format(brand=BRAND,f=FONTS,h=1350,a=A,b=B,img=FORM_T)),
                              ("quote-form-1080x1080.png",1080,ONE.format(brand=BRAND,f=FONTS,h=1080,a=A,b=B,img=FORM_S)),
                              ("quote-form-and-printed-1080x1350.png",1350,TWO.format(brand=BRAND,f=FONTS,a=A,b=B,form=FORM_SIDE,pr=PRINT)),
                              ("end-of-year-break-1080x1350.png",1350,TWO.format(brand=BRAND,f=FONTS,a="Time for a well-earned break.",b="Next year, quote quicker.",form=FORM_SIDE,pr=PRINT))]:
            pg = await br.new_page(viewport={"width":1080,"height":h}); await pg.set_content(html); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(H/name)); await pg.close()
        await br.close()
asyncio.run(main())
