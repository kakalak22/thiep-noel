# Task: Harden the Christmas card (card.html) for real phones

## Context

`card.html` is a finished, approved single-file Christmas card (concept L in
`mockups/v3/concepts.md`, look in `mockups/v3/img/l-lighttree.png`). A friend
opens it from a social-media link, usually on a phone (iOS Safari, Android
Chrome, in-app browsers of Facebook/Messenger/Zalo). The recipient name comes
from `?to=`. Flow: intro → drag the light (or press "Thắp sáng") up the tree →
star lights → wish appears. "Đọc lời chúc" skips to the wish, "Xem lại" replays.

Do NOT redesign. Fix only real defects, keeping the approved layout, colors,
copy and flow.

## Ordered plan

1. Read `card.html` and `AGENTS.md`.
2. Check and fix, where actually broken:
   - Touch: dragging must not scroll/bounce the page or trigger pull-to-refresh
     on iOS Safari and Android Chrome; pointer capture released correctly.
   - Viewport: `100dvh` fallback for browsers without `dvh`; layout with the
     iOS address bar shown/hidden; landscape phone (e.g. 844x390) must not
     overlap the title, tree and controls.
   - Audio: AudioContext created/resumed only inside the "Bật tiếng" click;
     no errors when Web Audio is unavailable.
   - Names: long names (40 chars), names with emoji or many diacritics,
     empty `?to=` → still readable, wraps, no overflow.
   - Reduced motion: page goes straight to the static final state and stays
     readable; no running rAF work beyond what is needed.
   - Performance: no per-frame allocations that grow unbounded (trail array,
     projections); canvas sized with devicePixelRatio ≤ 2.
   - Accessibility: buttons reachable by keyboard, focus moves to the wish
     heading when it appears, sound button state announced.
3. Keep `python3 tests/check_card.py` passing.

## Allowlist

```
card.html
```
