"""Practice quote links (brief: strategy/briefs/2026-12-17-practice-quote-links.md).
Usage: python3 campaign/practice_links.py [END YYYY-MM-DD]  -> reports/practice-quote-links.md
Builds a watermarked, letterheaded practice-quote link for every business already emailed."""
import csv, json, base64, sys, re
from urllib.parse import quote
END = sys.argv[1] if len(sys.argv) > 1 else "2027-02-12"
CONTACT = "Paul at MeasureFlow, 0412 706 791"
def png(u):
    if re.search(r"\.(png|jpe?g)(\?|$)", u, re.I) or "/.netlify/images" in u: return u
    return "https://officeflow.measureflow.com.au/.netlify/images?url=" + quote(u, safe="") + "&w=800&fm=png"
def link(name, logo, site):
    d = {"n": name, "l": png(logo), "w": site, "x": END, "c": CONTACT}
    k = base64.urlsafe_b64encode(json.dumps(d, separators=(",", ":")).encode()).decode().rstrip("=")
    return "https://officeflow.measureflow.com.au/quote/?try=standard&k=" + k
contacts = {r["to"].lower(): r for r in csv.DictReader(open("campaign/contacts.csv"))}
rows = []
for q in csv.DictReader(open("campaign/queue.csv")):
    if q["status"] not in ("sent", "replied"): continue
    c = contacts.get(q["to"].lower())
    if not c or not c["logo"]: continue
    rows.append((q["n"], c["business"], link(c["business"], c["logo"], c["site"])))
with open("reports/practice-quote-links.md", "w") as f:
    f.write(f"# Practice quote links\n\nOne per business already emailed. Their name and logo on the letterhead, watermarked PRACTICE QUOTE, nothing saved. Works until {END}; after that it says to contact {CONTACT}.\nBest on a laptop or iPad. Opens are NOT tracked yet (needs the tracked short link in MeasureFlow CRM - see the brief).\nRebuild: `python3 campaign/practice_links.py <end date>`\n\n| n | Business | Practice quote link |\n|---|---|---|\n")
    for n, b, l in rows: f.write(f"| {n} | {b} | {l} |\n")
print(len(rows), "links")
