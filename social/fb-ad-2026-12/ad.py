import asyncio, base64
LOGO="data:image/png;base64,"+base64.b64encode(open("/home/claude/aof-marketing/brand/measureflow-ecosystem-logo-on-dark.png","rb").read()).decode()
from playwright.async_api import async_playwright
FOLDERS=["Quotes","Orders","Cutting lists","Variations","Install dates","Client calls","Trade texts"]
STEPS=[("Enquiry in, job numbered","Office Flow"),("Site measure & sketch","Measure"),("Two concepts rendered","Render AI"),
       ("Contract signed online","Office Flow"),("Factory & install booked","Office Flow"),("Job posted to socials","Studio"),("90-day care visit","CabinetCare")]
def page(W,H,tall):
    folders="".join(f'<div class="f" style="transform:rotate({(-1)**i*(1.5+i%3)}deg);margin-left:{(i%3)*14}px"><span>{t}</span></div>' for i,t in enumerate(FOLDERS))
    steps="".join(f'<div class="st"><i></i><b>{a}</b><em>{b}</em></div>' for a,b in STEPS)
    head_sz = 64 if tall else 38
    return f"""<html><head><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
background:radial-gradient(circle at 80% 20%,#3a2416 0%,#0A0A0A 55%);position:relative}}
.lg{{height:{90 if tall else 62}px;width:auto;display:block;align-self:flex-start}}
.brand{{display:flex;align-items:center;gap:14px}}
.ic{{width:52px;height:52px;border-radius:12px;border:3px solid #fff;display:flex;align-items:center;justify-content:center;font:800 22px Poppins}}
.wm{{font:800 34px/1 Poppins}} .wm span{{color:#C1683A}} .eco{{font:600 12px Inter;letter-spacing:6px;color:#CFCAC2;margin-top:4px}}
h1{{font:800 {head_sz}px/1.04 Poppins;letter-spacing:-1.5px}} h1 span{{color:#C1683A}}
.sub{{font:500 {24 if tall else 20}px/1.35 Inter;color:#E8E2D9}}
.f{{width:250px;height:46px;background:#E9E1D3;border-radius:4px 10px 4px 4px;margin-top:-6px;box-shadow:0 6px 14px rgba(0,0,0,.5);
position:relative;border:1px solid #bfb39f}}
.f span{{position:absolute;left:14px;top:10px;font:700 17px Inter;color:#3b2f22;background:#fff;padding:2px 10px;border-radius:3px;border:1px solid #cfc3ad}}
.paper .lab{{font:700 15px Inter;letter-spacing:3px;color:#ff8a65;text-transform:uppercase;margin-bottom:16px}}
.phone{{width:300px;background:#141414;border:3px solid #3a3a3a;border-radius:34px;padding:18px 16px;box-shadow:0 20px 50px rgba(0,0,0,.6)}}
.ph-h{{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}}
.ph-h b{{font:700 17px Poppins}} .ph-h small{{font:600 11px Inter;color:#C1683A}}
.st{{display:flex;align-items:center;gap:9px;padding:8px 0;border-top:1px solid #2a2a2a}}
.st i{{width:12px;height:12px;border-radius:50%;background:#C1683A;flex:none}}
.st b{{font:600 13px Inter;flex:1}} .st em{{font-style:normal;font:600 10px Inter;color:#CFCAC2;border:1px solid #444;border-radius:10px;padding:2px 7px}}
.arrow{{font:800 64px Poppins;color:#C1683A}}
.eco-row{{display:flex;justify-content:space-between;gap:10px}}
.eco-row div{{flex:1;border-top:3px solid #C1683A;padding-top:10px}}
.eco-row b{{display:block;font:700 {19 if tall else 16}px Poppins}} .eco-row span{{font:500 {14 if tall else 12}px Inter;color:#B9B2A8}}
.cta{{display:inline-block;background:#C1683A;color:#fff;font:700 {24 if tall else 19}px Poppins;padding:14px 26px;border-radius:12px}}
.tick{{font:600 {19 if tall else 16}px Inter;color:#E8E2D9;line-height:1.7}} .tick b{{color:#C1683A}}
</style></head><body>{{BODY}}</body></html>"""
def tall_body():
    return """<div style="padding:80px 64px 0">
<img class="lg" src="@@LOGOSRC@@">
<h1 style="margin-top:60px">$500K CNC in the factory.<br><span>Paper job folders in the office.</span></h1>
<p class="sub" style="margin-top:20px;max-width:900px">Your machines are state of the art. Bring the office up to match: one system from first enquiry to five-star review.</p>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:64px;zoom:1.13">
 <div class="paper"><div class="lab">The office today</div>FOLDERS</div>
 <div class="arrow" style="font-size:90px">&rarr;</div>
 <div><div class="paper"><div class="lab" style="color:#C1683A">With AI Office Flow</div></div>PHONE</div>
</div>
<div class="eco-row" style="margin-top:80px">
 <div><b>AI Office Flow</b><span>Enquiries, quotes, jobs</span></div>
 <div><b>Measure &amp; Render AI</b><span>Site measure, concepts</span></div>
 <div><b>CabinetCare</b><span>Aftercare &amp; returns</span></div>
 <div><b>Studio</b><span>Markets your finished jobs</span></div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:56px">
 <div class="tick"><b>&#10003;</b> Your logo on your customers' phones &nbsp; <b>&#10003;</b> Built by a kitchen maker of 25 years</div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:34px">
 <div class="cta">Book a 15-minute look &rarr;</div><div style="font:500 18px Inter;color:#B9B2A8">ecosystem.measureflow.com.au</div>
</div></div>"""
def wide_body():
    return """<div style="display:flex;height:100%;padding:38px 46px;gap:34px">
<div style="flex:1.15;display:flex;flex-direction:column">
 <img class="lg" src="@@LOGOSRC@@">
 <h1 style="margin-top:26px">$500K CNC in the factory.<br><span>Paper job folders in the office.</span></h1>
 <p class="sub" style="margin-top:14px">One system from first enquiry to five-star review. Your logo on your customers' phones.</p>
 <div class="eco-row" style="margin-top:auto">
  <div><b>AI Office Flow</b><span>Enquiries &amp; jobs</span></div>
  <div><b>Measure &amp; Render</b><span>Survey &amp; concepts</span></div>
  <div><b>CabinetCare</b><span>Aftercare</span></div>
  <div><b>Studio</b><span>Marketing</span></div>
 </div>
 <div style="display:flex;align-items:center;gap:18px;margin-top:22px"><div class="cta">Book a 15-minute look &rarr;</div>
 <div style="font:500 14px Inter;color:#B9B2A8">Built by a kitchen maker<br>of 25 years</div></div>
</div>
<div style="flex:1;display:flex;align-items:center;gap:14px">
 <div class="paper" style="transform:scale(.78);transform-origin:left center;width:200px"><div class="lab">Today</div>FOLDERS</div>
 PHONE
</div></div>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,W,H,tall in [("ad-1080x1350",1080,1350,True),("ad-1200x628",1200,628,False)]:
            folders="".join(f'<div class="f" style="transform:rotate({(-1)**i*(1.5+i%3)}deg);margin-left:{(i%3)*14}px"><span>{t}</span></div>' for i,t in enumerate(FOLDERS))
            steps="".join(f'<div class="st"><i></i><b>{a}</b><em>{c}</em></div>' for a,c in STEPS)
            phone=f'<div class="phone" style="{"" if tall else "transform:scale(.82);transform-origin:right center"}"><div class="ph-h"><b>Job 1043 &middot; Mitchell</b><small>YOUR LOGO HERE</small></div>{steps}</div>'
            body=(tall_body() if tall else wide_body()).replace("FOLDERS",folders).replace("PHONE",phone).replace("@@LOGOSRC@@",LOGO)
            pg=await b.new_page(viewport={"width":W,"height":H})
            await pg.set_content(page(W,H,tall).replace("{BODY}",body)); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{name}.png"); await pg.close()
        await b.close()
asyncio.run(main())
