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

# background music: same block in every card, every bar adds up to its meter
blocks = {p: re.search(r"// background music:.*?</script>", (ROOT / p).read_text(encoding="utf-8"), re.S) for p in PAGES}
if not all(blocks.values()) or len({m.group() for m in blocks.values()}) != 1:
    errors.append("music block missing or different between cards")
else:
    songs = re.findall(r"(\w+): \[(\d), \d+, '([^']+)',\s*'([^']+)'\]", blocks["card.html"].group())
    if len(songs) != 3: errors.append("expected 3 songs")
    for name, meter, tune, chords in songs:
        bars = tune.split("|")
        if len(bars) != len(chords.split()): errors.append(f"{name}: {len(bars)} bars but {len(chords.split())} chords")
        for i, bar in enumerate(bars, 1):
            if sum(float(n.split(":")[1]) for n in bar.split()) != int(meter): errors.append(f"{name}: bar {i} is off the beat")

if errors:
    print("FAIL\n- " + "\n- ".join(errors)); sys.exit(1)
print("PASS", ", ".join(PAGES))
