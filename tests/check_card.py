"""Static gate for card.html (stdlib only)."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

src = (Path(__file__).resolve().parent.parent / "card.html").read_text(encoding="utf-8")
errors = []
def need(cond, msg):
    if not cond: errors.append(msg)

HTMLParser().feed(src)  # raises on badly broken markup
need(len(src.encode()) < 100_000, "card.html must stay under 100 KB")
for meta in ('name="viewport"', 'property="og:title"', 'property="og:description"'):
    need(meta in src, f"missing meta {meta}")
need("prefers-reduced-motion" in src, "missing prefers-reduced-motion handling")
need(".get('to')" in src, "recipient name must come from ?to=")
need("innerHTML" not in src and "outerHTML" not in src and "insertAdjacentHTML" not in src
     and "document.write" not in src, "no HTML injection sinks allowed")
need(not re.search(r"<script[^>]+src=", src), "no external scripts allowed")
for text in ("Noel còn thiếu", "Kéo ánh sáng lên ngôi sao", "Có cậu là sáng hơn rồi", "Từ: Bạn của bạn"):
    need(text in src, f"approved copy missing: {text}")

if errors:
    print("FAIL\n- " + "\n- ".join(errors)); sys.exit(1)
print("PASS card.html")
