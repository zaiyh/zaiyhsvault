# Old Souls deep look analysis (2026-12-13)

zaiyh: "measure everything ... figure out what else we can do". Animation is judged good; this is everything else.

**Tool:** `scripts/roblox/look_deep.py <our frames>` measures 40 things on Old Souls and on our frames and flags
every line outside 0.8-1.25x. Old Souls frames: `out/ref/deep/` (the whole 172 s video: 344 stills at 2 fps, 5156
motion frames). Captions are masked out of both. Ours: the prep kit test clip (`out/kit/final2s`, village + Gran's
home, day, 423 frames). CSV: `out/logs/look_deep_kit.csv`.

Caveat: our sample is two daylight sets; his video is ~25 sets, a third of it at night. The grade, material and
camera findings do not depend on that; the sky and night numbers partly do.

## Numbers (medians per frame)

| group | measure | Old Souls | ours | ours/OS |
|---|---|---|---|---|
| grade | black point (luma p1 / p5) | 0.002 / 0.009 | 0.016 / 0.074 | **7-8x too high** |
| grade | crushed-black pixels % | 7.6 | 0.75 | **0.10x** |
| grade | blown-white pixels % | 0.014 | 0.35 | **25x** |
| grade | mid grey (luma p50) | 0.40 | 0.50 | 1.25 |
| grade | warmth R-B | 0.130 | 0.020 | **0.15x** |
| grade | highlight warmth / shadow warmth | 0.23 / 0.03 | 0.10 / 0.07 | warm highlights + neutral shadows; ours the other way round |
| grade | green-magenta tint | -0.007 | +0.015 | ours slightly green |
| grade | saturation mean / p90 | 0.58 / 1.00 | 0.48 / 0.79 | **he has fully saturated colour, we never do** |
| grade | main hue share / hue entropy | 0.50 / 2.03 bits | 0.39 / 2.50 bits | **one colour mood vs a mixed palette** |
| grade | contrast (luma std), colourfulness | 0.264, 0.249 | 0.263, 0.251 | match |
| light | vignette (corner/centre) | 1.01 (none) | 0.65 | **we add one, he has none** |
| light | small bright blobs (lamps, windows, sparks) | 70 | 39 | **0.56x** |
| light | local contrast, bloom ring, haze | 0.112, 1.13, 1.01 | 0.113, 1.12, 1.13 | match |
| detail | grain in flat areas (x1000) | 0.47 | 0.87 | **1.86x** |
| detail | edge density % | 3.7 | 4.9 | **1.33x** |
| detail | flat area %, detail falloff slope | 52, -3.34 | 47, -2.98 | close |
| depth | background edges / subject edges | 0.54 | 0.46 | match (the Studio/post softening already does it) |
| framing | interest centre x, y | 0.50, 0.52 | 0.50, 0.53 | match |
| framing | vertical-line tilt (keystone + roll) | 1.9 deg | 6.8 deg | **3.6x** |
| camera | zoom rate %/s (all frames) | 3.8 | 6.1 | **1.6x** |
| camera | pan px/frame, roll deg/s | 0.56, 0.05 | 0.84, 0.14 | **1.5x, 3x** |
| acting | moving-subject motion, moving area % | 1.78, 44 | 2.18, 47 | match (animation is fine) |

Per-frame shares (how often):

| | Old Souls | ours |
|---|---|---|
| frames showing >5% sky | 22% | 46% |
| dark / night frames (median luma < 0.3) | 35% | 0% |
| warm frames / cool frames | 56% / 18% | 40% / 31% |
| one-colour frames (main hue > 60%) | 30% | 16% |
| frames with 50+ visible little lights | 62% | 25% |

## By eye (28 frames across the video + detail crops; ours: the kit clip)

- **Sets:** almost all interiors or night (nursery, birthday room, office, station, airlock, space, night street).
  A wall or a dark sky is always close behind; daylight sky is rare. A new set for nearly every story beat.
- **Light is the look:** one coloured mood per set (gold nursery, purple night, red-pink chamber, steel-blue
  station), lamps, ceiling panels, windows and screens visible IN the frame, warm key on faces, real black shadows.
- **Materials:** smooth, clean, painted surfaces (SmoothPlastic look) with chunky bevelled props; texture only on
  big floors (tiles, diamond plate). Our village is 65% textured materials (Wood 262 parts, Brick 183, Slate 166,
  Grass 166 vs SmoothPlastic 221): that is the grain and edge excess.
- **Avatars:** big bold faces that read at phone size (thick black eyes and mouth, tears streaming when crying),
  hair that sits above the eyes, saturated colour (orange hair, black suits, blue ties, red sweaters with a
  pattern). Ours: a small thin face, hair hanging over the eyes, muted olive/beige/brown clothes.
- **Story props and signs** near the lens in most frames (name plate, plaque, maps, a clock, bunting); ours are
  generic barrels, crates and bushes.
- **Effects:** glowing orbs, sparks, light streaks in emotional and action beats; stars and planets in space.
- **Camera:** level. Verticals stay upright; he rarely rolls. Many shots barely move; ours push every shot.

## What to do (ranked by how far off and how cheap)

1. **Grade (cheap, studio_rec polish):** black point down until 6-8% of pixels crush; no vignette; warm the
   highlights (+0.1 R-B above luma 0.7), keep shadows neutral, take out the green; let saturated colours reach
   full saturation (sat p90 -> 1.0); stop whites clipping (blown 0.35% -> 0.02%). Targets are the Old Souls column.
2. **One colour mood per set (Studio light):** pick the mood colour, light with it (ClockTime, Ambient and
   OutdoorAmbient tinted, coloured practicals, ColorCorrection tint), and dress the set so its main hue covers about
   half the frame. Plan about a third of the shots at night or in dark interiors.
3. **Lights you can see:** every set gets lamps, ceiling panels, lit windows, screens or string lights in frame
   (target 50+ little lights in 60% of frames); sparks/glow on emotional beats.
4. **Smooth materials:** SmoothPlastic or Plastic for walls, props, furniture; texture only on big floors.
   Cuts grain (1.86x) and edges (1.33x) at the source instead of blurring in post.
5. **Camera calmer and level:** no roll above 1.5 deg, pitch within about 5 deg of level so verticals stay upright,
   and not every shot pushes (his median zoom is 3.8%/s over all frames, ours 6.1). Motion is at 110% of Old Souls,
   so there is room: aim for 80-90%.
6. **Less sky:** interiors, walls behind, night skies. Under 25% of frames with sky.
7. **Avatars:** choose bold faces that read at phone size, hair that clears the eyes, saturated outfits; swap the
   face per emotion (crying-with-tears face for the cry beats).
8. **Story signs and props in front of the lens** in every set (the sign and decal maker).

Already matching: contrast, colourfulness, local contrast, bloom, haze, background softness, framing centre,
detail falloff, and the acting/animation motion.

Check every new set with `look_deep.py` before the full recording: the flagged lines are the to-do list.

## Done and tested (2026-12-13, same day)

**Grade (studio_rec `grade_os`, on by default; `REC_GRADE=0` for the old look; knobs REC_GBP 0.09, REC_GWARM 0.09,
REC_GSAT -0.12, REC_GMID 1.08, REC_GSOFT 1.4; vignette off, `REC_VIG`).** Tuned in 9 rounds on the kit frames.
Real blacks, saturation, colourfulness, highlight warmth and blown whites now match. The rest is the scene.

**look_check reference moved to the whole video** (out/ref/deep/os_2fps, 344 frames). The 30 picked stills in
out/ref/q were 58% sharper (Laplacian 8.0 vs 5.1) and had less black (8.6% vs 14.4% under luma 0.08) than Old Souls
overall, which had pushed us to sharpen.

**Camera (OSCam):** roll capped at 1.5 deg, pitch at 6 deg, `still = true` for held shots. Kit clip re-recorded:
zoom 3.8 %/s (OS 3.8, was 6.1), pan 0.66 (OS 0.56, was 0.84); video_check PASS (motion 113%). Vertical-line tilt
only fell 6.8 -> 5.8 deg: most of it is the village itself (pitched roofs, beams, leaning props), not the camera.

**Set look test on the village** (`library/test/look_lab.lua` switches materials/windows reversibly; the test
driver's `LookVariant` attribute switches the mood; 31 frames each through the real pipeline):

| variant | warmth (OS 0.13) | grain (OS 0.47) | edges (OS 3.7) | crushed % (OS 7.6) | mid luma (OS 0.40) | little lights (OS 70) |
|---|---|---|---|---|---|---|
| A today (day, textured) | 0.04 | 0.61 | 5.3 | 3.9 | 0.51 | 53 |
| B smooth materials | 0.06 | 0.53 | 4.7 | 0.8 | 0.55 | 46 |
| C smooth + golden hour | 0.07 | 0.51 | 3.5 | 7.2 | 0.32 (faces dark) | 8 |
| **C2 smooth + golden + warm face key** | **0.13** | 0.59 | 4.1 | 1.5 | 0.46 | 20 |
| D smooth + night + lit windows | 0.07 | 0.28 | 4.3 | 3.8 | 0.27 (faces day-bright) | 42 |
| D2 night + lantern-orange face key | 0.16 | 0.07 | 3.4 | 27 (too dark) | 0.19 | 21 |

By eye C2 is the closest to Old Souls (warm world, warm lit faces); D2 reads like his nights (purple world, warm
faces) but wants about +0.5 exposure. Smooth materials alone take grain 1.31x -> 1.13x and edges 1.42x -> 1.28x.

What the test could NOT fix, so it is set building, not grading:
- **Visible lights** stay at 0.3-0.75x: the village has almost no lamps, and lit windows are small in frame. Each set
  needs practicals placed IN shot (lanterns, string lights, lamp posts, lit shopfronts, ceiling lights indoors).
- **Sky:** village shots show 18% sky (median), Old Souls ~0. A level camera sees more sky: stage people against
  walls, trees and buildings, or go inside. Interiors and night solve it.
- **One main colour** stays near 0.75x: the set's own colours are mixed (green grass, red roofs, white walls, blue sky).
  Pick a set palette around the mood colour when building.
- **Avatars** (bold faces, hair clear of the eyes, saturated outfits) were not tested here.

Defaults for the next video: grade_os on, OSCam level, smooth materials on every set we build (texture on big floors
only), a mood per set with a warm key on faces (C2 for day, D2 at +0.5 exposure for night), practicals in every shot.

## 1080p references (2026-12-13)
zaiyh supplied three more videos by the same creator at full quality (reference videos/os-ghost-1080, os-hexed-1080,
os-skins-1080; os-stitched-360 is 360p like Old Souls). scripts/roblox/ref_compare.py measures all five; the full table
is out/logs/ref_compare.csv. Picture targets now come from the three 1080p videos (look_deep, look_check, tune_check).

What the 360p copy got wrong (compression artefacts, not his style):
- grain in flat areas: 0.47 in 360p, 0.53-0.93 in 1080p. His picture is NOT smooth.
- detail falloff: spectrum slope -3.3 in 360p, -2.5 to -3.0 in 1080p, so his picture is sharper. Our frames measured 0.39x
  his sharpness against 1080p after we had blurred them to match the 360p copy.
- little lights: 70 in 360p (ringing around edges counts as dots), 41-54 in 1080p.
- edges: 3.7% in 360p, 4.2-4.4% in 1080p (hexed 10.9%, a busy town). Flat area 48% vs 52%.

His style, steady across every video:
- crushed blacks 6.7-7.6% in all five videos (ours were 20%: a real fault, not compression).
- contrast 0.22-0.24, saturation 0.49-0.62, p95 0.69-0.87, p99 0.84-0.96 (whites never clip), bloom 1.16-1.29.
- shots centred (interest x 0.50), the camera mostly pans and zooms slowly (pan 0.56-0.62 px/frame).

Changes from video to video (it depends on the story's mood):
- warmth: ghost -0.10 (cold blue night), hexed 0.10, skins 0.13. Pick per set; warm interiors 0.08-0.15.
- brightness p50 0.25-0.48, sky share, top-vs-bottom brightness.

Sets: his 1080p frames are built from real Roblox materials (slate floors, brick, concrete, fabric, metal), crisp, with
strong coloured mood light. Our all-smooth-plastic sets were a reaction to the 360p copy and are dropped.
