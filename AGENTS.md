# Thiệp Noel — rules for agents

- The product is one self-contained file: `card.html` (HTML/CSS/JS inline, no build, no npm).
- Only external resource allowed: Google Fonts. No new libraries or CDNs.
- The design is approved (concept L, `mockups/v3/img/l-lighttree.png`): do not change layout, colors, copy or the interaction flow unless a task says so.
- The recipient name from `?to=` must only ever be written with `textContent`.
- Keep `prefers-reduced-motion` support and Vietnamese diacritics intact.
- Gate: `python3 tests/check_card.py` must pass.
