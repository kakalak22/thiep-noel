"""Static gate for the card pages (stdlib only)."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# approved copy that must survive in each page
PAGES = {
    "card.html": ("Noel còn thiếu", "Kéo ánh sáng lên ngôi sao", "Có cậu là sáng hơn rồi", "Từ: Bạn của bạn"),
    "card-n.html": ("vui nhé", "Chạm để gửi tuyết xuống", "Đọc lời chúc", "Từ: Bạn của bạn"),
    "card-k.html": ("Có một mùa Noel", "Kéo nhẹ quả cầu", "Đọc lời chúc", "Từ: Bạn của bạn"),
    "card-w7.html": ("Để dành", "Chạm một ô đã khoanh để mở lời hẹn.", "Chọn lại lời hẹn", "Sao chép lời nhắn"),
    "card-o.html": ("Noel này,", "Kéo đuôi nơ xuống", "Noel vui nhé", "Đọc lời chúc", "Từ: Bạn của bạn"),
}
errors = []
for page, copy in PAGES.items():
    src = (ROOT / page).read_text(encoding="utf-8")
    def need(cond, msg):
        if not cond: errors.append(f"{page}: {msg}")
    HTMLParser().feed(src)  # raises on badly broken markup
    need(len(src.encode()) < 100_000, "must stay under 100 KB")
    for meta in ('name="viewport"', 'property="og:title"', 'property="og:description"'):
        need(meta in src, f"missing meta {meta}")
    need("prefers-reduced-motion" in src, "missing prefers-reduced-motion handling")
    need(".get('to')" in src, "recipient name must come from ?to=")
    need(not any(k in src for k in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write")),
         "no HTML injection sinks allowed")
    need(not re.search(r"<script[^>]+src=", src), "no external scripts allowed")
    for text in copy:
        need(text in src, f"approved copy missing: {text}")

if errors:
    print("FAIL\n- " + "\n- ".join(errors)); sys.exit(1)
print("PASS", ", ".join(PAGES))
