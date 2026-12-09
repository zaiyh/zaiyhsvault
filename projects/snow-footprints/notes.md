# snow-footprints: decisions

## Stage 4 (2026-12-09, awaiting zaiyh's approval)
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
