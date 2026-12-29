---
title: YouTube banner
tags:
  - branding
---

# RIstudios YouTube banner

Approved by zaiyh on 2026-12-29 ("i like it").

- **Upload this one:** `Ristudios-YouTube-banner-small.jpg` (2560x1440, under 1 MB). YouTube's limit is 6 MB.
- Full quality: `Ristudios-YouTube-banner.png` (2560x1440, about 4 MB).
- Name and character stay inside the middle 1546x423 px, the part phones show.
- Look: galaxy, "RISTUDIOS" in Lilita One with RI in gold, blocky astronaut in the style of the shorts.
- zaiyh rejected the first character (shiny, rounded toy look): "the art style doesnt match my channel at all". Match the shorts: sharp R6 blocks, shaggy layered hair, big drawn anime face, painted cloth.

## Changing it
`source/banner.html` is the layout, with the text live and each layer its own picture.
`bg.py` paints the galaxy; `scene.html` + `hero2.js` model the astronaut and planets (`shot2.py`, `shot.py` render them).
They need the npm packages `three` and `@fontsource/lilita-one` in `source/node_modules`, Archivo Black saved as `source/ab.ttf`, and Python with Playwright, Pillow, NumPy and SciPy.
