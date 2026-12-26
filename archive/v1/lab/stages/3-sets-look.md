# Stage 3: sets and the look

Before a single shot is written. Ends with `look_gate` (tune_check + look_check PASS on every set).

## Building sets
- Dress every set like a lived-in Old Souls place: props on every surface near the lens, 2-4 readable story signs per
  set, lights that make sense. No bare land, no flat dirt floors, nothing floating. A new set per story beat.
- Real Roblox materials (plaster, fabric, carpet, wood, brick, slate) via library MaterialVariants
  (`build/materials.luau`). Walls plain colour with MODELLED board lines, floor textured, props clean and chunky. No all-smooth plastic.
- SHARP, CLEAN, NOT PLAIN (zaiyh 2026-12-26, Memory Shop V1): default Wood / WoodPlanks / Plaster / Fabric speckle, so indoor
  wood uses the "Wood Floor MV" variant (colour x1.4, it draws darker) and walls are smooth paint with lines. Jars are clear
  SmoothPlastic, never Glass (Glass tears what is seen through it). No dust specks. Grade with REC_SOFT=0 (the texture blur
  makes hair, cuffs and wood look plain and rounded) and GRAIN 0; tune sharpness with GSOFT to the top of look_check's band.
- Build sets and props myself (Blender -> Studio, or Studio's AI tools, fixing what they get wrong). Store models only
  if they truly match the bar. Save every model in `library/` for reuse.
- Rooms have every wall and a ceiling. A wall removed for wide shots is a film-set flat that hides ONLY when the lens
  is outside it (the Well: lenses inside saw earth and sky through missing walls).
- Machines and story props are rigged and really move.

- Fire, smoke, dust and magic are ParticleEmitters with real textures, never stacked parts or balls (they read as
  blobs; lessons 2026-12-15 Shield Summon). Check each one in a still at shot distance.

## Lighting
- Every set has its OWN lighting settings (zaiyh 2026-12-14/15, found on Back Row: sets are lit differently by their
  natural light, so one setting can't serve them all): a Studio mood per set (`<Video>Moods.lua`: ClockTime, sun
  angle, Brightness, Ambient, Exposure, tint, contrast, haze; see projects/back-row/studio/BRMoods.lua) AND a recorder
  grade per set (`setgrade.json` via REC_SETGRADE, each tuned with tune_search on that set's raw frames).
  Mood variants for story beats (flashback, cold after the twist) are their own entries.
- Warm and readable, one colour mood per set, key light at 3/4 from above and to the side.
- NEVER a strong light within a few studs of a white surface (handheld lantern, candle, lens fill, moon glow): it clips
  whites in Studio and no grade brings them back.
- Studio bloom low (Intensity ~0.08, Threshold ~2.2).
- Dark interiors: expose under in Studio and give the set `lift=` (the recorder's shadow lift), never a gamma lift
  (it flattens white hair).

## The gate
First, before building: the three ways and why one wins (`lab/professional-standards.md`), and the layout from above and at eye level.
1. Record 6 stills per set WITH the cast in them.
2. `scripts/roblox/tune_check.py`: 14 targets (blacks, warmth, brightness, contrast, colour, little lights, grain,
   edges, flat area, sharpness, detail). Find recorder settings with `tune_search.py` on raw frames (REC_POLISH=0),
   or with `tune_fast.py --start "<setgrade values>"`: the same search on several cores (about 8 s a try), which also
   scores look_check's brightness and black share so a grade cannot pass one check and fail the other. Move a number
   in the grade first; change the set or mood for a number only when a viewer would see the reason (lessons 2026-12-24).
   Run tune_check on the RAW stills first: weak blacks or too much flat area there is a light or set fault (too much
   ambient or fill, bare walls), so fix that before any grade search (Class Photo hallway, lessons 2026-12-26).
3. `look_check.py` on the same stills. Every measure PASS.
4. Picture fault? Record ONE raw frame (REC_POLISH=0) first, to see whether Studio or the grade causes it.
5. Show the sets: if a number and the eye disagree, show zaiyh before/after against the approved look. Don't tune a
   number until it passes and the picture gets worse (Star Gap). Contrast and deep blacks trade against each other:
   after three tries that only swap one miss for the other, stop and show him (lessons 2026-12-25).
6. Look stills set every light themselves. A scene's code can leave a lamp boosted or dead (Streetlight: Lamp_7 left
   at 1.5x read contrast 0.266 instead of 0.262), so the stills' stage function puts animated lights back to their
   built values first, and every scene's finish() does the same.
7. Look at every extra front AND back at shot distance in the set's own light (Streetlight: a cream shirt read as a
   bare back under warm lamps).

8. Props are checked in a close still the hour a room is built (Streetlight: two rooms sat for a day with cylinders
   for plates and kettle, a box lampshade and neon-ball flames). A part-built prop needs a silhouette part (handle,
   spout, rim, lid), a second colour or material and stepped ends; flames and steam are particles.
9. Look stills are the plan's own camera rows for that set. Inserts of hands at work are shot from in front of the
   person (R6 arms hide the hands from either side), and props are laid so that lens has a clear line.

10. Every new indoor set: raycast up, down and to each wall from the middle and name what is hit; every sign, tag and
   lever is read from the lens's side; count what the plan promises (Streetlight's hall, 2026-12-25).
11. Story props: try Studio's mesh tool first (`projects/streetlight/studio/gen_props.py` + `gen_seat.luau`; parts can be
   named so a lever or lid moves). Describe the shape, not the trade word.

## Checklist
- [ ] Every set dressed, signed, lit, walls + ceiling
- [ ] Each set has its own mood (Moods.lua) and its own grade (setgrade.json)
- [ ] No strong light near white surfaces
- [ ] tune_check PASS (14/14) on every set
- [ ] look_check PASS on every set

## From past videos (lessons.md line refs)
- New sets every video; never reuse an earlier video's room. A place used in 2+ videos needs heavy changes. (84, 143)
- Plan 6+ distinct places, each with its own light or time of day. Exteriors get a sign. (62, 378)
- Build past the frame on every side: neighbouring rooms, streets that continue, a skyline. Outdoor sets share one map. (680)
- Detail edges and corners, not just the actors' spot; check stills from several angles. (688)
- Towns are lived in: ordinary people outnumber the main cast, plus stalls, carts, animals; extras do jobs. (710, 62)
- Model what the script names properly, never as a plain shape (a cake is not a white cylinder). (105, 706)
- Colour arc: open brighter and cooler, end darker and warmer (golden hour for a finale). zaiyh confirmed 2026-12-14. (90, 131, 289)
- Change lighting in small steps: one change, one still. (778)
- Effects sized for a phone; VFX bursts moderate; a light pillar never starts at a character's feet. (129, 723)
- A story colour change must contrast with the outfit (a lavender sweater hid blue skin). (92)
- Copyrighted references (game skins) become our own generic take, never copied. (565)
- Full numbers, DSR steps and recorder settings: lab/lighting-reference.md.
- Subject light (Star Gap 2026-12-14, zaiyh's pick "STRONG ON CHARACTER"): a strong fill 5 studs in front of the subject,
  range 9, so faces read and the walls behind keep their mood. Never cut a set's ambient after its mood. Grade
  REC_GAIN=1.0 REC_GMID=1.0 (0.815/1.206 halved the mids: every Studio brightening was capped, the old loop).
- Story objects (Back Row 2026-12-15, zaiyh: "why didn't you make the model for a shoe?"): any object a line names (shoe,
  glue, phone, knife) is a real detailed model (catalog mesh scaled to the R6, or a Blender library prop), never boxes
  and cylinders; a test still of its silhouette before recording. Cast: 3D shoes on every character. (lessons 2026-12-15)
- Models the catalog doesn't have: make them with Meshy (zaiyh 2026-12-19: "for certain models that aren't on the
  catalog"). Pipeline: game-design/steal-tycoon/meshy/meshy_gen.py (image to 3D; key from the MESHY_API_KEY user env
  var, never printed; ~35 credits a textured model, so search the catalog first) -> Blender clean/shrink -> import to
  Studio -> library/. Concept image first; show zaiyh before spending credits on a hero model.
- Seats: chairs, stools and benches spaced so seated R6 kids don't touch (>= 4.5 studs centre to centre in a row);
  measure with the actors sitting, and space the furniture out where they would be squished (zaiyh 2026-12-19).

- LOOK_CHECK PER SET (lessons 2026-12-24, One More Second final vs Old Souls): read look_check on each set's stills, never only on the whole video (the average hid a hall at 33 % black and a storage room at 41 %). A set that still fails after ONE round of fixes goes to zaiyh the same hour with two stills beside Old Souls and the failing numbers.
- HERO PROPS AND WORLD BUILDING (lessons 2026-12-24, "bland models and no world building"): every prop the story touches goes to zaiyh as a close still beside an Old Souls prop before its scene is staged (shape, bevels, two or more materials, a readable detail; never a flat disc or a plain primitive). Every set is built outward first (what lies beyond the door, the street, the sky line) and gets one beauty wide that shows it; that wide is in the plan and in the final. In one shot of four something in the world can be read.

- LAYOUT FROM OLD SOULS FIRST (lessons 2026-12-24, Streetlight: "the street is like super small... the houses are too close. There's no type of like landscape to it. It's just houses"): before a set is designed, open the Old Souls wides of the same kind of place and write its layout in numbers read off the frames (street width against a character, gap between buildings, what is in front of a building, how much of the frame is ground, what land and water surround it, what closes the far end) into `projects/<video>/layout-vs-old-souls.md`; build to those numbers. A town is never only houses: land, trees, water, gardens and open space. The FIRST thing zaiyh sees of a new set is a plain layout still beside the Old Souls frame it was measured from, before dressing or interiors. Town reference: the channel's "Hexed" frames (out/ref/deep_hexed). zaiyh the same day: "Don't recycle sets unless the plot calls for it too. Let's try to be creative and different in our builds."

## Building a town by hand (Wickham, Streetlight, 2026-12-24)
- Kit and order: `library/sets/wickham/` (`build_all.py`: terrain, buildings, dress1-3, nature, interiors). Plan coords (x east, z north), Roblox X = -x, so the build matches the map. Each building is one hand-written block for one household or trade; no loop places houses.
- Check in flat daylight from above first (`peek2.py ... day`), then street level, then night. Daylight showed every fault night hid.
- Traps: a window pane must sit ON the wall surface (inside it, the window is invisible and nothing glows at night); repaint ground with many small terrain balls whose top is at the ground (one ball makes a mound, a cylinder makes a plateau on a slope); a lantern's own tray shadows its light pool unless CastShadow is off; meadow Grass blades are 4 studs tall, so anywhere people live is LeafyGrass; give every house side and back windows (a blank wall reads as unfinished from the next street).
- Night must be readable: median brightness of the first night stills was 0.10 against Old Souls 0.32 (near-black sky). A bright moon plus blue haze (mood `wick`) lifts the sky and separates the hills.
- DENSE AND ALIVE (zaiyh 2026-12-24, "night looks good but empty"): count HOMES on the lanes, not buildings. Both sides of a street are built for its whole length; no plain grass longer than one house plot. Every view holds three live things that need no cast: chimney smoke, a figure in a lit window, a door lantern, an animal, a job left half done. See lessons.md top.
- HOUSES IN ROWS (zaiyh 2026-12-24, "lined up like a regular neighborhood"): fronts on one line, facing the street, even gaps. Houses differ from each other; their placing does not wander. Nothing stands in the roadway (lamps and signs on the verge). Place one piece, look, then the next. Check from straight above: a ruler along each side touches every front, and the road strip is empty. See lessons.md top.
