# sky-drill: "Nobody Goes Above Ground"

## Stage 3: voice-over (2026-12-11) APPROVED
- Raw read: ElevenLabs "Adam - Dominant, Firm" (eleven v4), kept as `audio/narration_eleven_raw.wav` + `words_v1.json`
  (157 s, 151 wpm, clean: peak -0.6 dBFS, no clipping; aligner missed only "Grown-ups" Ãƒâ€”2, interpolated).
- Studio default applied: `slow_section.py ... 348 395 1.6 0.272 1.28 0.51` (body 1.6x, reveal "The king looked up" to
  the end at 1.28x with longer pauses) -> `audio/narration.wav` + `words.json`. No pitch change (zaiyh 2026-12-11:
  same as royals; a first +4 version was rejected).
- Result: 90.3 s, 265 wpm overall, reveal 204 wpm, median pause 0.17 s, voice_check "no problems found".
- Next: zaiyh listens; on approval, stage 4 (cast sheets) in a new chat: "next video: sky-drill, continue from stage 4".
- Matched to the Old Souls narrator (zaiyh): `VOICE_PITCH_ST=5 slow_section.py ... 348 395 1.6 0.272 1.28 0.51` ->
  `audio/narration.wav` + `words.json`: 90.3 s, 265 wpm, reveal 204 wpm, pitch 185 Hz, voice_check clean.
  Tried and rejected: +4 in a second pass; natural pitch; +6/+5 with rubberband in a second pass ("doubled"), a high
  cut ("muffled"). **STAGE 3 APPROVED by zaiyh (2026-12-11: "I like this new sound").** Next: stage 4 in a new chat.

## Stage 4: cast (2026-12-11, in progress)
- cast.json: the real cast (Riko, Big Bro, the chief, the king, two soldiers, a digger, a farmer, a kid), in real clothing
  templates made from assets/roblox/clothing/sky-drill/outfits.json. r6.py gained gear.neckDrill (Riko's drill on a cord),
  goggles over Roblox hair (Big Bro), and a per-character "scale" (Riko 0.82, Big Bro 1.12, kid 0.72).
  Limit: the z offsets for sitting, lying on the floor and kneeling still use full size.
- Riko's hair: zaiyh picked catalog 94285694574202 ("simonhair", Simon's hair). The goggles are painted onto the same mesh
  in its texture. zaiyh: use it exactly as Studio wears it, like every other library character (no splitting or
  moving the goggles). library/Riko/Riko_Handle1.obj + .png, with no "color" tint, pulled from Studio's cache because
  zaiyh was away (see assets/roblox/hair/README.md). The Riko and BigBro rigs are in zaiyh's hair place (not saved).
- Big Bro's hair: zaiyh picked catalog 120172615382498 (Kamina's blue spiky hair). zaiyh holds licences for all props and
  clothing used, and this replaces the "don't copy Kamina" brief for the hair only. library/BigBro/BigBro_Handle1.obj
  plus its texture, pulled the same way as Riko's. 45% of the texture is cut-out strand cards, so its cast entry has
  "alpha": true (new in r6.roblox_hair). The worn position comes from Head.HairAttachment * Handle.HairAttachment^-1:
  in Edit mode the AccessoryWeld hadn't moved the handle (it sat 500 studs away).

## Voice-over redone (2026-12-11)
zaiyh heard a cut in the old narration.wav. Cause: slow_section started the slow ending at word 348 ("king"), and
"The" and "king" touch with no gap, so the join cut the phrase in two. Rebuilt from zaiyh's new download
(ElevenLabs 13_04_46, Adam) with the same chain and section 347-395 (from "The", after the pause that follows
"understand!"). Result: 91.1 s, 262 wpm, voice_check "no problems found". A scan for sudden stops finds 0 cuts
(the one drop at "in its" is natural and is also in the raw read). The join sits in silence.
Lesson: start a slowed section at a word that follows a real pause, never in the middle of a phrase.

- 2026-12-11 (zaiyh): Studio version of this video, Old Souls quality, rendered at 30 fps like Old Souls (60 was asked, then changed back to 30 the same day).

## Studio cast (2026-12-11, zaiyh: Riko = Simon the Digger, Big Bro = Kamina, from the Roblox catalog)
Saved in the place at ServerStorage.Cast (Riko, BigBro); items in ServerStorage.SimonKit / KaminaKit. R6 rigs need the
standard attachments added before accessories weld (see lab/roblox-studio-know-how.md).
- Riko: hair 94285694574202 (Simon Hair | Gurren Lagann), jacket 138907233786928, core-drill necklace 105690174977603,
  shirt 116272305807950 + shorts 134296758259850 (Young Simon The Digger: bare midriff with wrap, brown shorts with waist tie; matches zaiyh's reference).
- Big Bro: hair 80477994998369, shades 128184270984430 (face accessory; the hat-type 73189577615584 sat inside the head),
  flame cape 71632593743764, shirt 13664736727 (blue swirl tattoos, zaiyh asked for his tattoos; was 89339008545938), pants 128235853314475, scale 1.12.

## Studio sets (2026-12-11, zaiyh: "just make all the sets and make them look good")
All in place 3newwwww. Pictures: studio/stills/skydrill_sets/ (_all_sets.jpg). Lighting is global, so before recording a set's shots run
`require(game.ServerStorage.SetMoods).apply("<mood>")`. Each set model has a Mood attribute.
| Set | Where | Mood | Script lines |
|---|---|---|---|
| Village (Hearth Hollow + CaveShell + VillageFarm) | x 158-242, z 1962-2046, floor y 2 | cave | opening, digging, mushroom farmers, kids with dirt, Riko and Big Bro |
| Set_QuakeSite | centre 420, 2003 | quake | "the ceiling split open", the face buried in rock, the keyhole, eyes open (MetalFace eyeglow: Neon + EyeLight) |
| Set_DrillShaft | centre 620, 2003, 48 wide, 120 tall | shaft | "Up. Up. Up.", through rock, light above |
| Set_Surface + Surface_Nature | crater 2000, 0 | surface | "the sky", wind, grass and hills; GlobalWind sways the grass |
| Set_Palace | hill 2330, -60, faces the crater | palace | the soldiers, the stone palace |
| Set_ThroneRoom | 2000, 2, 1000 (throne at the -Z end) | throne | the king, "Why?", "Trust me, boy" |
| Set_Ending | ServerStorage.HiddenSets (move to workspace) | ending | clouds folding open, something looking down |
Templates: ServerStorage.CaveKit, ServerStorage.SetKit (pivots at the bottom, front faces +Z of the frame you PivotTo).
Blender sources: scripts/blender/props (metal_face, mushroom_big, mushroom_patch, dirt_pile, rubble, column, throne, banner, tree, bush, tower_roof, cave kit).
- 2026-12-11: the giant face was rebuilt to zaiyh's reference picture (red helmet head, pale dome, keyhole slot on top, red V brow, slanted yellow-green eyes, cream face, red cheek guards, navy shoulders, red fists). Swapped into all three sets: quake (eyes off, Neon switched to plain), shaft and surface (eyes on). To open the eyes: set eyeglow to Material Neon, colour (215,240,90), and enable EyeLight.
- 2026-12-11: zaiyh: the castle stood alone on open land, built without checking Old Souls. Added Set_Town (175 pieces) on a plateau in front of the palace: curtain walls with a gatehouse facing the crater, a cobblestone main street lined with houses, lamps and flower beds, and a plaza with a fountain, market stalls, benches, crates and barrels. Trees and bushes are planted throughout, and a ramp leads from the gate down to the crater. New Blender pieces are in library/town (cottage_a, townhouse_b/c, market_stall, lamp_post, fountain, castle_wall, gatehouse, flower_bed), shared code in scripts/blender/props/townlib.py. The robot still needs rigging so it can be animated (separate arms, head and eyes).
- 2026-12-11 (zaiyh): **above ground, everyone except the king is a robot.** The town has 28 robot citizens (workspace.Town_Robots): walkers, shoppers, stallkeepers, talkers, guards and neighbours. They are real Roblox catalog Robot body bundles built with Players:CreateHumanoidModelFromDescription (R15) and kept in ServerStorage.RobotCitizens (Robot1-8). The cast is R6; the robots are R15, so give them R15 walk/idle animations when filming. Their bundle part ids are in the build script in the session log; to rebuild one, set HumanoidDescription Head/Torso/arms/legs from the catalog bundle.
- 2026-12-11: the ending's 'something looking down from behind the sky' is now zaiyh's reference (projects/sky-drill/ref_sky_watcher.webp). It is a pitch-black head (Neon black) with a glowing white rim, round white eyes, a jagged white mouth and a fist gripping the cloud edge, with space behind it: a black disc, stars, a pink nebula band and two planets. Model: library/sets/sky_watcher (scripts/blender/props/sky_watcher.py), SetKit.SkyWatcher, placed at x14 scale in HiddenSets.Set_Ending (it replaced the old giant eye). Best camera: (1975, 8, 25) looking at (2150, 470, -650), with the giant robot in the foreground. Apply the 'ending' mood first.
- 2026-12-11 (zaiyh): the ending being must look like the **Anti-Spiral**, pulling a pocket through space. Built in Blender as library/sets/anti_spiral (scripts/blender/props/anti_spiral.py): a black void head and shoulders with a glowing white outline, round white eyes, a jagged mouth, and an arm whose fist pinches a torn, ragged patch of starry space with creases radiating out. It is all Neon (black, white, and navy for the space). SetKit.AntiSpiral, x11 scale, in HiddenSets.Set_Ending, pulled ~330 studs in front of the cloud hole (it replaced SkyWatcher). Best camera: (1960, 4, 60) looking at (2080, 540, -650). Keep each mesh under Roblox's 20k triangles (thin rods use segs=6).
- 2026-12-11 (zaiyh): **the king looks like Lord Genome.** workspace.King is an R6 avatar built from catalog items with Players:CreateHumanoidModelFromDescription:
  - FaceAccessory 113114869395243 ("Spiral King Lordgenome": face with brows and spiked beard)
  - BackAccessory 116135231093309 (Black Cape with Fur Trim) + 73218918618885 (Black Long Anime Flowing Hair Extension)
  - HatAccessory 13817076367 (Samurai Black Hair)
  - Shirt 14603018526 (Abs Muscles Buff Anime)
  - skin (196,150,112), legs (40,36,40); remove the default face decal; ScaleTo 2.1. He stands in front of the throne.
  - This replaces cast.json's purple-suit king for the Studio film.
- 2026-12-11 (zaiyh's second reference, projects/sky-drill/ref_king.jpg): the king is **bald, in white robes**, not the long-hair and black-cape version. workspace.King is now:
  - FaceAccessory 113114869395243
  - Shirt 2778552419 (White Musculata with White Toga: toga over one shoulder, bare arm)
  - Pants 10653264040 (White Monk Robes, rope sash)
  - all skin (196,128,58); no hair, no cape
  - ScaleTo 2.1; lift by the leg bottom (the pivot is not the root part) so his feet sit on the carpet at y 2.2, z 963.
- 2026-12-11, zaiyh's notes: Lord Genome is the king (done). Robots must be the SAME R6 blocky body as the cast. Forest around the kingdom. Better outside landscaping. Ending back to the first version, peeking through the cloud hole.
  - **Ending:** HiddenSets.Set_Ending holds the SkyWatcher again (AntiSpiral removed; the Blender model stays in library/sets/anti_spiral). Camera (1975,8,25) looking at (2150,470,-650).
  - **Robots:** ServerStorage.RobotCitizens Robot1-6 are R6, grey body plus a catalog robot head and robot shirt and pants.
    - Heads 12368139960, 12368218189, 12368243556, 12368260558, 17629406821, 89263173619096.
    - Shirts 6521067805, 14338153784, 79651241453122, 770143309, 1099057587, 17570437598.
    - Pants 87038070920085, 7087870235, 97591999531558, 673492685, 627298619, 4944308106.
    - Town_Robots holds 28 of them, standing on the ground.
  - **Landscape:** ServerStorage.Landscape (ModuleScript) holds height(x,z): fbm hills, mountains (rock, snow) past 650 from the town, the town hill slope, the crater flat and a lake bowl at (1940,-300).
    - Terrain was rebuilt over x 1000..3400, z -1300..820.
    - Surface_Nature was replaced by Surface_Forest: about 3,700 BigOak/BigPine (library/nature, Blender big_oak.py/big_pine.py) plus wildflower patches.
    - Clearings are kept for the crater, the lake and the road.
    - A dirt road winds from the gatehouse (2096,-17) down to the crater, with 8 lamp posts.
  - **Still rough:** the bluff under the wall left of the gate shows bare earth.
- 2026-12-11, zaiyh: "make a road coming out of the main entrance... not just lumpy goofy grass".
  - **Road:** workspace.Surface_Road is a built road, not terrain paint: cobblestone Part slabs 12 wide and 3 thick, with Slate kerbs.
  - **Route:** it leaves the gatehouse (2089,57.6,-16), runs down the hill past the crater, then through the forest to about (1620,0,500). 25 lamp posts stand on alternating sides.
  - **Ground under it:** terrain is cut with Air down to 1.5 below the road line, so the ground meets the slab at the kerbs. The top layer under the road is Ground, so no grass blades poke through.
- 2026-12-11, zaiyh: "make the robot suits in blender for the robots and put them over the dummies".
  - **Suit:** scripts/blender/props/robosuit.py builds library/robosuit (robot_head/torso/arm/leg). Each piece is centred on its R6 part, front -Y: a steel shell, navy joints, cyan neon lights and a 'paintred' accent.
  - **In Studio:** the templates are in SetKit.RobotSuit; ServerStorage.RobotSuitKit.suit(model, accent) welds them onto an R6 dummy and strips its catalog items.
  - **Robots:** all Town_Robots and the RobotCitizens templates are suited, with 6 accent colours in rotation. The catalog robot items are no longer used.
- 2026-12-11, zaiyh on suit v1: "they look too childish". Suit v2 in robosuit.py:
  - **Shapes:** tapered armour plates (taper()), a narrow eye slit, a hex reactor, exposed knee and elbow joints and pistons, panel seams.
  - **Studio colours:**
    - gunmetal: SmoothPlastic (62,72,90)
    - darkmetal: SmoothPlastic (30,36,50)
    - metal: DiamondPlate (95,100,110)
    - lightline: Neon (170,225,255)
    - accent: Metal, muted, in rotation: (130,30,32), (180,125,40), (55,85,125), (160,75,30), (85,95,50), (180,172,150)
    - under-body: (32,32,36)
  - Mid-grey reads tan under the warm surface sun, so keep the metals cool and dark.
  - Each make() prints its bbox centre to the build log; Studio uses those numbers as OFF so the piece pivots on its body part.
- 2026-12-11: zaiyh asked for a high-tech town and castle, and sent ref_city.jpg (a dense white high-rise grid around a central tower with a saucer and dome). The city follows it:
  - **Pieces:** scripts/blender/props/citykit.py builds library/city: city_tower_a (slender, 80), b (broad, 40), c (stepped, 94), d (round, 70), e (podium, 26) and city_spire (172 tall, saucer 92 across).
  - **In Studio:** workspace.Set_City holds the spire where the castle stood (2322,62,-59), 60 towers on the plateau grid, and about 360 lower blocks spreading 370 studs out over the hills (forest cleared under them, terrain paved).
    - Kept clear: the main avenue, a plaza ring around the spire, the road, the crater clearing and the lake.
  - **Moved out:** the medieval town pieces are in HiddenSets.Set_Town_Medieval, and the castle exterior is in HiddenSets.Set_Palace. The throne room is unchanged.
  - **Not yet themed:** LampPosts, benches and the cobbles are still from the medieval town.
- 2026-12-11, zaiyh said "yup" to all three: high-tech street props, desert canyons like ref_city.jpg, and a clean plateau edge.
  - **Street props:** citystreet.py builds city_lamp, city_bench and city_planter (library/city). They replace every LampPost and Bench in town and on the road. 16 planters line the avenue.
  - **Road and streets:** road slabs are now Concrete (150,152,158) with white kerbs; the city's terrain cobbles are now Concrete.
  - **Desert:** Surface_Forest is in HiddenSets. Terrain is re-stamped from Landscape.height with sand (214,182,132) over sandstone (168,124,84); the mountains are sandstone.
    - Ring and branch canyons are carved 420-820 studs from the spire, with land bridges where the road crosses. Nothing is carved near the crater.
    - The lake is gone (dry dip).
  - **Paving:** Pavement (198,192,178) is under the city and on the plateau top; below y 50 it is Sandstone, so the plateau edge reads as a bluff.
  - **Studio quirk:** distant terrain can keep its old colours in captures. Check materials by raycast, not by a far shot.
- 2026-12-11, zaiyh: fix the city floor ("most of it is dirt"), add big walls around the city and the robot, and add metal blimps in the sky.
  - **Floor:** everything within 420 of the spire, outside the plateau and the crater (r64), is levelled to a flat Concrete basin at y 10. The road rides a concrete causeway down from the plateau, the plateau sides are concrete, and the 348 outer towers are re-seated on the floor.
    - Pavement in this place is overridden by "Flagstone MV" (dark), so city floors must use Concrete (colour 206,204,198).
  - **Walls:** citywall.py builds city_wall (60 x 56, battered, buttresses, lit seam), city_wall_tower (round bastion), city_wall_gate (20 x 36 opening) and city_airship (112-long metal blimp), all in library/city.
    - workspace.Set_CityWalls is a ring at r432 around the spire: 37 segments plus 37 bastions, with the gate where the road crosses (angle 2.61 rad). Concrete is filled under the ring.
  - **Airships:** workspace.Set_Airships holds 6 blimps at 210-400 up, scale 0.9-1.6. They are static for now and can be moved at filming.
- 2026-12-11, zaiyh: "not everything in the city needs the exact same colour palette."
  - Each of the 408 Set_City towers now gets a weighted random palette (seed 5). The pieces it sets are:
    - **body ('white'):** warm white, cream, sand, pale grey, blue-grey, or occasionally dark grey. About 25% are Concrete instead of SmoothPlastic.
    - **glass ('window'):** blue, teal, bronze, smoky, green or sky.
    - **frame ('steel'):** steel, gunmetal, brass, dark or white.
  - The spire, walls and street props keep their own colours.
- 2026-12-11, zaiyh: "do it": prep before filming.
  - **Crater / plateau:** workspace.Set_PlateauWall replaces the lumpy terrain cliffs.
    - It holds a white retaining wall round the plateau (127 bays, gap for the road) and white walls along both sides of the road ramp down to the floor.
    - The crater is a clean round pit (wall r48, neon trim) in the concrete floor. Its sand floor is at about -2, with the head clear of it.
  - **Plateau floor:** it sits at y 60, because the earlier paving rose 2 (voxel rounding). Robots, lamps, benches and planters were re-seated onto it.
  - **Rigs:** ServerStorage.SetRigs (copy in projects/sky-drill/studio/SetRigs.lua) poses everything as a pure function of t from each model's BasePivot attribute. M.reset(root) puts things back after recording.
    - robots(folder, t): role clips from ReplicatedStorage.MixamoR6. Walkers move 3.6/s, and the welded suits follow the animation.
    - metalFace(m, {eyes, rise, shake, t}): the eyes flicker on.
    - airships(folder, t, speed): drift and bob.
    - ending(set, {reveal, fold, t}): the clouds drift the wrong way and fold open into a ring around the SkyWatcher, which descends.
    - clip(rig, name, t): any MixamoR6 clip.
  - **King:** seated on the throne, facing +Z. sitting_idle covers the arms. The legs are code-posed via hip C0 (rest C0 position (+-s, -s, 0), s = Torso.Size.Y/2 = 2.1 at his ScaleTo 2.1; rotate Z +90 right / -90 left). He is lifted 0.9 so his legs rest on the cushion (Seated attribute).

## v1 (2026-12-11)
- Filmed in Studio place "3newwwww" (saved as version 70) by `studio/Shots.lua` + `scripts/roblox/studio_rec.py` into
  public/blender/skydrill (2802 frames, 30 fps, 93.4 s). Review sheets: out/sky-drill/sheet12_*.jpg.
- Villagers: Chief, Digger1-4, Farmer1-3, Kid1-4 in earthy work clothes (no City.People avatars: moved to ServerStorage.HiddenSets).
- A few grass patches round the crater (zaiyh: "a little bit of grass"). King re-seated: HRP upright at (2000, 12.7, 951.2) facing +Z.
- Captions one word at a time (make_captions.py); mix = narration + "Fallen Down" 10 dB under + sounds.json cues.
- Known weak spots: D6 "through rock" is a white flash, E3 soldiers shot is mostly a wall, the falling drill-shaft shots are close on the face.

- Music change (zaiyh 2026-12-12): 'Welcome To My Mind' (audio/welcome-to-my-mind.mp3, javiervmusic) takes over from Fallen Down when the king explains, from the pause before 'The king looked up' (76.7 s; zaiyh left the exact spot to Claude). Mix: python scripts/mix_audio.py projects/sky-drill/audio/narration.wav projects/sky-drill/words.json public/audio/skydrill.wav --music '<Downloads>/roblox short soundtrack/undertale-fallen_down_but_more_comforting.wav' --music2 projects/sky-drill/audio/welcome-to-my-mind.mp3 --music2-at 76.7 --bed-db 10 --tail 2.54 --sounds projects/sky-drill/sounds.json --sfx-dir sfx

- v2 rendered 2026-12-12: out/Sky Drill v2.mp4 (171 MB) + (phone) 26 MB. Frames: studio_vrec.py (one 14-min recording for 0-2699 re-extracted with --resync, plus 2700-2801), sync checked against the tiled reference frames. Captions captionStyle oldsouls. Place saved (version 132).

- v3 notes from zaiyh (2026-12-12): (1) the worn drill pendant sat half inside Riko's chest when first shown (B3a); fixed by using the corded bit in every shot with Riko, turning only in C11. (2) The opening looked at nothing: A1 now opens on Riko staring up as dust falls, then tilts to the ceiling crack. (3) Still grainy next to Old Souls: new scripts/roblox/post_frames.py adds optical-flow motion blur (within shots, 180-degree shutter) and edge-preserving texture smoothing. Frames: public/blender/skydrill3raw -> skydrill3.

## v3 (2026-12-12)
- Rendered out/Sky Drill v3.mp4 (phone copy 26 MB). zaiyh approved test clips first: 10 s opening, robots, Big Bro on the head.
- Fixes: walkers pace inside clear ground (SetRigs WalkSpan), soldiers march on flat grass, all Humanoid name tags off, onHead() raycasts the steel under each foot (headTop() was 3.2 studs up).
- Pipeline trap: never set ErrorActionPreference Stop around npx in PowerShell 5.1 (node's stderr becomes fatal).

- v3b: zaiyh wanted both music tracks louder: remixed with --bed-db 5 (was 10) and swapped the audio into v3 with ffmpeg -c:v copy (no re-render). out/Sky Drill v3b.mp4.

- v3c: zaiyh: 'see how the audio is separated' in Old Souls. Measured: Old Souls is stereo, voice centred, music wide (side 14.5 dB under mid while speaking); ours was mono. mix_audio.py now writes stereo: voice + effects centred, music keeps its own width. v3c side/mid -15.0 dB. Voice over bed: Old Souls ~5 dB, ours ~6 dB.

- 2026-12-12 (zaiyh): space behind the Anti-Spiral now follows ref_sky_watcher.webp: scripts/roblox/space_backdrop.py paints studio/img/space_backdrop.png (uploaded as rbxassetid://103913214191498), shown on Set_Ending.Space's slab by a SurfaceGui 'Backdrop' (LightInfluence 0, central 46%). The hard neon pink bars (Space parts 1400 long) are hidden. Spiral eye lines thinner (width R*0.045, 4.6 turns). The king's 'flashing' was not found in the new frames: the only in-shot spikes are his mouth and the captions; v3c's folded legs poked through his body and are gone with the new sitting pose.

- Spiral eyes v3 (zaiyh: spin for real, super thin): lines R*0.016 (~0.75 studs), 7 turns, 420 segments per eye; spin -7.5 rad/s (1.2 turns/s; 0.4 turns/s read as still).

- TRAP found 2026-12-12: Shots.lua did require(SS.SetRigs), and Studio caches require() per ModuleScript for the whole session, so SetRigs edits (walker WalkSpan, spiral spin) never reached recordings; checks passed because they required a :Clone(). Shots now requires SS.SetRigs:Clone(). Surface (1680-1961) and ending (2480-2802) re-recorded. Eyes spin +25 rad/s (4 turns/s, lines flow inward like a drill).

- v4 rendered 2026-12-12: out/Sky Drill v4.mp4 (145 MB) + (phone) 27 MB, stereo mix. zaiyh approved anti-spiral test 4 first. Place v158+.

- v4b 2026-12-12 (zaiyh: music too quiet on phone). Phone speakers drop everything under ~350 Hz, and track 1 is mostly bass. mix_audio.py now matches the two tracks on phone-band loudness and gained --bed-tilt (lift above 350 Hz), --duck-db and --music2-db. Mix: --bed-db 2 --bed-tilt 6 --duck-db 3 --music2-db 3. Phone-band voice over music went from 5.0/10.3 dB to 4.4/5.9 dB (track 1/track 2). out/Sky Drill v4b.mp4 + (YouTube upload).

