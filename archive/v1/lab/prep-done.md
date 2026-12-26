# Prep done (2026-12-13)

The PREP CHAT in lab/MASTER-PROMPT.md, plus the look work zaiyh asked for after it. Stopped at the parent session's
one-hour cap so the next video can start. What's built, where, the frozen settings, and the open gaps.

## Built
- **Camera kit** `library/camera/OSCam.lua` (+ README): wide, push, ots, jump, travel; level camera (roll <= 1.5 deg,
  pitch <= 6 deg); face tests; foreground pieces. **Lens at chest/neck height, tight lens** (full fov 38, waist 36,
  close 32): on screen head/torso 0.57 and legs/torso 0.94 vs Old Souls 0.65 / 0.93 (was 0.43 / 1.43).
- **R6 actions** `library/actions/` (about 15, tested in library/test/action_shots.lua).
- **First set built the new way** `library/sets/living_room/build.luau` (+ README): real materials (fabric, carpet, wood,
  brick), smooth painted walls, two PointLights per lamp, string lights at head height spaced >= 0.9 studs, story signs.
- **Measuring tools** (scripts/roblox):
  - `ref_compare.py`: his five videos side by side; style vs compression.
  - `look_deep.py`: 40 measures vs his 1080p videos (camera motion still vs Old Souls).
  - `look_check.py`: picture gate vs his 1080p videos.
  - `tune_check.py`: the 14-target tuning gate. Every target must PASS on 6 stills before any full recording.
  - `tune_search.py` / `tune_apply.py`: search the recorder settings on raw frames (REC_POLISH=0), at FULL size.
  - `clean_measure.py`: subject vs background separation and colour tie.
  - `anime_faces.py`: expressive faces in his style (happy, worried, scared, angry x rest/mid/wide talk).
- **Recorder** `studio_rec.py`: pins Studio EditQualityLevel to 21 on every recording (it was Automatic).

## References
- Picture targets: his three 1080p videos (`reference videos/os-ghost-1080`, `os-hexed-1080`, `os-skins-1080`).
- Old Souls (`old-souls.mp4`) and `os-stitched-360`: 360p only. Use them for pacing, camera, shot mix and the eye check.
  Their compression faked softness, smoothness and extra little lights (lab/old-souls-deep-look.md, "1080p references").

## Frozen settings (default set recipe and grade)
**Recorder look (studio_rec.py defaults now):** GAIN 0.815, COOL 0.007, LIFT 0, BP 0.052, GAMMA 0.099, GBP 0.006,
GMID 1.206, GWARM 0.032, GSAT 0.002, GSOFT 0.81, SOFT off, vignette off, EditQualityLevel 21. Found by tune_search on
the living room at full size. tune_check: **11/14 PASS**. Values: blacks 5.6%, p50 0.35, p95 0.72, contrast 0.247,
saturation 0.49, grain 0.60, edges 5.1%, flat 48%, local contrast 0.105, sharpness 0.92x, detail 0.90x. Round 0 was 3/14.
Re-run tune_check on each new set's 6 stills. If a set misses, tune with REC_* env overrides; don't edit the defaults.

**Set recipe (library/sets/living_room is the example):**
- Real materials on furniture, floor, rug and props; smooth painted walls; no wallpaper stripes.
- One mood per set. Neutral ColorCorrection tint and 0 contrast. Ambient about (48, 46, 46).
- Exposure about -1.4 for a lamp-lit night interior. Warm face key (255, 228, 204) at 0.8; a backlit shot gets its own
  fill 2.2 and exposure +0.4.
- Every lamp gets two PointLights (bright and short, plus 0.3x brightness at 3x range).
- String lights at head height behind the actors, bulbs 0.35 studs at least 0.9 studs apart.

**Camera:** OSCam M.SIZES as above. Stage actors facing the set's open side; put the lens on the side a gesture turns the head.

**Faces:** his-style faces from scripts/roblox/anime_faces.py (assets/roblox/animefaces). Uploaded:
- happy 0/1/2 = 85686454539702, 132596075782003, 89650147068995
- worried 0/1/2 = 86792006689931, 90584049002233, 127747607216282

Wiring example: library/test/set_shots.lua `aface()`, turned on by the workspace attribute AnimeFaces.

## Open gaps (follow-ups)
- **Little lights 11 vs his 40-70, top whites 0.81 vs 0.84+.** The grade's 0.815 gain dims Neon bulbs below "bright". Fix
  in the set, not the grade: brighter or bigger practicals, or a grade that keeps highlights while darkening the rest.
- **Faces:** resting mouths too small, eyes a bit sticker-like, decal edges blocky (use sharp face cards,
  know-how "Faces"). Scared and angry faces are drawn but not uploaded; the angry eyelid cut doesn't draw yet.
- **Hair:** two catalog hairs tried on K1, both rejected (they hide the eyes, or have eyes built in). Pick hair that sits
  above the eyes, using catalog_sheet.py with TYPES=8,41. Catalog face search returns HTTP 400 for category 4/13.
- **"Cleaner":** subject/background separation already matches his (0.96x). Measured differences: background colour
  variety 0.68x his, background edges 1.24x. By eye, classic shirt textures stair-step when the tighter lens magnifies
  them. Not measured yet: face light, shadow softness, a numeric jaggies test.
- Living room full recording with the frozen settings not made (stills only, by the 1-hour cap).
- Prep clip (renders/prep_kit_vs_oldsouls.mp4) was sent before all this; zaiyh's yes on it is still open.
