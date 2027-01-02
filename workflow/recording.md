# Recorder, sharpness and the subject light: measured settings

How to record: `scripts/roblox/record.py`, nothing else (`RULES.md` 10).

From the Star Gap fix, 2026-12-14. How to light a scene is the `lighting` skill; this file is only settings and DSR steps.

Approved by zaiyh on the DSR test sheets:
STRONG ON CHARACTER light and 1x smoothing.
Sheets:
- `renders/star-gap/fixtest_brightness_aim.jpg`: the four light versions next to Old Souls
- `renders/star-gap/fixtest_brightness_dsr.jpg`: the first DSR sheet
- `renders/star-gap/fixtest_edges.jpg`: edges
Why it was needed: `archive/v1/lab/star-gap-fix-research.md`, and the top entry of `archive/v1/lab/lessons.md`.

## What was wrong (Star Gap final, measured)
- **Too dark.**
  - Subject brightness was 0.20 vs Old Souls 0.35-0.37.
  - 40% of frames had the subject under 0.15 (Old Souls: 16%).
  - Near-black area was 34% vs 16-19%.
  - Three causes:
    - The recorder grade (GAIN 0.815, GMID 1.206) halved the mids, so Studio's 0.4 came out at 0.20.
    - `useSet` cut ambient to 0.55 / OutdoorAmbient 0.7 after the mood.
    - The face fill was weak (range 16, brightness fill x 0.8 = 0.24-0.4).
- **Grainy.**
  - Edge crawl measured 0.054 (Old Souls ~0.01-0.02).
  - The Studio viewport was only 1452x645, so the capture was upscaled.
  - Frames were saved as JPEG q92 4:2:0, and Remotion encoded from JPEG q80, which left 8x8 blocks.
  - The phone copy was 1.46 Mb/s.
- **Glitchy.**
  - 53 of 96 cuts were one frame off: shot start times were not on the frame grid.
  - Re-record splices left one-frame flashes.
  - The mood took 1-4 renders to settle after a set change.
  - The star burst light came on in one frame.
  - The laugh mouth flickered at 4.5 Hz.

## The light (zaiyh's pick: STRONG ON CHARACTER)
| Setting | Old | New |
|---|---|---|
| Recorder grade REC_GAIN / REC_GMID | 0.815 / 1.206 | **1.0 / 1.0** |
| REC_BP / REC_GAMMA | 0.06 / 0.3 | 0.06 / 0.3 (same) |
| Set ambient after the mood | Ambient x0.55, Outdoor x0.7 | **x1 (never cut)** |
| Face fill position | by the lens: 1-2.5 studs forward, up 3.2, right 4 | **5 studs in front of the subject**: forward `max(0.5, focus-5)`, up 2, right 2 |
| Face fill range | 16 | **9** (stops before the walls behind) |
| Face fill brightness | fill x0.8 (0.24-0.4) | **max(2.0, fill x4)** |
| Fill colour | 255,228,196 | same |

Code: `projects/star-gap/studio/build_shots.py` (the "2026-12-14 fix round" block). Copy it into the next video's build.

## Measured, 11 darkest shots (DSR on, same grade)
| Version | Subject | Subject < 0.15 | Near-black % | p99 | Blown % |
|---|---|---|---|---|---|
| Star Gap final (NOW) | 0.020 | 64% | 57.4 | 0.82 | 0 |
| + full ambient | 0.143 | 55% | 28.8 | 0.92 | 0 |
| + mid fill (range 24, max(0.6, fill x1.5)) | 0.168 | 36% | 20.1 | 0.92 | 0.01 |
| + strong fill by the lens (range 40, max(1.2, fill x2.4)) | 0.478 | 27% | 12.1 | 0.92 | 0 |
| **+ STRONG ON CHARACTER (chosen)** | 0.254* | 36% | 21.6 | 0.92 | 0.02 |
| Old Souls | 0.459 | 17% | 16.0 | 0.94 | 0.45 |

\* The subject box includes the wall behind the character. The wall stays dark on purpose, so the number reads lower
than what the eye sees. zaiyh picked it by eye: "strong" bleached the walls (the baker's wall went white).

Still dark in every version: wide night street shots and the mayor close-up. They need set lights (lamps, windows), not
more face fill. Light those sets when building them.

Targets for the next video: subject brightness >= 0.30, at most 20% of frames with the subject under 0.15, near-black
area at most 20%, and no walls bleached white behind characters. Numbers are a guide. zaiyh's eye on a sheet next to
Old Souls decides.

## Sharpness: NVIDIA DSR (do this once per PC)
Edge crawl on the same 12 frames:
| Version | Shimmer |
|---|---|
| Star Gap final | 0.054 |
| DSR + new save + 1x smoothing (REC_SS=1.0), **chosen** | 0.022 |
| DSR + 2x smoothing (REC_SS=2.0) | 0.018 |
| Old Souls | ~0.010-0.023 |

Cost: tiled capture is ~4 s a frame at the bigger viewport (it was 1.3 s). That is ~4.8 h for a 4,214-frame video at 1x,
and ~6.3 h at 2x.

### Enable DSR (the exact steps used, Dell AW2518H 1920x1080, Windows 11)
1. Right-click the desktop → **NVIDIA Control Panel**.
2. **3D Settings → Manage 3D settings → Global Settings** tab.
3. **DSR - Factors**: tick **2.25x DL**. Leave the others unticked. Click OK.
4. **DSR - Smoothness**: leave it at the default, **33%**.
5. **Texture filtering - Quality**: set it to **High quality**.
6. Click **Apply** (bottom right).
7. **Display → Change resolution**. Pick **2880 x 1620**: it's listed under "Dynamic Super Resolution", above the
   native resolutions. Leave the refresh rate as it is.
8. Click **Apply**, then **Yes** in the "Keep changes?" box within 20 seconds, or it reverts.
9. Studio may crash on the resolution change. Reopen it, then **maximize** the window (double-click the title bar).
   The 3D viewport should then be about **2412 x 1185**: check it with `workspace.CurrentCamera.ViewportSize`.
10. Reopen the place. The Studio id changes after a restart: run `list_roblox_studios` and pass the new id as
    `REC_STUDIO`, or update the default in `scripts/roblox/studio_rec.py`.

To undo: NVIDIA Control Panel → Change resolution → 1920 x 1080. Desktop text is smaller while DSR is on.

## Recorder and encode settings that go with it
- `studio_rec.py` saves frames as JPEG **q98 with no chroma subsampling**. q92 4:2:0 left 8x8 blocks.
- Record with: `REC_SS=1.0 REC_GAIN=1.0 REC_GMID=1.0 REC_BP=0.06 REC_GAMMA=0.3`, tiled, Studio maximized.
- **After a set change**, the recorder captures and throws away frames until two in a row match (`settle()`, at most 10).
- **Shot start times are snapped to the 30 fps grid** in `shot()`, so cuts land on the frame the driver switches.
- **Before the full recording**, run `scripts/roblox/cut_scan.py` on frames f0-2..f0+9 of every shot (no grade). It must
  report 0 faults. Never splice re-records after shot times change: re-record the whole video.
- **Remotion encode:** `.venv/Scripts/python.exe scripts/final_render.py <out.mp4> <props.json> --image-format=png --crf=15 --color-space=bt709`. Never a bare `npx remotion render`: it leaves 1 to 3 GB on drive C each time; the script removes its own copies.
  - The file must be tagged bt709 tv, not yuvj420p bt470bg.
  - Final: send the full 1080p through Google Drive, never only a 1.5 Mb/s phone copy. Progress clips and drafts may be low quality (`decisions.md`, 2026-12-30).
- **Bursts and flashes** ramp in over 2-3 frames (never full on in one frame).
- **Mouth swaps** (laugh, talk) stay at about 2 Hz or slower.
