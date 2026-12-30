# Three Words: notes

## Voice take 1 (2026-12-29)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, an acting tag on every line, 711 credits. Flow RcfhfHIYV5G2tsfT4whQ. Raw 60.8 s, 174 of 174 words.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 107 173 1.2 0.35 1.03 0.5` (slow part = "He spent all his words on you" to the end), then trimmed at 51.33 s.
- The acting measured on the raw read: whispers about 105 Hz and -30 dB, birthday shout 283 Hz, "Alfie, lie flat!" 327 Hz and -13 dB, the peak of the file.
- The "t" of "flat" ends at 51.30, after a short closure. align.py put the end at 51.02, which would have chopped it. Whisper can hear that "t" as an extra word; it is not one.
- Voice files and mixes stay out of git.

## 2026-12-29 Kitchen and cast, made Pie's way
- Cast: `studio/outfits.txt` (Dad green jacket and beard, Mum yellow snowflake jumper and low bun, Alfie grey hoodie and red scarf), dressed by `studio/tryon.py`. Hair that hid the eyes was thrown out.
- Kitchen: `studio/kitchen_ref.luau` on `studio/setkit.luau`, number on a real arm in `studio/wrist.luau`, shot with `studio/frame.py`. Store ids: table 335623488, chair 4141528973, lamp 101485580238499, cake 5002633399, stove 18565933034, shelf 130330677724044, clock 13044963069. Cupboards built by hand (teal store set 139151912395047 arrives empty).
- A table 3.4 high hides Alfie (he is 4 tall): table 2.86, chairs .85.
- Lenses that work (from `find_angle.py`, then looked at): low corner past the chair `4.69,3.56,2.18>-1.04,4.29,-3.36@62r-5.8`; cake in front `1.72,5.58,4.62>-0.17,3.86,-2.96@63r6.9`.
- Dad's burnt yellow face came from the number's own light, not the lamp: `light = .1` when the wrist is beside a face. Kitchen passed my own look (kit8); zaiyh has not seen it.

## 2026-12-29 Lake
- `studio/lake_ref.luau`. Dusk, not flat white day as the look page said: the kitchen window shows dusk seconds before, so a white noon would not match. Warm cabin far behind, cold blue ice in front.
- Store ids: frosted pine 11590212184, snowbank with trees 13921533984, jetty 11138299907, boat 90949107656776, cabin 98246423465513 (scale .1).
- `KEEP=1 frame.py ...` photographs without rebuilding. 670 crack parts made a build pass two minutes; branch chance .3, one level, builds in seconds.
- Dad lying: arm at 214, so the inside of the wrist faces a low lens. Faces: "terror" is comic, "roar" is angry; "scared" and "shock" fit.
- To fix: a bigger shout for Dad, better ice slabs.

## 2026-12-29 Street and hospital
- `studio/street_ref.luau`: store ids house 1486589794, house with turret 8915687805, shop 304883308, lamp 11324928349, clock 841866949, stall 314331436, pram 17406034041, snowman 11901972106. Sloping faces of a store house are found by their angle and turned to snow.
- The built-in dusk sky renders green here. Painted gradient walls (SurfaceGui, LightInfluence 0) give the blue-to-mauve dusk; do the same behind the lake.
- Neon orange turns lemon at this exposure. Windows want about 186,84,26, a lampshade 170,100,52.
- `studio/hospital_ref.luau`: bed 5138086032, monitor 5542454341, books 7719165640, armchair 15949595371. The quilt is an EditableMesh built in the set file, vertices relative to a fixed point; the part's CFrame is that point, not the middle of the box.
- Material Fabric reads as rough metal on hand-made parts. SmoothPlastic instead.
- Seven outfits added for townspeople (outfits.txt). Photos take 2-9 s each when Pie's Studio is also working: three angles a run.

## 2026-12-29 School, and making the first clip
- `studio/school_ref.luau`: canteen at x 0, gate at x 120. Lenses: canteen `-3.1,4.9,2.6>.35,3.35,-2.1@52r-4`, note `-.8,4,.2>.62,3.3,-1.2@54r5`, gate `118.2,2.6,6.4>120.6,4.6,-9@60r-3`.
- `take.py <name> s3:0.6 ...` photographs acted moments, 4-8 a run. `sync.py <script>` pushes the modules and runs a vault check in this Studio. `frame_checks.sh <frames>` runs look, video and camera checks together.
- After a set is rebuilt, run `unflicker.py SET`: store houses carried 395 flickering pairs.
- `frame.py` puts the stored sets in ServerStorage.Hidden; World.luau now looks there too and puts leftover REF_ sets away.
- First photo of a new set can be black (still loading): run again with `KEEP=1`.
- Grade: black point .195, power .78; frames 0-100 softer (.13, .84) because Dad's coat went solid black. It takes about 0.25 s a frame on the loaded PC.
- A hand prop is judged from the shot's own lens: the milk bottle tipped at the camera read as a white peg. Tip it across the picture, with a coloured label, below the chin.
- A jump inside a shot (Alfie's three ages) is a cut: give each age its own line in `cuts.txt`, or video_check calls it a pop.
- An arc round people who stand close to a wall hardly shows (1.5% a second for 24 degrees). A climb of lens and target together does (10%).
- The baby in the pram fails the recorder's feet test (2.7 studs up) on every frame of s5: it sits in the pram, so this is expected.

## 2026-12-29 Houses at real size (zaiyh rejected the small ones)
- Store houses stand at .95-1.0 of their own size: door 6.3, roof 43-45, against Dad's 5. The end house is at z -51 so it fills the frame over the crowd in s3; at -67 it looked no bigger than before, although it was. Judge size on the picture, not only in studs.
- The recorder once froze a whole shot (s8: "nothing moves"). Compare neighbouring frames after every recording; `out/three-words/big2.sh` did it.
- The school (`school_ref.luau`) still stands at .5 of its own size behind the gate: measure it against Dad before s-shots there are recorded.

## Shots 12-41 staged (2026-12-29)
- **Seats and beds:** the overlap check reads a mesh's collision shape. Set chairs, tables and beds to `PreciseConvexDecomposition` first (a UnionOperation too), or every seated body is a false hit. Then the real faults show: Mum stood inside the counter, Dad's knees in the bed frame, chairs with their backs to the table, thighs sunk in the bench.
- An R6 thigh is as thick as the gap between bench and table. Seated people get slimmer legs (`slim`, `seat`): never seen, no poke through the table top.
- A child under a quilt: the quilt is cloned into the shot's props, like the pram in s5.
- `shot_mix` first measured 12 of 30 shots closer than planned. Wides need the lens far back AND a wide lens (60-77): the rooms only read as rooms after that.
- The jetty ran diagonally out of frame until it was turned to point at the lens; a fir grew out of the cabin roof (measured by raycast, then removed).

## Painted ice and the last fixes (2026-12-29, zaiyh: "make that ice a bit more detailed")
- `ice_tex.py` paints it, `ice_push.py` lays it on the stored lake (24 studs = 1024 px near, a soft copy far). Only while Studio is open: run `ice_push.py` again after `build_world.py LAKE` or a restart.
- Flat snow ovals look fake on painted ice: removed, the snow is in the picture. Their random calls stay, so the cracks keep their places.
- Fir leaves at Transparency .1 stop drawing at about 130 studs (bare poles in s27): far trees get 0 and a brighter colour.
- s23's doorway opened on a flat pink wall: a dusk gradient on a SurfaceGui, snow ground and four of the lake's firs.
- `zfight_fix.py` says `RESULT: ?` when the set is not in the Workspace. Stacked corner bricks swap places at a fixed .04: give each its own offset.
- The recorder repeats a frame now and then (6 in 511): compare neighbours at once and retake 6-frame pieces.
- Grade by place: school .16/.81, birthday and hospital .17/.80, lake .125/.855, so the blacks match and Dad's coat still reads.
- **Before a draft is sent** the hook also wants `approved_check` and `sound_match`. A phone copy keeps the render's sound (`-c:a copy`): ffmpeg's own aac added glitches. Mix with `--tail` = the frames after the last word / 30, or the sound stops before the picture. `snap_captions.py` after `make_captions.py`: captions started one frame before 18 cuts.

## Hospital bed and one bad frame (2026-12-30)
- The store bed's mesh is turned 41 degrees inside itself and its mattress sat .6 under the bedding. `hospital_ref.luau` now stands it straight and raises the mattress. Check a store model's real yaw and top with rays from above before laying anything on it.
- `glitch_scan.py <graded> cuts.txt` found frame 1523 (s41) without its warm lights for one frame; video_check and the frozen test both missed it. Run it on every full recording.

## Thumbnails (2026-12-30)
- Film frames are too dark and small for a thumbnail. Pose one: big face, tears, the 3, front key about 1.0 (1.7 burns the skin), cool rim behind.
- The Studio edit camera drops any roll, even with Focus set again. Shoot upright tiles with roll 0 and stitch them (`studio_rec.tile_plan`); with roll the seams break.
