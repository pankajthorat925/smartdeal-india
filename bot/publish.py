
import json
import html
from pathlib import Path
from datetime import date

root = Path(__file__).resolve().parents[1]
products = json.loads((root / "products.json").read_text())
page = root / "index.html"

cards = []

for p in products:
    if not p.get("active", True):
        continue
    if p.get("expires") and date.fromisoformat(p["expires"]) < date.today():
        continue

    title = html.escape(p.get("title", "Deal"))
    price = html.escape(p.get("price", "Check price"))
    url = html.escape(p.get("url", ""), quote=True)

    cards.append(f"""
    <div style="border:1px solid #ddd;padding:15px;border-radius:12px">
      <h3>{title}</h3>
      <p>{price}</p>
      <a href="{url}" target="_blank" rel="nofollow sponsored">
        View Deal
      </a>
    </div>
    """)

section = """
<h2>Latest Deals</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:15px">
""" + "".join(cards) + "</div>"

text = page.read_text(encoding="utf-8")
start = "<!-- SMARTDEAL:START -->"
end = "<!-- SMARTDEAL:END -->"

if start in text and end in text:
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    text = before + start + section + end + after
else:
    text = text.replace("</body>", start + section + end + "</body>")

page.write_text(text, encoding="utf-8")
print("SmartDeal updated!")
