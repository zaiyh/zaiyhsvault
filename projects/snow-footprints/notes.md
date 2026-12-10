# snow-footprints: decisions

## Stages 6-7 (2026-12-09, zaiyh: "Ok render")
- Captions one word at a time like Old Souls (zaiyh; build-video.ts default now).
- Mix: narration + 43 placed sounds + "Fallen Down" cover (../../undertale-fallen_down_but_more_comforting.wav), 7 dB
  under the voice, `mix_audio.py ... --tail 2.5` -> public/audio/snow-footprints.wav (134.96 s).
- Render: `& scripts/blender/render_all.ps1 -Name snow-footprints -Sets @('snow_home','snow_lane','snow_bakery','snow_pond','snow_square','snow_square@sunrise')`
  (call it with `&`, not `powershell -File`, or the list arrives as one string). 33 min of frames + encode.
  -> out/snow-footprints_blender.mp4 (134.98 s, 1080x1920). Outdoor snow shots get falling snow past the lens.
- Next: stage 8 quality review.

## Stage 5 (2026-12-09, approved)
- Generator: projects/snow-footprints/make_story.py (105 shots, mean 1.26 s, swing OK). Every actor carries its Blender spot
  (`bl`: x, y, z, look x, y, seat) and shots their Blender framing (`bl`: cam, frame, props, crowd, light: "sunrise").
  scripts/blender/storyboard.py reads them (snow sets in MODULE/VIEW, props incl. Lund's dog, winter extras with library
  hair, no famous-character hair); build-video.ts drops `bl` and the Blender-only cast before the Remotion schema.
- Plant/payoff pairs share one camera (checked at the end of make_story.py; table in beats_pairs.md, appended to beats.md
  after every `storyboard.ts` run, which rewrites beats.md).
- Board: out/blender/snow-footprints_storyboard.jpg (run per set; SET_LIGHT=sunrise for the coda shots). Scores: colour 71.4,
  detail 20.7 (edge 4.1 % vs 13.6 %; liars-blue's board was 35.8: snow and blocky close-ups are smooth).
- Known limits for stage 6: props and the dog are static (no walking dog, no shovel swing); Pike "crawls" with the `peek`
  pose (no crawl pose); R6 feet are leg ends, so the FEET_CAM shots read as legs on the mat.

## Stage 4 (2026-12-09)
- **Stage 4 approved 2026-12-09.** Outdoor sets after zaiyh's notes: a fading backdrop (snowkit.backdrop), warmer
  stronger sun with thin haze, and much more snow (2.5x flakes, deep roof load, wall and fence drifts, kerb berms,
  snow-covered streets). Outdoor renders take 4-5 min each at 40 samples.
- **Narrator = zaiyh's main character** (rig "Me", assets/main_character/): his hair is fixed; for this video he wears
  the blue knit sweater, jeans and new brown boots (clothes and faces change per video, zaiyh).
- Cast: me, mum, mum_flour (dawn plant shot), hugo, pike, hale, lund, mayor. All `build: story`, hair from the hair
  library tinted, clothing drawn by scripts/roblox/make_clothing.py from outfits.json into assets/roblox/clothing/snow-footprints/.
  Sheets: out/blender/snow-footprints_cast_main.png, _cast_support.png (`SHEET=projects/snow-footprints/sheet_*.json`).
- New clothing options for this story: shirt `coat` (collar, buttons, badge, belt), `dust` (flour), pants `tape` (Mum's boots).
- Sets (new, scripts/blender/world/, shared pieces in snowkit.py): snow_lane (Frost Lane, blue dawn), snow_home (kitchen,
  hall at 2 a.m.), snow_bakery (front, back lane, inside at x = 40; night), snow_pond (grey afternoon), snow_square (Pike's
  hut, Dot's Doughnuts, St. Agnes Hospital, stride-test line; noon, SET_LIGHT=sunrise for the coda). Each module exposes
  SPOTS for stage 5's STAGE table. Stills: out/blender/snow-footprints_sets_1.png, _sets_2.png.
- Footprints are scenery (snowkit.prints: star tread, glow 1 = fresh blue to 0 = grey). Still engine work before stage 5:
  Lund's dog, story props carried by actors (shovel, magnifying glass, bricks, tape measure), crowds in winter clothes,
  storyboard.py MODULE/STAGE entries for the five sets.

## v2 render (2026-12-09, 20:51)
- Movement (walk, crawl, step-leap, shovels held), own faces per character (faceLook), 18 close-ups reframed wider,
  background walkers. out/snow-footprints_blender.mp4 (180 MB), phone copy out/snow-footprints_v2_phone.mp4, sent to zaiyh.
- Known faults: 54_thatnight was black (auto medium inside the hall wall; fixed with a front camera, checked in stills, not
  yet in the video); a blond extra still crosses the lens at the start of 94_fibber2.
- Next render: use -Keep so a single shot can be re-rendered without redoing all 40 minutes.
- v3 mix (zaiyh: "get rid of most of the risers ... the dings ... let the story speak for itself"): story.sfxDrop removes
  every pop and riser (28 of 43 sounds); kept the clock ticks, the click, the coins and the whip-pan whooshes (15).
  The narration lives only in the main vault folder (projects/snow-footprints/audio, git-ignored).
- v3 rendered 21:49 (frames kept in public/blender/snow-footprints): no black frames, fibber2 clean, mix without dings/risers. Phone copy out/snow-footprints_v3_phone.mp4 sent to zaiyh.
- 2026-12-09 22:00: zaiyh approved v3 ("All right, that's fine."). Final: out/snow-footprints_blender.mp4 in the zaiyhsvault-snow folder.
- 2026-12-09: zaiyh: merge snow-footprints into main LATER, once the other session's royals work on main is done (faces, movement, sfxDrop, render_all -Keep/cast faces all live only on this branch).
