# Thiệp Noel — rules for agents

- The product is self-contained single files: `card.html` (concept L) and `card-n.html` (concept N), `card-k.html` (concept K, images in `assets/k/`), `card-o.html` (concept O, images in `assets/o/`), `card-w7.html` (concept W7, images in `assets/w7/`); every card reads `?to=`, `?from=` and `?loi=` (or the same keys as base64url JSON in `#k=`, which tao-link.html writes) (custom wish, one paragraph per line, text only); `nhac` picks the music (`jingle`/`silent`/`wish`/`khong`; the music script block must stay identical in all cards, default song is `data-nhac` on the sound button); card N also reads `td` (its big title, up to 2 lines); `tao-link.html` builds links for all cards, and for W7 (`?ak=`/`dp=`/`nt=` = `day|HH:MM|place`, keep keys and defaults in sync with card-w7.html), HTML/CSS/JS inline, no build, no npm.
- Only external resource allowed: Google Fonts. No new libraries or CDNs.
- The designs are approved (`mockups/v3/img/l-lighttree.png`, `mockups/v3/img/n-snowname.png`): do not change layout, colors, copy or the interaction flow unless a task says so.
- The recipient name from `?to=` must only ever be written with `textContent`.
- Keep `prefers-reduced-motion` support and Vietnamese diacritics intact.
- Gate: `python3 tests/check_card.py` must pass.
