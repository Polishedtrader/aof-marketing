import asyncio
from playwright.async_api import async_playwright
ICON='''<svg viewBox="0 0 100 100" width="{s}" height="{s}"><rect x="4" y="4" width="92" height="92" rx="20" fill="#fff" stroke="#0A0A0A" stroke-width="5"/>
<rect x="22" y="14" width="26" height="70" rx="6" fill="#1b1b1b"/><rect x="26" y="20" width="18" height="16" rx="2" fill="#f3f3f3"/>
<rect x="29" y="52" width="12" height="12" rx="2" fill="#E1662B"/><rect x="31" y="70" width="8" height="8" rx="2" fill="#555"/>
<line x1="50" y1="32" x2="84" y2="32" stroke="#E1662B" stroke-width="4" stroke-dasharray="5 4"/><circle cx="50" cy="32" r="3.5" fill="#E1662B"/>
<line x1="86" y1="24" x2="86" y2="40" stroke="#E1662B" stroke-width="3"/></svg>'''
def html(dark):
    fg = '#fff' if dark else '#0A0A0A'; sub = '#CFCAC2' if dark else '#555'
    return f'''<html><body style="margin:0;background:transparent"><div id="l" style="display:inline-flex;align-items:center;gap:26px;padding:10px">
{ICON.format(s=150)}<div><div style="font:800 118px/1 Poppins;letter-spacing:-2px;color:{fg}">Measure<span style="color:#C1683A">Flow</span></div>
<div style="font:600 40px Poppins;letter-spacing:22px;color:{sub};margin-top:10px;padding-left:6px">ECOSYSTEM</div></div></div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1400,"height":400})
        for name,dark in [("measureflow-ecosystem-logo-on-dark",True),("measureflow-ecosystem-logo-on-light",False)]:
            await pg.set_content(html(dark)); await pg.wait_for_timeout(300)
            await pg.locator('#l').screenshot(path=f"{name}.png", omit_background=True)
        await pg.set_content(f'<html><body style="margin:0;background:transparent"><div id="i" style="display:inline-block">{ICON.format(s=512)}</div></body></html>')
        await pg.locator('#i').screenshot(path="measureflow-icon.png", omit_background=True)
        await b.close()
asyncio.run(main())
