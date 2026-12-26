# Streetlight: notes

## Decisions
- 2026-12-24 zaiyh picked the idea ("Yeah let's do streetlight") and gave one must: it starts with "In this town".
  That keeps a rule opener the script skill normally bans; here the rule is itself the threat and the cost lands in
  the second sentence. His must wins.
- Length, music and other musts were asked once and not answered. Assumed until he says otherwise: about 1:15-1:30,
  two-song structure with the swap on the turning line, Old Souls as the only reference.
- Script draft 1 sent 2026-12-24 (293 words = 1:26 at 205 wpm). Waiting for `script_yes`.
- 2026-12-24 zaiyh on draft 1: "Pls follow the master prompt but I don't want a long video". Draft 2 cut to
  224 words = 1:06 (the ~1 min column, about 4 h). Cut: the baker (rule shown on a stranger), "Moved where?",
  the teacher and best friend switches, "The lights don't warn you. They pick.", "I light the lamps now."
  Waiting for `script_yes` on draft 2.
- 2026-12-24 zaiyh: "Check everything". Draft 3 (229 words = 1:07) fixes two holes the check found:
  (1) the last line asked "who turned it off" though the switch had just dropped by itself on screen, so the
  answer was "nobody"; the false fix is now "our light came on, then next door's went out" (shows the rule, the boy
  nearly kills the neighbours) and the last lines point at the ladder: "But his ladder was on our post that night.
  And I still don't know why." (2) the baker is back (11 words) so the rule is shown on a stranger and
  "gone by sunrise" is planted before Mr. Pike pays it off.
  Checked and fine: no overlap with the old Lanterns video (different premise), no reused names or five-word runs,
  title rules, gates.json valid, session hook reports streetlight as the live video, both One More Second songs are
  in `audio/one-more-second/` (music_upbeat_beginning.m4a, music_sad_ending.m4a).
  Not checkable before the voice exists: real read time and how lines sound aloud.
- 2026-12-24 zaiyh asked for the script compared with the Old Souls script and its retention devices used.
  See `script-vs-old-souls.md`. Draft 4 (240 words = 1:10) adds: "It doesn't say which one.", "Bed, love.",
  Pop and Click, and a turn after the twist ("One a month, son. You pick now.") with the last line
  "And now I pick who dies next." Waiting for `script_yes` on draft 4. Draft 3 is commit b4479621.
- 2026-12-24 zaiyh on draft 4: "I like this a lot better." NOT counted as `script_yes`; asked him for a plain yes.
- ANIMATION MUST (zaiyh 2026-12-24): "The animation shouldn't rely exclusively on narration and moving cameras."
  His seven beats and the acting for every other line are in `animation-direction.md`; each of his seven gets its own
  shot row and storyboard still.
- 2026-12-24 zaiyh rewrote two places (draft 5). Ending, his words: "Mum packed my lunch the next day too. That
  night, another streetlight went out. And somehow, I already knew which switch to pull." Switch line, his words:
  "Then I saw a switch covered in dust. It was the only one without a name." and "Visually, make it noticeably older
  than the others. This should feel like something that was never supposed to be touched." (a look MUST for the prop).
  My one change to fit his ending: Pike's "One a month, son. You pick now." became "You pick now, son.", because a
  light going out the very next night contradicts "one a month". The ladder-on-our-post last line is gone.
- `script_yes` 2026-12-24 16:24 (his words in gates.json). Final script 239 words. The script stage took 3.4 h on
  the clock against 0.5 h planned: five drafts on his notes. The 4 h plan restarts from here.
- zaiyh 2026-12-24, during the voice stage: "when doing everything, reread the master prompt. And please focus
  heavily on the animation and the views." Reread MASTER-PROMPT and the stage file at the start of every stage.
  "The views" is read as the camera views (wides, world, shot mix); ask if he meant view count.
- MUSIC (zaiyh 2026-12-24): "For the soundtrack use the same soundtrack from the last video made". That is the
  One More Second music: its two songs, swap on the turning line. Swap point proposed: "I pulled it."
- Open question proposed for the comments: who turned the boy's switch off (did Mr. Pike set it up?). It carries
  zaiyh's "was the boy right to move it". Needs his yes.

## Story in 3 sentences
A boy's streetlight goes out, which means his mum dies by sunrise. In the lamplighter's shed he learns a dark light
cannot be relit, only moved to another house. He moves it to the one switch with no name: the lamplighter's own, who
had waited sixty years for someone to do it and hands him the ladder.

## Plants and payoffs
- Mum packing tomorrow's lunch -> "Mum's lunchbox" at the choice -> "packed my lunch the next day too".
- Ladder on our post, shed door open (he never does either) -> he set it up -> "who turned it off".
- "gone by sunrise" (the baker) -> Mr. Pike gone by sunrise.
- The switch with no name, just dust -> his own.

## Hour plan (sent 2026-12-24 13:00)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard stills 0.5 h,
recording 1.25 h (1 h per minute), final 0.5 h. Total 4.75 h. At 1:26 the recording line is 1.4 h, total 4.9 h.

## Time spent
- Stage 0 + script draft 1: 13:00-13:25 (0.4 h of the 0.5 h line; voice still to do).

## Voice take 1 (2026-12-24)
- Adam - Dominant, Firm (premade pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 822 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/52LwpY0WlmUzXkiKprTU). One voice reads every line, Mum and Mr. Pike too.
- Raw 82.5 s / 174 wpm, 239/239 words aligned (interpolated: streetlight x2, lamplighter: the model hears two words).
- `slow_section.py raw.wav words_v1.json narration.wav words.json 181 238 1.14 0.35 1.0 0.6` with VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Section = "Down the street" to the end, 178 wpm.
- Result: 70.2 s, 206 wpm, median pause 0.31 s, voice_check no problems. Pitch 115.1 Hz raw -> 140.4 Hz
  (One More Second 152 Hz, Old Souls ~186 Hz). `audio/streetlight/narration.wav` (gitignored); words.json here.
- Chopped-word check: `listen.py` could not run (its small.en model is not on this PC and downloads are off), so the
  timed file was re-transcribed with align.py's model instead. Every word was found except "Pop.", which it heard in
  the raw read but not after timing: that word needs zaiyh's ear. Nobody has listened to this file.
- First word starts at 0.30 s, not on frame 0: trim in the mix.
- CLOSING LINE SLOWED (2026-12-25, zaiyh in the Memory Shop chat: "Slow it down"). `speed_up_voice.py` had played the
  last sentence at 1.2 inside a 1.0 section. Only "And somehow, I already knew whose switch to pull." was rebuilt at 1.0
  (same settings, VOICE_PITCH_ST=3.5) and joined in the silent pause before "And" (67.261 s); every sample before
  that is the old file's. The line is 2.98 s again, as it was read (was 2.48 s). Last word now ends at 70.52 s (was
  69.98), file 70.76 s, 204 wpm, median pause 0.31 s, voice_check no problems, 0 chopped words, pitch 140.4 Hz.
  Old file kept as `audio/streetlight/narration_fast_ending_backup.wav`. Transcriber on the last 13 s: every word
  there; it hears "who switched" for "whose switch" in the new file, the old file and the raw read alike (a
  soundalike in the read itself). Nobody has listened to it.
- SHOTS STILL TO RE-TIME for that: cuts move for s63 (67.50 -> 67.54), s64 (68.35 -> 68.56), s65 (69.07 -> 69.42)
  and the end (69.98 -> 70.52, hardcoded in `studio/build_v2.py` line 14) = 17 more frames at 30 fps, all inside
  s63-s65. shots.md's seconds for those three rows and its "last word at 69.98 s" line are old until rebuilt.

## Studio (2026-12-24)
- Studio was closed; opened by its exe on place 3newwwww (know-how line 131). `REC_STUDIO=93e260a4-ed8b-45d7-a6b9-956bb2e04901`
  until the next restart. The place took about 4 minutes to load before the bridge connected.
- `library/sets/lamp_lane/build.luau` -> `workspace.SetLampLane` at (52000, 0, 0), about 4,100 instances: 16 terraced
  houses (odd numbers left, even right; the boy at 7, dinner family at 5, the baby at 9), one streetlight per house
  (`Lamps.Lamp_<n>`: Glow, Pool, Moths), the dead bakery corner, the lamplighter's works and Mr. Pike's cottage closing
  the far end, a hill of lit houses, a clock tower, notice board with the rule, bunting, chimney smoke, moths.
  Run: `run_set.py library/sets/lamp_lane/build.luau 300`.
- `studio/SLMoods.lua`: seven moods (lane, kitchen, shed, dinner, dawn, morning, lastnight). First values, not tuned.
- `studio/peek.py`: viewport grab for me only (no polish, no gate). Its stills are NOT sendable: the send check wants
  look numbers on recorded stills with the cast in them.
- Not built yet: the three interiors (kitchen in 7, dining room in 5, the switch wall in the works), the cast, the
  hero props (lunchbox, ladder, switch wall, the nameless switch), the people and animals of the living world.

## 2026-12-24 16:57: street rebuilt after zaiyh rejected the first build
- His words: "the streets are way too close. I don't like that build at all." "the street is like super small. You got to make it bigger... the houses are too close. There's no type of like landscape to it. It's just houses... Please watch Old Souls for how they did their layout from cities, streets." "Don't recycle sets unless the plot calls for it too. Let's try to be creative and different in our builds." "If you don't think old source has enough reference to how streets were built, please let me know."
- Reference is enough for layout: the channel's Hexed video (valley town). Numbers and the v1/v2 table: `layout-vs-old-souls.md`.
- Lamp Lane v2 was rejected too ("this is a world not a set"). zaiyh then sent the full brief (`environment-brief.md`), said "Ok and we don't need the current town", and on the map: "The map always gets built around the story do what's needed to be done to get the correct results".
- **Wickham (town v3) is built in Studio** at 52000 under `workspace.Wickham` (Buildings, Lamps, Dress1-3, Nature, Interiors). Source: `library/sets/wickham/`. Rebuild everything: `library/sets/wickham/build_all.py` (order: terrain, buildings, dress1, dress2, dress3, nature, interiors; `build_all.py dress2` restarts from a stage). One stage: `run_wick.py props+dress2`.
- Coordinates: PLAN coords (x east, z north), Roblox X = -x, so the build matches the map. Terraces by z: <40 ground y 2, 56-80 y 5, 96-166 y 8, 182-206 y 11, 222+ y 14.
- Story places: H7_Boy (-43,132) kitchen inside (`Interiors.Kitchen7`, counter under the front window, `Lamp_7` straight outside); H5_Family (-47,106) next door over the shared wall (`Interiors.Dining5`, two chairs with backs to the window, `Lamp_5`); H9_Baby (23,142); H2_Bakery (27,12) shut, `Lamp_Bakery` dead; H6_Empty (17,110) `Lamp_6` dead; Works (46,246) on the hilltop with `Lamp_Pike` outside Pike's window; baker's fresh grave in the churchyard.
- Looking at it: `projects/streetlight/studio/peek2.py <name> <day|wick> <ex,ey,ez> <tx,ty,tz> [fov] [roll]` in PLAN coords ("day" = flat diagnostic light; "wick" = the night mood in SLMoods.lua); `sheet.py` makes contact sheets.
- NOT done: the lamplighter's hall and its wall of switches inside Works (doors shown shut for now; the code to adapt is in `library/sets/lamp_lane/interiors.luau`); ladder and lunchbox props; nothing moves yet (parts that should sway or turn carry a `Sway` or `Spin` attribute for a mover script); no cast; tune_check and look_check not run.
- Traps met building it: window panes sat inside the wall (invisible) until moved to the surface; ground patches must be many small balls with their top at the ground (one ball makes a mound, a cylinder makes a plateau on a slope); the lantern's own tray shadowed its light pool; 4-stud meadow grass hides graves and yard props, so anywhere people live is LeafyGrass.
- Studio id this session: 93e260a4-ed8b-45d7-a6b9-956bb2e04901 (changes when Studio restarts).

## Wickham v5: straight rows (2026-12-24, after "lined up like a regular neighborhood")
- Layout is the PLOT table in `library/sets/wickham/buildings.luau`: Lamp Street is x = 0, every front 16 from it; Chapel Row is z = 152.5, every front 13 from it; works closes the top (front z 240); lamps on the verge (x = +-10). Terraces: z<=44 0, 56-108 3, 118-184 6, 194-216 9, 228+ 12.
- Story places now: H7_Boy west row z 150 (faces down Chapel Row), H5_Family next door z 131, H6_Empty and H9_Baby opposite, bakery east row z 8.
- Built bare: terrain, buildings, lamps, bridge (`bridge.luau`, split out of dress1). NOT rerun: dress1-4, nature, interiors, life. They hold absolute positions from the old bending lane (market stall, signpost, green, alley, trees) and must be re-placed one piece at a time, checked from above, before running.
- Layout sheet sent: out/streetlight/send/Wickham 7 - rows layout.jpg. Waiting on zaiyh.

## 2026-12-24 town approved; hall and cast built
- zaiyh on the dressed straight-row town (sheets Wickham 8 and 9): "Yes continue".
- Hall: `library/sets/wickham/hall.luau` -> `Wickham.Hall.WorksInside` (SwitchWall with Sw_1..Sw_16 on the second row, Sw_7 down, Sw_9 bootee, Sw_Nameless at the viewer's right; PikeCorner by the window at works local x +8.75; Flat_Front/Left/Right lining models). Old hall coordinates are mapped by `at()` with x mirrored.
- Cast: `projects/streetlight/studio/cast.luau` -> `ServerStorage.SL_Cast` (Boy from Eli, Mum from Mom, Pike from OMS Harlan; Dad5, Mum5, Kid5a, Kid5b, Gran5; Baker2, Carter, Widow, LaneKid1, LaneKid2). Lineup at world X 53000 (plan x -1000). Catalog sheets in assets/roblox/clothing/streetlight/.
- Still to do before the look gate: hall lighting and readable signs, emotion faces per lead, mover script (Sway/Spin/Drift attributes), ladder and lunchbox props, gate stills with cast on each set.

## 2026-12-24 (later) cast approved; props, mover, gate stills, shot plan on paper
- zaiyh on the hall and cast sheets: "It's good continue".
- Cast fixes after that: Kid5a and Kid5b re-dressed (period knit and trousers, Kid5b now from master S6), every character in leather shoes, any "backpack" accessory stripped (the boy came with Eli's school bag).
- Hero props are catalog meshes in `studio/kit.luau` -> `ServerStorage.SL_Kit`: black tin Lunchbox (9179904256, x1.5) and Ladder (four stacked copies of 12609973001 at x1.5 = 15.6 tall). NOT yet sent to zaiyh as close stills beside an Old Souls prop (stage 3 hero prop rule).
- Hall: floor raised 0.35 (terrain was poking through), ceiling is planks (plaster read as rock), pendant and wash light brighter, own mood `hall` (shed lifted).
- `studio/SLMove.lua`: everything tagged Sway / Spin / Drift moves as a function of time (256 swaying, the mill wheel, 44 drifting). Call `Move.at(t)` each frame in the shots script.
- Look gate: `studio/SLGateStills.lua` (sets lane, kitchen, hall, dinner; cameras in plan coords) + `studio/gate_set.sh`. The Studio window must be MAXIMIZED or the stills come back with black bars.
- Look gate results so far (street set, 6 stills with cast): first run failed 9 of 14 tune_check measures (too blue: warmth 0.02; brick and cobbles 1.7x Old Souls' detail; 5 small lights a frame against 40-70). Changes made: `wick` mood warmer and less hazy, lamp pools and glows up (`studio/wick_light.luau`, rerun after buildings), a star dome (`library/sets/wickham/stars.luau`), recorder soften on (REC_SOFT=1) with a little grain. Best hand-tuned run: 4 fails (warmth 0.175, p99 0.82, small lights 12, grain) and look_check black +5 points. `tune_search.py` now honours REC_SOFT so the search can finish the job. Kitchen, hall and dinner not graded yet.
- Faults seen in the gate stills (2026-12-24): kitchen and dining room are flat orange; the dinner table is part-built cylinders (tureen, jug) that read as blocks; Dad5 has red eyes and Kid5a a modern grin (their masters' faces); Mum's arms stick out stiff at the counter; the window bars cross Mum's face from outside. (2026-12-25: props rebuilt, Mum posed at the lunchbox, stills moved to the plan's angles: see the 01:00 section. The family's faces stay: zaiyh approved the cast sheet and the plan shows them small or laughing.)
- Shot plan on paper: `shots.md`, 65 shots, 0.93 a second, median 1.04 s, mix W 23 / F 26 / M 23 / I 18 / C 9. Rows live in `studio/mkplan.py`. Waiting for plan_yes. Open points listed at the top of shots.md (voice says "shed" but the set is the works; Pike's relief face not drawn; the boy in Pike's cap at the end is my addition).

## 2026-12-24 (night) plan approved; first scene (V1, s1-s7) staged
zaiyh: "Shop plan is approved." (`plan_yes`). The look gate on the street was NOT passing when he said it (told to him).

**Files.** `studio/v1_body.lua` is the shot code (30 fps, 291 frames, cuts at frames 0 / 64 / 120 / 148 / 183 / 225 / 252).
`studio/build_v1.py` joins it with the head of `SLGateStills.lua` (everything above `local VF = 44`), OSCam, R6Actions and
`gait.lua` into `studio/V1Shots.lua`. `sh studio/v1_run.sh <name> [raw]` runs overlap_check, tech_check, shot_mix, the
recording, video_check (and look_check on a graded pass). `studio/v1_clip.py <frames>` makes the clip and the
beside-Old-Souls clip into `renders/streetlight/`.

**Set changes made for this scene (zaiyh has not seen them yet):**
- No. 7's garden path had a terrain mound (actors stood a stud high). `library/sets/wickham/path7.luau` copies the
  flat strip of terrain next to it over the path, re-lays the three flags and the door mat (last stage of build_all.py).
- No. 7's door knob moved to the north edge (the door hinges on the south jamb so the two coats on their pegs show).
- The old garden gate swung back flat against the wall (it blocked the lens through the gate).
- His bike moved from beside the door to the garden's north wall (it stood where anyone using the door walks).
- No door lantern at no. 7 (`life.luau`): the streetlight is the only light on their step, so the step can go dark.
- String lamps across Lamp Street (211 bulbs), a dome of small stars, more haze in the night sky.
- Fireflies: OFF since 23:00 (`FIREFLIES = false` in the shared head; the calls stay in the shots). They were made
  because tune_check counted 0-11 small lights in the close street stills against Old Souls' 40-70. For an hour all 100
  sat in one clump (my `hash("ff" .. i)` barely changes between neighbouring names); spread out and kept off faces they
  are 3-5 px specks that read as dust, and zaiyh never asked for them. The small-lights number is met another way: the
  street gate's first still now looks along the west row (lamps, lit windows, string lamps) instead of at a brick wall.

**Where the plan and the staging differ (say so when sending):**
- s1: the pair is not seen under their lamp (their garden wall hides them from the road's middle).
- s2: the lens is inside their garden, south of them (from the road the lamp post and the wall were in the way).
- s3: from beside the lamp looking down, not a neck-height front 3/4: two people do not fit a 9:16 waist frame side
  by side, and from above both upturned faces are clear.
- s4: no Carter turning (he walked through the lens); the lamp dies over four frames, not one (a one-frame cut to
  black is a whole-frame jump for video_check).
- s6: fov 28 from 8 studs back inside the hall. His head leads the turn over 19 frames and his body follows by 30%
  (a whole-body turn in 9 frames was six whole-frame jumps for video_check); Mum stands a little north in the doorway
  so her sleeve stays off his face.

## 2026-12-24 23:00 zaiyh on the time: "25 to 30 hours is pretty high. Very high."
His words, after my estimate of 25-30 more hours: "Hold on now. 25 to 30 hours is pretty high. Very high. My videos never
took this long before on my other computer. And it shouldn't be that much of a difference." Lesson and rules are at the
top of `lab/lessons.md`, in stages 3 and 6 and in MASTER-PROMPT 5b. What changed here:
- One recording per scene, raw; `scripts/roblox/grade_frames.py <raw> <out> --set wick` grades the raw frames afterwards
  with the recorder's own look pass on several cores (env as for a graded recording: REC_SOFT=1, REC_SETGRADE=...).
- `scripts/roblox/tune_fast.py <raw stills> --start "GAIN=.. ..."` searches a grade on several cores and scores
  tune_check's 14 targets and look_check's brightness and black share together. Never run it WHILE a recording runs
  unless there are cores to spare.
- Scenes are staged as a batch and checked on one sheet (`out/streetlight/sheets.py <frames> <tag>` makes the 1-fps
  sheet and the first / middle / last sheet).
- Estimate given to him at 22:46: 10 to 14 more hours of work for the whole video; pace to be reported after the next
  scene (ten shots over an hour = tell him at once).

## 2026-12-25 00:50 first scene SENT for `v1_yes` (no answer yet)
Sent: `renders/streetlight/Streetlight V1 - first scene.mp4` (9.7 s), `Streetlight V1 beside Old Souls.mp4`, and
`out/streetlight/send/Streetlight street look - approved vs now.jpg` (stage 3 rule 5: Wickham 9 over the look stills now).
Checks at the send: overlap 0, tech PASS, shot_mix PASS (part), video_check PASS on the raw frames (motion 4.16 = 75%,
frozen 0, pops 0), look_check PASS on the graded frames (sharpness 0.90x, detail 1.25x, brightness 1.02x, black 17.1 vs
18.0). look_deep on the clip: 18 of 41 measures off against his whole video (warmer 0.150 vs 0.078, acting motion 0.96
vs 1.78 px a frame, zoom 5.4 vs 3.8 %/s, fewer small lights 26 vs 51).

**The street's look (mood `wick` + grade), final for now:** Exposure 0.0, Contrast 0.08; every street lamp's light at
0.72 of the first build (PointLight 1.3, SpotLight 2.45, also in `library/sets/wickham/common.luau`); grade in
`studio/setgrade.json` (GAIN 0.92 COOL 0.022 LIFT 0.69 BP 0.0122 GAMMA 0.46 GBP 0.0269 GMID 0.9341 GWARM 0.084
GSAT -0.17 GSOFT 0.7218 SHARP 0.1603 GRAIN 0.0015). Official stills: tune_check **13 of 14** (contrast 0.263 against a
limit of 0.26), look_check PASS (black +2.9 pts, brightness 1.09x). Contrast and deep blacks trade against each other
here (12 directed tries, one 45-try search, Studio contrast 0.08 and 0.02, lamp light 1.0 / 0.78 / 0.72): one of the two
always misses by a hair. I stopped tuning and showed him the look beside the approved one; the gate stays open until
he says the look is right or the number passes.
- The look stills now reset Lamp_7 themselves (the scene left it at 1.5x and the same grade then read 0.266), and the
  scene's `finish()` puts it back to its built strength.
- `scripts/roblox/tune_fast.py --look <raw scene frames>` adds look_check's four numbers on the clip's own frames to
  the score: a grade that passes on the six stills can fail on the clip (closer, darker shots).

**Motion.** Dimming the street took the raw motion number from 74% to 66% (FAIL) with the same animation. What brought
it to 75%: the kids run 9 studs nearer in s1 as the plan row says ('through the nearest pool'), Carter starts 3 studs
nearer and passes their lamp as he touches his cap, Mum swallows and holds a breath in s7 (plan row). The lamp's buzz
in s1-s2 (plan row) is in, but adds little: the pair is lit mostly by the moon and the sky, so even a dip of their
lamp to 0.35 darkens the frame by only 15%. `REDO="0-63 252-290" sh studio/v1_run.sh v1raw raw` re-records only those
frames; `grade_frames.py ... --only 64-290` regrades only those.

**Faults found by eye and fixed before the send:** Carter's cream shirt read as a bare back under the lamps in s1
(tinted slate: `shirtTint` in `studio/cast.luau`, and on the master, the lineup and the live actor); the extra light on
the pair (`Key7`) was still at its old strength after the lamps were dimmed (5 -> 3.2 in s1-s3; Mum's face in s3 is
still the brightest thing in the frame, luma 0.83, not clipped); the clip builder dropped the mono voice 3 dB.

**Still different from the plan rows (told to him with the send):** s1 the pair is hidden by their garden wall; s2 the
lens is inside their garden; s3 from beside the lamp looking down; s4 no Carter turning and no dog; s6 fov 28 from
inside the hall; no fireflies, no cat on a wall, no washing in view.

**Time.** 23:10-00:50: 1 h 40 min for the street's look numbers, the motion number and three partial re-recordings.
The first scene took 3 h 43 min from the plan's approval (21:07) against a 0.5 h budget line.

## 2026-12-25 01:00 on: the indoor rooms, while the first scene waits for `v1_yes`
Nothing after s7 is staged or recorded before his yes. This is stage 3 work that was still open.
- **Found:** the kitchen and the dining room were dressed with plain shapes (cylinders for plates, cups, kettle, tureen
  and jug, a box lampshade at head height, neon balls for candle flames, a flat neon panel for the fire). Rebuilt in
  `library/sets/wickham/interiors.luau` with a small kit: ladder-back chairs, stepped enamel pendants (1 stud drop in
  the kitchen, 1.5 over the table), copper kettle with spout, handle and steam, iron pan, mugs with handles, banded
  plates, place settings, a round loaf and slices, apple, jam jar, brass candlesticks with particle flames, an open
  soup tureen with ladle and steam, jug, a roast for Dad to carve, bread basket, a brick hearth with logs and a
  particle fire. Rebuild: `run_wick.py props+interiors`, then `studio/interior_light.luau`.
- **The lunchbox** is now `Interiors.Kitchen7.Counter.Lunchbox` (a Model: black tin, white lines, handle, clasps),
  and it OPENS: `Lid` is a Model pivoted on the hinge (attributes HingeY, HingeZ on the box). It replaces the catalog
  mesh in `SL_Kit` for every shot (that mesh cannot open; s9 and s58 need the lid).
- **Counter layout** (Mum stands at room x 2.4 facing the window): cloth with two slices straight in front of her,
  the open lunchbox and the apple to her left, her tea and two plates further left, board, loaf, knife and jam to her
  right. R6 arms hide the hands from either side, so the s9 insert is shot from the window end of the counter.
- **Room coordinates:** kitchen plan x = -22.5 - lz, z = 150 - lx; dining room plan x = -23.5 - lz, z = 131 - lx
  (lx along the front wall, lz into the room from the street); both floors at y 9.42.
- **Look stills are the plan's own angles now** (`SLGateStills.lua`). Two plan rows do not fit their room and get
  solved when those scenes are staged: s9 asks for the dead lamp through the window above her hands (from the counter
  insert the lamp head is 46 degrees off the lens: s8 or s10 can carry the lamp instead), and s27 asks for a lens
  behind Dad (the wall is half a stud behind his chair: move the table east or shoot past his room-side shoulder).
- Grade search (`tune_fast.py`, 45 tries a room) running for kitchen, dining room and hall; then the official stills.
- Mr. Pike needs three new faces before the hall scenes: tired talking (s32), relief (s50, a close-up) and relief
  talking (s51). His face is the accessory `Accessory (Meshes/nladeAccessory)`, texture 106061474953489.

### 01:45 on: Mr. Pike's faces, the hall, real props (still before `v1_yes`)
- **Mr. Pike's faces are done:** `studio/pike_faces.py` redraws his own face (found in Studio's cache) as tired, tired_talk,
  relief, relief_shut, relief_talk; `studio/faces_upload.py` uploads; ids in `assets/roblox/talkfaces/streetlight/ids.json`.
  Checked in recorded close-ups (`gate_set.sh pikefaces raw`). His fringe hides his brows: eyes and mouth carry it.
- **Change to the approved cast:** Pike's moustache sat between his eyes in every posed rig, and white hair came through
  his cap. Both fixed in `studio/cast.luau` (`fit`). An accessory only stays moved if its Handle's ATTACHMENT moves.
- **The hall was cut in half** by the building's outside trim, built as a solid slab in all 20 banded buildings
  (`common.luau`; now four strips). All 16 rows of switches show. The hall was also half a stud under the real floor.
- **The switch wall:** levers had been sunk into their plates and every tag, street plate and header faced the wall.
  Now levers stick out, and all 320 tags carry a number and a family name; no. 9 has a paper tag BABY ROSE.
- **Real models** (Studio's mesh tool: `studio/gen_props.py`, `gen_seat.luau`, ids in `gen_props.json`, stored in
  `ServerStorage.SL_Gen`): old unnamed switch, lunchbox, Pike's armchair, stove, mug. Cobweb: `studio/cobweb.py`.
  - `SwitchWall.Sw_Nameless`: `Lever.CFrame = Pivot * Angles(rad(deg),0,0) * LeverRest`, deg 0 to -115. `WebLever` tears.
  - `PikeCorner`: attributes SeatAt, SeatY, ArmY. The lunchbox (`Counter.Lunchbox`): attributes Hinge, LidRest, ShutDeg (-100, checked shut). It replaces the part-built box above.
- **Rebuild:** `run_wick.py props+tableware+interiors`, `props+tableware+hall`, then `studio/interior_light.luau`.
- **Room look, 2026-12-25 03:20 (OPEN, zaiyh picks cool or warm):** setgrade.json holds the WARM grade.
  - Why: the cool grade that suits tune_check (warmth 0.08-0.15) turned Mr. Pike's hair and skin blue-white. Four Old Souls room frames measure warmth 0.18-0.45; the target is a median of all his stills, outdoors included.
  - How: new grade key `NEUT` (studio_rec.py, default 0.3 = as before): share of the frame's colour cast removed. 0.05 keeps a lamplit room warm. Hall bulb 1.7 -> 0.95, wall glow 1.5 -> 0.7, ambient up.
  - Official, warm: kitchen tune 5 misses, look FAIL (sharpness 0.71x); dining room tune 3, look PASS; hall tune 3, look FAIL (detail 0.84x, black +5.9 pts).
  - look_deep on separate stills: pass `--stills --every 1`, or it measures one still of six and spends minutes on motion.
  - To fix when staged: from the children's side the dining lamp hides Gran's eyes (dinner still 4).
- **Do not change in the kitchen:** cream walls, bare window. The recorded first scene shows them through the window.

## Time spent (clock times of his messages; 4 h budget from 13:00)
- 13:00-16:25 ideas, script with his three rounds of notes (compare with Old Souls, animation carries the tension,
  the ending), voice take 1, first street build. Budget line 0.5 h + part of 1-1.5 h.
- 16:25-18:35 the town: too close and too small, "a world not a set", "not enough buildings", "houses need to be lined
  up" (hand-placed), then "Alright let's get started". Budget: inside the 1-1.5 h sets line.
- 18:35-19:50 hall, cast sheets ("It's good continue"). 19:50-21:07 the 65-shot plan ("Shop plan is approved.").
- 21:07-23:10 first scene: seven shots staged, three raw recordings, the street's look numbers still open. Budget 0.5 h.
- 23:10-00:50 street look to 13 of 14, motion back over the line, eyes fixes, clip built and sent (11 h 50 min in all).

**Things that cost time (keep):**
- R6Actions `RA = { up, out }`: for the RIGHT arm a NEGATIVE `out` swings it inward across the body (measured in
  Studio: hand positions before and after). Do not trust a guess: print the hand and the target.
- A check run that stops mid-scene leaves the door open; the door parts are then outside the "find the door" box on
  the next load. Door parts are now also found by their `Rest` stamp.
- Terrain: FillBlock cannot cut a mound precisely; ReadVoxels of a good strip + WriteVoxels over the bad one does.
- Portrait frame: at a full shot the frame is about 3.5 studs wide, one R6 with arms is 4. Two people only fit
  stacked in depth, the back one higher (lens above them) or to one side and partly covered.

- STORYBOARD SENT (2026-12-25 05:26): all 65 shots staged in `studio/v2_body.lua` (s8-s65) on top of the approved
  first scene; `studio/build_v2.py` writes `V2Shots.lua` (2,116 frames, end time read from words.json);
  `studio/v2_checks.sh` runs overlap, tech and shot_mix in under a minute; `studio/v2_story.py` makes the storyboard
  (middle frame + words), `studio/v2_sheet.py` the first/middle/last sheets. Numbers at send: look_check PASS (0.88x
  sharp, 0.87x detail, 0.94x bright, black 18.1 vs 18.0), overlap 0, tech PASS, shot_mix W23 F31 M35 C3 I8.
  look_deep on the 195 stills: 15 of 36 lines off, mostly the warm rooms (warmth 2.28x, shadow warmth 4.67x), fewer
  small lights (0.49x) and no sky (0.03x). Rooms stay warm: he was asked warm or cool and did not pick.
- STAGING DIFFERS FROM THE PLAN, told to him: s13 widow stays on the step (bakery doorway is solid brick); s26/s27
  swapped setups (lamp 5 hangs at y 20-22, too high to see from any seat, so "went out" is shot from the road with the
  lamp over their lit window and the family acting inside); s57 cap on the chair, not the hook; number 5's table raised
  0.46 so seated legs fit under it; the jug moved off the line to the girl's face.
- NEXT: reviewer on `out/streetlight/v2f_sheet_*.jpg`, fix and re-check on stills, then ONE raw recording of 2,116
  frames (about 70 min) graded in batches while it records, then the edit.

## 2026-12-25 05:26-12:30: "Yes, continue", glitching walls, reviewer round 1, re-staging
- zaiyh 06:05: "please make sure that some of the walls are not glitching." z-fight scan found and separated 1,665
  overlapping wall faces (0 left) and the town builder no longer makes new ones. Asked him which shot he saw it in; no
  answer yet. The full recording goes through `flicker_check.py` before he sees it.
- Reviewer round 1 on stills: FAIL, 14 faults (`gates.json` reviewer_run). All re-staged in three passes (`v2_body.lua`).
- Studio's id changes when its connection resets, not only on restart (12:10 today, same process): scripts now take
  `REC_STUDIO` from the environment. Now `66dbd2c0-4a69-4b43-bab0-43c89353133a`.
- `build_v2.py` NUDGE = {40: -0.13}: s40's picture starts 0.13 s early so s39 (no face) is 1.0 s.
- Set facts (plan coords): bakery is a solid block, pavement y 2.00, step top 2.45, road 2.80; the memorial floated
  0.38 above the step (lowered; flowers and stems hidden, candles out, only the jar of dead flowers left). Pike's window:
  post at x -11.86, middle bar -9.75, glass z 239.97. A lens at z > 237.4 west of it sits behind the post.
- Switch 7: its name plate reads only from a LOW lens straight in front (knob hangs over it otherwise).
- R6: a face is a decal, gone in profile (turn body AND head to within 40 degrees of the lens); a raised near arm covers
  the face, so raise the far arm; the hand is only the end face, seen from below an arm is a sleeve.
- A ladder reads only flat side to the lens.
- STAGED DIFFERENTLY FROM PAPER (name these in the V2 send): s12 broom on the pavement round the crate; s13 she turns away
  instead of going in; s22 face, plates not readable; s23 lens at knee height; s24 one hand; s25/s47 he is out in the
  yard, not holding the frame; s30 small lift of the mug, no drink; s31 bench in front, no ledger; s34 from the wall side;
  s49 from the road; s51 no boy behind him; s53 seen from the doorway; s54 the ladder stops half way up; s57 cap on the
  chair back; s64 lens at the wall; s65 the last switch of the bottom row, no name readable.

## 2026-12-25 13:00: reviewer round 2 (FAIL, 12 faults; 19 of round 1's gone) and its fixes
- Hall window wall: a real 0.08 open slit between plaster panels (`Flat_Front`, top 25.50 vs 25.58), closed on the live
  set (attribute `Slit0` = old size). A z-fight scan cannot see a slit; the gap scan over 422 wall panels finds no other.
- Works window glass: material Glass bent the picture (Pike's head looked sliced in s51): SmoothPlastic, 0.94 clear
  (attributes `Mat0`, `Tr0`). Pike's cap 1.06x and up 0.05, his hair 0.95x (attribute `CapFit`): spikes came through.
- s65: the plates of the last three columns go blank in this shot only (`endTags`), so no name can be read when paused.
- s55 Pike stands beside the boy and reaches across; s40 he points first, then shows his face from ~0.6 s; s29 ends over
  his shoulder; s30 lens up, blanket low; s22 lens back, whole head in; s62 bulbs in front of the dead lamp out.
- Reviewer round 3 (last): 7 small faults, all fixed on stills. The big find: EVERY window of the town (over 200) had its top
  frame bar 0.02 short of the stone above it (`FrameH`, attribute `Slit0` = old size): a dashed line that twinkles on a moving
  lens. Closed on the live set and in `library/sets/wickham/common.luau`. Chair throw 0.2 forward (`Fwd`), the mug's tea hidden,
  one of each overlapping washing pair slimmed 0.03 (`Zf0`), `CapFit2`. zfight_scan PASS afterwards.

## 2026-12-25 18:40 V3: sound only
- zaiyh on V2: "It looks good. However, I don't care for the risers you added. The clicking sound effect in the beginning was hard."
- Picture copied from V2 (`studio/swap_sound.sh`). Lamp fizz at one level with `electric_soft`, clock with `clock_soft`; steam fizz, snaps and three short wind gusts removed; shed door 6 dB softer. `studio/swell_check.py` measures build-ups and clicks.
- Still open: right to use the two songs on YouTube.

## Final (2026-12-25)
- zaiyh: "Yes, it's final" (V3, 65 shots, 72.0 s). Upload file: `renders/streetlight/Streetlight V3 final.mp4`; phone copy beside it.
- 2026-12-25 22:20: that file is now the best-quality render (203 MB, 23.6 Mbps, from the graded frames, sound clean against the mix); the first 11 Mbps file and phone copy, which had short sound glitches, are in `out/streetlight/old ...`. zaiyh uploads from the PC.
- Thumbnail: zaiyh picked "A, the boy" (2026-12-26): `renders/streetlight/Streetlight thumbnail A - the boy.jpg`.
- Not confirmed: the right to use the two songs on YouTube. The hand-made set fixes are saved: place "3newwwww" saved to Roblox 2026-12-25 18:47 on his yes (Studio log: "Saved new changes").
- Open for next time: camera zoom 1.52x, acting motion 0.71x, warmth 2.16x Old Souls; kitchen tune_check FAIL; about 30 h against a 4 h budget.
