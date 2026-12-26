# Star Gap v3b vs Old Souls: every measure (2026-12-14)

Final video `out/Star Gap v3b.mp4` against `reference videos/old-souls.mp4`. Tools: look_deep.py (all 4,214 frames),
clean_measure.py, pacing.py + pacing_report.py (cuts + whisper words), ffmpeg ebur128, a caption/audio scratch script.
Side-by-side sheet: `renders/star-gap/star_gap_vs_old_souls.jpg`. Logs: `out/logs/look_deep_sg_v3b.csv`, `out/logs/pacing_sg_vs_os.json`.
These numbers are a guide, and zaiyh's eye decides (see gate-numbers-vs-eye).

## Biggest gaps (fix first)
| # | Area | Old Souls | Star Gap | Read |
|---|------|-----------|----------|------|
| 1 | Voice over music/SFX | 8.7 dB | 4.1 dB | Bed far too loud under the voice |
| 2 | Loudness | -17.2 LUFS, LRA 3.8 | -11.8 LUFS, LRA 1.5 | 5 LU louder and squashed flat |
| 3 | Dead air | 1.3 s of gaps (86% talk) | 15.6 s of gaps (75% talk) | Pauses between lines |
| 4 | Shot length median | 1.07 s | 1.40 s | Slower; last third 1.67 s vs 1.07 s, ending drags |
| 5 | Holds over 2 s | 4 | 13 | Too many long holds |
| 6 | Cuts landing in a pause | 1% | 13% | We cut in silence, he cuts on words |
| 7 | Mid brightness (luma p50) | 0.32 | 0.20 (0.61x) | Picture sits dark |
| 8 | Near-black area | 6.9% | 12.7% | Big black areas |
| 9 | Top vs bottom brightness | 0.87 | 0.54 | Dark ceilings and night skies on top |
| 10 | Sky in frame | 13% | ~0% | Almost never shows open sky |
| 11 | Subject vs background brightness | 1.10 | 0.99 | Subject not lit above the set |
| 12 | Subject-background colour distance | 10.6 | 7.1 (0.68x) | Brown on brown, subject blends in |
| 13 | Colourfulness | 0.29 | 0.21 | One warm cast; shadows 2x too warm |
| 14 | Small bright lights | 51 | 23 | Half the sparkle/practicals |
| 15 | Grain in flat areas | 0.79 | 0.40 | Walls read as plastic |
| 16 | Edge density / background fine detail | 5.8% / 5.6 | 4.3% / 4.7 | Softer, less texture |
| 17 | Hook 0-3.5 s | 3 shots, 1 place, 1 rule sentence | 4 shots, 3 subjects | Slideshow start (see old-souls-pacing) |
| 18 | Encode colour tags | bt709 tv range | yuvj420p full range, bt470bg | Phones/YouTube may shift blacks; encode bt709 tv |

## Close to Old Souls (keep)
- Saturation 1.01x, contrast 0.95x, hue mix (main hue 0.49 vs 0.46), vignette, centring of interest (0.50/0.50).
- Actor motion 0.88x, moving area 0.88x, camera zoom 1.02x.
- Shot mix W27 F35 M21 C4 I13 vs his ~W25 F30 M20 I15 C10 (fewer close-ups than him).
- Words per shot 5 and shots per sentence 2.0 (same), cuts after sentence ends 56% vs 50%.
- Captions: same place (centre y 0.678) and same height (~33 px at 960 tall), one word at a time.
- Background edge density 0.99x, subject/background contrast 1.01x.

## Smaller differences
- Camera: he keeps a steady ~4 deg tilt (we sit level, 0.6 deg) but our camera rolls 5x more within a shot; pan 0.78x.
- Bloom 1.34x and focus spread 2.25x (more glow, more blur outside the centre).
- Pace 201 wpm vs 268 (our chosen 205 wpm; see voice-pace-205), length 140.5 s vs 171.9 s.
- His copy is a 360p re-upload: his sharpness/grain numbers carry compression; ref_compare.py separates style from that.

## Not measured by numbers
Story/script, set and prop quality, face expressions, animation feel, music choice. Judge these by eye against the sheet.
