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
- Faults seen in the gate stills, still open: kitchen and dining room are flat orange; the dinner table is part-built cylinders (tureen, jug) that read as blocks; Dad5 has red eyes and Kid5a a modern grin (their masters' faces); Mum's arms stick out stiff at the counter; the window bars cross Mum's face from outside.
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
- Fireflies: 100 small lights drifting BEHIND whoever a shot looks at (`fireflies()` in the shared head), because
  tune_check counted 0-11 small lights in the close street stills against Old Souls' 40-70.

**Where the plan and the staging differ (say so when sending):**
- s1: the pair is not seen under their lamp (their garden wall hides them from the road's middle).
- s2: the lens is inside their garden, south of them (from the road the lamp post and the wall were in the way).
- s3: from beside the lamp looking down, not a neck-height front 3/4: two people do not fit a 9:16 waist frame side
  by side, and from above both upturned faces are clear.
- s4: no Carter turning (he walked through the lens); the lamp dies over four frames, not one (a one-frame cut to
  black is a whole-frame jump for video_check).
- s6: fov 26 from inside the hall (6 studs from him).

**Things that cost time (keep):**
- R6Actions `RA = { up, out }`: for the RIGHT arm a NEGATIVE `out` swings it inward across the body (measured in
  Studio: hand positions before and after). Do not trust a guess: print the hand and the target.
- A check run that stops mid-scene leaves the door open; the door parts are then outside the "find the door" box on
  the next load. Door parts are now also found by their `Rest` stamp.
- Terrain: FillBlock cannot cut a mound precisely; ReadVoxels of a good strip + WriteVoxels over the bad one does.
- Portrait frame: at a full shot the frame is about 3.5 studs wide, one R6 with arms is 4. Two people only fit
  stacked in depth, the back one higher (lens above them) or to one side and partly covered.
