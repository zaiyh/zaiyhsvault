# Shield Summon: notes

Started 2026-12-14 20:20. Back Row stays live in Studio: nothing here touches Studio until zaiyh says Back Row can pause.

## zaiyh's musts
- Music (zaiyh 2026-12-14, "Who's falling down"): `..\..\undertale-fallen_down_but_more_comforting.wav`
  (one folder above the vault, 251 s, 48 MB). Kept there, not copied into the vault (storage rule); trimmed at mix time.
- Throne room (zaiyh 2026-12-14): HUGE and very, very detailed: it is the hook. A decent crowd in attendance: a few
  knights and maids. The video opens on the summoning there: all 4 heroes lined up, weapons in their hands, frame 0.
  Script opening changed to match: "I got summoned to this world as a hero. Or so I thought." (zaiyh's own line; he rejected "Three days later, I was in a cell")
- Her motive stays UNSOLVED (zaiyh 2026-12-14): a mystery for comment engagement. The "gold for three" motive was cut.
  The script proves she did it on purpose (checked the hall) but never says why: "I still don't know why."
- Last line: his "Yes." after the voice asks "Do you want revenge?"; angry, determined eyes.
- 4 heroes summoned; the shield hero is the main one; timid, caring, kind; princess fakes an assault; jail; open space.

## Status
- script_yes 2026-12-14 (309 words). The 15 setup answers: my suggestions stand (he changed: hook line, throne room, motive open, stakes).
- Voice: ElevenLabs Adam - Dominant, Firm (premade pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, flow nYWs2cOWLGuCjc90eJTZ.
  raw 115.1 s / 161 wpm / 129.7 Hz, 309/309 words aligned. VOICE_PITCH_ST=3.5 (locked C2) +
  `slow_section.py raw words_v1.json narration.wav words.json 224 246 1.2 0.35 0.85 0.6` (reveal "That's when I got it."
  .. "I still don't know why." at 170 wpm) + 0.8 s breath before "Yes." + 1.5 s silent tail.
  Result 206 wpm, 92.8 s file, 160.0 Hz, voice_check no problems. audio/shield-summon/ (gitignored); words.json committed.

## Prep (no Studio needed)
Sets (each a whole world, Old Souls lived-in):
1. Throne room (THE hook set, biggest + most detailed): glowing summoning circle, 4 heroes in a row, throne on a dais, knights lining the aisle, maids, banners, columns, chandeliers, tall windows. Reuse library/sets/throne, banner, column.
2. Tower stairs + castle hall (the fall): torches, rugs, window onto the town. Reuse library/sets/column, banner, props/lantern.
3. Castle gate + town street (the walk of shame): reuse library/town/gatehouse, castle_wall, townhouse_b/c, market_stall, fountain, lamp_post, props/barrel, crate, wheelbarrow.
4. Dungeon cell: stone, bars, straw, one torch; the wall opens onto a star field (reuse star_prop / sky look from star-gap).
Cast: Theo (modern hoodie, round shield with a gem), Princess Vera (red hair, gown; torn-sleeve detail), the King,
Sword / Spear / Bow heroes, guards, townsfolk. Anime faces that act (sad, worried, shocked, angry).
Must-show clues on screen: Vera checking the hall both ways; the shield's gem.
- Save-the-world stakes (zaiyh 2026-12-14): the king says why they're summoned (monsters, only they can save the world); every knight kneels.
- Background stakes (zaiyh at script_yes): show the danger behind the throne room too, e.g. tall windows with burning villages / smoke on the horizon.

- Voice take 2 (zaiyh rejected take 1: "around 1 minute it messes up"; "Yes" must be mad, menacing, looking for revenge):
  same voice + flow, eleven_v4 with delivery tags (ending: [long pause] [deep voice] [angry] [menacing] "Yes."), raw 117.5 s / 158 wpm,
  309/309 aligned. VOICE_PITCH_ST=3.5 + slow_section 224 246 1.2 0.35 1.0 0.6 (no stretch below 1.0; reveal reads 169 wpm
  on its own) + 1.0 s gap before "Yes." + 1.5 s tail. 203 wpm, 94.1 s, voice_check no problems. Take 1 kept as *_take1.
- "Yes." re-voiced alone (zaiyh: take 2 "Yes" too enthusiastic; wants rage, hateful, angry): 3 takes [furious] [through gritted teeth] [low hateful voice], natural pitch, loudness matched, spliced 1 s after "shield.": narration_yesA/B/C.wav; ending clips sent. zaiyh picked C ("C works"): audio/shield-summon/narration.wav = take 2 + Yes C.
- PARKED 2026-12-14 ~20:45 (zaiyh: "You need to wait till Back Row is finished"). Next when Back Row is done: stage 3 sets in Studio, throne room first; then cast, look gate, plan to zaiyh for plan_yes.
- Paper review (reviewer agent, 2026-12-14): 12 faults (sleeve rip unseen, torn sleeve unplanted, shield continuity, no-face s16/s61, GUESTROOM/CELL openers, too few pulls, too many close-ups, repeated setups, s8 0.5 s, s1 heroes 'appear', s63 bread in VOID, Vera missing at s14). All fixed on paper: 69 shots, median 1.29 s, W26 F35 M26 I4 C9. Inserts low (4%): add 1 s inserts at cameras stage where the set shows them. Not the stage-7 reviewer_run gate.

## Sets (2026-12-15 15:40, zaiyh "I need to see the rest of them")
Built from parts like the throne hall (SetKit gatehouse/stalls are toy-plain, below the bar). Shared helpers in
library/sets/_lib/helpers.luau, run with scripts/roblox/run_set.py. Origins: GATE 26000 (21000 has an old Ground part at y -60), STREET 22000, GUESTROOM 23000,
STAIRS 24000, CELL+VOID 25000 (x), floor y 0 unless noted.
- All 6 sets built 2026-12-15; moods in SSMoods.lua: throne/thronecold, street, guestroom/guestnight, stairs/stairsfb,
  gate, cell/cellvoid. Wall open = hide every part in SetCellVoid.CellTheo.Crack.Plug (Transparency 1) and turn on
  Plug.Leak.LeakLight for the first crack glow. Puddles and fruit splats were tried at the gate and cut (they read as
  coins/confetti); the fruit-throw shot adds its own mess.

## Look gate (2026-12-15 17:20)
zaiyh approved the look by eye ("everything looks good") on grades_v2.jpg. tune_check/look_check still FAIL on detail/sharpness (sets busier than Old Souls), darkness from costumes in throne/guestroom, and cell/void dark on purpose. Grades in studio/setgrade.json; street ungraded.

## V1 take 1 (2026-12-15 20:35, out/shield-summon/v1, 422 frames, 14.07 s)
- Built: hero emotion + talk faces, maid talk faces (ids.json, 69 faces); V1Shots.lua = GateStills helpers + v1_body.lua
  (build_v1.py). Everyone moves (knights weight/helmets/re-grip, maids whisper in pairs, King/Vera look round, circle
  flare + shimmer, students on the street, pavement flash). overlap_check PASS, tech_check PASS (both fixed to read
  the module's SSActors; before that they passed on stale workspace.Actors).
- video_check FAIL: 0 frozen, 6 pops (s7 whip, frames 301-306), motion 66% of OS, s5 + s9 near-static.
- look_check FAIL: sharp 1.22x, detail 1.54x, brightness 0.72x, black 29.8 vs 18.
- Eyes: s1 Theo's shield blocks the row and the flare barely reads; s4 student meets Theo nose to nose; s7 lands on the
  back of Spear's head; s9 draw = stiff straight arms; s10 shield covers his face; whole scene dark.
- Not sent (checks fail). shot_mix not run: zaiyh needs the PC, "no more studio till I say so" (20:35).
- Code fixes made without Studio (untested): s1 lens front-centred, s4 student walks ahead of him, s5 real pull,
  s7 pan instead of snap, s9 push-in. Still to do in Studio: Spear's face in s7, Bow draw pose, s10 face, brightness
  (before/after for zaiyh first: he approved the look by eye; memory "gate numbers vs the eye").

## V1 take 2 prep (2026-12-15 ~23:00)
- zaiyh: "enable DSR with the resolution before you do anything on Studio": DSR 2880x1620 on, Studio viewport 2412x1185.
  Studio closed during the switch; reopened, new id 673e4df6-d419-485e-a843-465fb40f8b54 (studio_rec.py, setgate.py).
- Stills of the fixed shots: s1/s5/s10 better; s4 now a 3/4 front tracking shot (side profile before); s7 lens travels
  with the pan so Spear ends clear of Sword's raised arm; s9 bow draw filmed ~50 deg off the aim (from the front the arm
  hid her face). R6 has no elbow, so the draw arm still reads straight: told zaiyh.
- overlap_check PASS (1 off-camera: Walker4 trunk), tech_check PASS. Recording out/shield-summon/v1b.
- Take 2 (v1b): video_check FAIL (12 pops on the s7 pan, motion 64%). Take 3 (v1c): s7 split at "spear" -> s8 (hard cut),
  stronger dollies; s1 + s4 pulled back to the paper W (shot_mix had them closer). video_check PASS (0 pops, motion 84%),
  shot_mix PASS (W27 F36 M36), overlap + tech PASS.
- Grade candidate (post, no Studio change): lift 0.035, gamma 0.78, highlight shoulder 170-240, blur 0.6 ->
  out/shield-summon/v1c_graded: brightness 0.97x, black 17.3%, sharpness 1.00x PASS; detail 1.57x FAIL (busy sets).
  Asked zaiyh to choose the grade + accept the detail fail (send gate needs a look_check PASS). Clips built:
  renders/shield-summon/Shield Summon V1 take 3*.mp4, sheet stills/v1_take3_graded_sheet.jpg.
- 2026-12-16 zaiyh: "Fix what you need to fix without ruining the video." -> graded take 3 (out/shield-summon/v1c_graded,
  grade lift .035 / gamma .78 / shoulder 170-240 / blur .6); s1 tilted up (less floor), s4 lens lowered (house fronts,
  less asphalt), s6 front-left 3/4 full (Sword + Spear clear; Bow mostly behind Theo). s1/s4/s6 re-recorded only.
  video_check PASS (motion 82%, 0 pops), shot_mix PASS (W27 F36 M36), overlap + tech PASS; look_check brightness 1.01x,
  black 16.2%, sharpness 1.05x PASS, detail 1.60x FAIL. Per shot: s1 2.72 s2 1.94 s3 1.58 s4 0.82 s5 1.61 s6 2.00
  s7 1.50 s8 1.38 s9 1.43 s10 1.44 s11 1.58 (Old Souls p25-p75 0.73-1.62x of his median). Two fixes tried for detail:
  edge-preserving smooth (best 1.34x, then the picture blurs) and reframing (s1 3.15->2.72). Remaining route = empty
  the approved hall: stopped and asked zaiyh (MASTER-PROMPT 2b: check fails after two honest fixes).

## After v1_yes (2026-12-16 07:05, zaiyh: "Yes")
- Whole video built: rest_body.lua (s12-s67) + v1_body.lua -> Shots.lua (build_shots.py; R6Actions inlined), 75 shots,
  2824 frames, 94.12 s, cuts out/shield-summon/cuts.txt. Every shot's mid frame runs without error.
- Theo had no angry face for the last "Yes." (a must): scripts/roblox/theo_angry.py paints it on Theo.png (glaring lids,
  brows down hard at the inner ends, scowl / gritted talk frames); uploaded, in ids.json (Theo_angry, Theo_angry_talk_0-2).
- Small staging changes from the paper plan: Vera sews his sleeve side by side on the bed edge (the chairs are 6.4
  studs apart); the check/trip/catch happen at the hall's tower end (z -33); in s55b the gem lights his face from the
  wall beside him (it stays where s54b showed it) instead of on his knees; the cell door is 4 bars swinging on x -0.3.
- Grades for the story moods guestnight / stairsfb / thronecold start as copies of their sets' grades.

## Framing fixes (2026-12-16, stage 7)
- Hall shots use the solver `near(rig, ang, dist, dy, ...)`: aims from the rig's real head, a spherecast stops it before walls.
- Gem and Leak lights blew Theo out white in the cell/void: gem brightness 0.35 per glow step, Leak set every frame.
- Shot sizes pulled to the paper sizes with PULLS (shot_mix PASS W27 F29 M28 C8 I8); hall shots widen the lens instead (walls).
- Small set change: Vera's guest-room table chair moved 0.5 back from the table (R6 legs can't fit under the top). Place saved v723.
- Sewing (s22): Vera now stands at the bedside; two seated did not fit between the bed posts.
- s20 Vera walks on the floor below the dais steps; s21 is a high wide from the dais (every closer angle was blocked by the hero line).
- s44 town: the two far crowd members are left out (they stood beside the lens).

## For V3 (zaiyh 2026-12-16)
- "Fix the s63b steam too for V3": the bowl's steam ParticleEmitter (on Bowl2.Soup) doesn't show on the stills. Make it
  denser and less see-through (transparency ~0.45, rate ~14, bigger puffs) and check it renders in the frame-by-frame
  recorder (particles need real time between frames: check s23 and s63b frames by eye). Do it after the V2 recording
  (no Studio changes while it records).

## V3 (2026-12-19, after v2_yes "Yes")
- cut_scan found 62 "late cut" faults: out/shield-summon/cuts.txt (the plan's word starts) was a frame early on ~30 cuts;
  the Shots module rounds up. cuts.txt now comes from the module (frame -> shot); old list kept as cuts_plan.txt. 0 faults.
- s63b steam: the ParticleEmitter ran in real time between recorder frames (empty or jumping). Replaced by 7 smoke
  BillboardGuis driven by the video clock in placeBowl (peak opacity 0.85). Re-recorded s23-s25, s63b-s64.
- End hold: END 94.78 (s67 2.98 s, under the 3 s limit), music fades 2.15 s after "Yes." (mix --tail 2.14).
- Motion fell to 68% (the detail-flicker fix took away fake motion): ZOOM2 firmer zoom-in (fov x 1.08 -> 0.92) on
  s12 s14 s17 s18 s19 s47 s48 s50 s51 s52 s53. video_check 71% PASS, but look_deep camera zoom 1.58x / pan 1.34x of Old
  Souls (V2 1.02x / 1.06x): told zaiyh, offered to take it back.
- Sound pass: 55 cues (was 24; riser + magic_shimmer removed per sfx/usage.md), sounds_v2.json kept. Mix: Fallen Down,
  --bed-db 2 --bed-tilt 6 --duck-db 3; phone band voice 3.8 dB over the music in pauses, peak -1.45 dBFS.

## Final (2026-12-19)
zaiyh: "Nope this is final" to V3 as sent (zoom-ins on 11 held shots kept). Rendered frames (out/shield-summon, public/blender/shieldsummon, 5.7 GB) deleted 2026-12-19 on zaiyh's yes; finals + thumbnail stay in renders/shield-summon.
- Thumbnail: renders/shield-summon/Never Catch The Princess thumbnail.jpg (frame 1395, s34 Vera sly smile, no words like Star Gap/Back Row). Title: Never Catch The Princess 👑.
