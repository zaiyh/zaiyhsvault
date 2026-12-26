# Star Gap: dark / grainy / glitchy, root causes (research 2026-12-14, nothing changed yet)

Scratch scripts from the research: C:\Users\isaia\AppData\Local\Temp\claude\s\004329976272\scratchpad (curve.py, sim.py,
shotluma.py, measure.py, viz.py, cut.py, settle.py). Evidence image: renders/star-gap/grain_edge_crawl_vs_old_souls.png.

## Dark
- Cause: studio_rec.py polish() grade (GAIN 0.815, GMID 1.206, knees at 0.7/0.85), frozen 2026-12-13 on the bright
  daylight living room, used unchanged on night sets. Studio 0.4 -> 0.20 out; Studio white tops at 0.83. Every Studio-side
  brightening (DARK EV table, GLOBAL_EV +0.4, tune_check) was capped by this curve: that is the loop.
- Fix: REC_GAIN=1.0, REC_GMID=1.0 (env overrides; black point, knees, warmth, saturation kept). Simulated: subject 0.20 ->
  0.35 (Old Souls 0.37), subj<0.15 40% -> 20% (OS 16%), p99 0.80 -> 0.92 (OS 0.94), blown 0.2% (OS 0.1-0.5%).
- Still short: underday (deck blocks the sun, useSet cuts ambient, Shots.lua:386) 0.15; reveal 0.14 (mostly sky).

## Grainy
- Cause: edge crawl, not noise. REC_SS=1.0 = one sample per pixel, no anti-aliasing; shimmer 0.02-0.05 vs OS 0.01-0.02,
  same before and after encode. Second: JPEG q92 4:2:0 frames + Remotion JPEG q80 default = 8x8 blocking (1.18-1.29 vs ~1.0).
- Viewport 1452x645 caps real supersampling at ~1.3x; 2x needs a >=2225 px wide viewport or extra yaw tiles (~4 s/frame).
- Fix: SS 1.3 (or 2x), frames saved PNG, Remotion --image-format=png --crf=15 --color-space=bt709, full 1080p by Drive.

## Glitchy
- Off-by-one: driver picks shot by T >= t0 (Shots.lua:1922), cut list rounds (Shots.lua:1919): 53 of 96 cuts disagree.
  Re-record splices on those frames left one-frame flashes of the old shot at 690, 1195, 1701, 1907, 2199, 4033
  (video_check masks +-1 frame at cuts so it never saw them). Fix: snap t0 to the frame grid in shot() (Shots.lua:1033).
- Late light: underday mood (ClockTime 10 + clouds) needs ~3-4 renders to settle; recorder captures at once (650, 1310).
  Fix: after a mood change, capture and discard until two captures match.
- Burst light at full strength in one frame (23): 2-3 frame attack. Laugh mouth swaps at 4.5 Hz (1886-1903): ~2 Hz.
- Static shots: lenses moving 0.8-1 stud at 12-27 studs (A45 A46 A48 + 15 more). Fix: flag on-screen travel < 3%/s before recording.
- Splices: one full re-record after the fixes, no mixing of recording runs.
