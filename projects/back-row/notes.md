# back-row: "Never Sit By The Window 📓"

Decisions (zaiyh, 2026-12-14):
- Script + title approved (script.txt, 426 words = ~2:05 at 205 wpm).
- Voice: zaiyh makes it himself (ElevenLabs not linked yet) and sends it. I run voice_check on it (205 wpm target).
- MC: look like Light Yagami from Roblox (a Roblox Light Yagami avatar/model). Never named Light on screen.
- Everyone else: the SAME uniform as the MC's Light model (see "Uniforms" below); build it if the catalog has no match.
  Bullies: 3 delinquents (Ryo + 2), bleached hair, loose ties. Teacher: older man at the board.
- Sets: main classroom FULL of students, MC's seat last row by the window, sakura tree outside the window;
  also shoe lockers / hallway lockers, back stairs, schoolyard under the tree.
- Notebook: "DEATH NOTE" plain white lettering only, no logo, no series art or characters.
- Bullying: cruel but not gory (writing on desk, papers thrown, glue in shoes, shoving into lockers). No blood.
- Music: "In this town - Dreamcore (Roblox Nostalgia)" (same as Star Gap). Silence at the twist, low hum at the notebook.
- Ending: hold on MC's face as he picks up the notebook (blank stare turning into a smile). Cliffhanger.
- Light Yagami candidates (free, Creator Store, found 2026-12-14; compare in a back-row place, NOT Star Gap's):
  10285660004 (spewbikles, clothes by Natuzakiz), 121668746979782 (L3ap's Lab), 95579583589621 (XandersUltimate),
  4836343631 (lagotholis). Paid one skipped: 124363504556832 ($2.99). Must be R6 like the rest of the cast.
- zaiyh 2026-12-14 picked #2 (121668746979782, L3ap's Lab): "2 you should be able to alter the face and all".
  Remove its apple + logo-lettered notebook; keep its face/hair; adjust as needed. Outfit: keeps his own;
  the whole class matches him. Check rig type on insert (R6 needed); if R15, carry its head/hair/face onto an R6.
- Order: Star Gap keeps Studio; back-row's Studio work starts once Star Gap's heavy recordings are done.
- Voice (zaiyh's ElevenLabs file, Adam - Dominant, Firm): raw 162 wpm 2:38 -> slow_section 1.2/0.35, reveal 'I looked for Hana.'..'her turn.' (words 254-289) at 0.95/0.6 = 168 wpm; +0.5/0.8/0.5 s pauses after 'Death Note.' / before 'Every morning' / before 'Tomorrow'. Result 207 wpm, 2:04, voice_check PASS. audio/back-row/narration.wav (gitignored), words.json.
- Redone with the locked C2 pitch (VOICE_PITCH_ST=3.5, set before slow_section): 124 -> 151 Hz (my autocorr measure), 207 wpm, 2:04, voice_check PASS. Listen copy: back-row_voice_C2_207wpm.mp3. Lesson: always set VOICE_PITCH_ST from the locked voice, even on zaiyh's own file.
- Take 2 (zaiyh: 'Re do it I t clipped at the end'): new ElevenLabs file 16_13_32 (take 1 kept as audio/back-row/raw_take1.wav). Same chain (C2 3.5 st, slow_section 254-289, ending pauses) + 1.5 s silent tail after 'writing.'. 207 wpm, file 2:05.7, voice_check PASS. Listen copy back-row_voice_C2_take2.mp3.
- Classroom refs (zaiyh 2026-12-14): ref/classroom_1_sunlit.jpg, ref/classroom_2_soft.jpg (anime style). Match:
  pale blue-grey walls, one wall of big tall windows (left in ref 1, right in ref 2) with low warm sun raking in hard
  beams across the floor; rows of single desks with pale wood tops + metal frames and orange/wood chairs on metal legs;
  dark green chalkboard centered on the front wall, teacher's wooden desk in front; long fluorescent tube lights hung
  from the ceiling; notice boards, a clock over the board, a bookshelf, a fan, a trash bin, a few papers on the floor;
  glossy floor reflecting the window light. Ref 1's Chinese board text + flag: NOT copied (Japanese school): board
  gets Japanese chalk writing, no flag. MC's seat = last row against the window wall, sakura tree outside it.
  Light: warm golden morning/afternoon sun for most; colder and darker toward the twist/ending.
- JAPANESE school, every detail (zaiyh 2026-12-14: "Remember it's a Japanese school"):
  classroom: sliding wooden doors front + back with small windows, class plate "2-A" sticking out above the door,
  raised teacher's platform (kyoudan) + podium, board with the date and the day-duty names written down the right
  edge in chalk, Japanese kanji/kana only (no Chinese, no flag), class timetable + notice board, school bags hung on
  the desk-side hooks, bentos at lunch, curtains half-drawn, PA speaker over the board.
  genkan: rows of metal shoe lockers (getabako) with little doors, indoor shoes (uwabaki) inside = where the glue goes
  ("filled my shoes with glue") AND the "Bang" shot (slammed into the getabako, a little door bends).
  hallway: long windowed corridor; back stairs = concrete stairwell.
  outside: concrete school building with a clock on the front, dirt sports ground, fence, the sakura tree in bloom.
  Uniforms (zaiyh 2026-12-14: "They need to match the uniform as light tho"): EVERY student wears the MC model's
  (#2, Light) uniform: tan blazer, white shirt, red tie, dark trousers; girls the same tan blazer + white shirt with a
  red ribbon/tie and a dark pleated skirt. MC keeps model #2's own outfit (no swap). Delinquents: same uniform worn
  badly (blazer open, tie loose, shirt untucked), bleached hair. Teacher: suit, older man.
- Plan ok'd 2026-12-14 WITH conditions: (1) samples first: send sample stills of every set + cast and a short test clip before V1; (2) cuts not too fast: no shot under 0.6 s except the sound-word hits (Ghost/Bang/Rip/Thud); merged s4+5, s7+8, s17+18, s93+94, s99+100 -> 105 shots, median 1.12 s (Old Souls 1.07). Recheck on the real recording.
- Stage 3/4 started 2026-12-14 15:05 (session "Back Row stage 3"). Built in the shared place at x 16000 (every video lives
  in one place; Star Gap at 12000): classroom 2-A `library/sets/classroom/build.luau` (1016 parts, 36 desks, window wall
  -X with the sakura outside, board/platform/podium, cubby lockers, 2-A plate, tubes), school front + genkan + back
  stairs `library/sets/school/build.luau`. Moods `studio/BRMoods.lua` (sun angles found by GetSunDirection search:
  class sun ClockTime 16 lat -10; after the twist ClockTime 17 lat 55). Cast `studio/build/cast.luau` -> ServerStorage.BR_Cast:
  MC = the clean R6 version of the Light model (Neck + Left Shoulder motors were missing: rebuilt), whole class in his
  Shirt 105502918876731 + Pants 123719032544220, girls' skirts 7152900178 / 6929138450, bleached hair for Ryo
  14610424896 + friends 15519715774 / 16103497571, Hana's pink hair tie on her right wrist. Shot base
  `studio/build_shots.py` (Well plumbing like Star Gap, lighting-reference fixes built in); gate stills `studio/gate_shots.lua`.
- Studio is shared with the shot-cookbook chat: two recorders at once overwrite ServerStorage.Shots (my first stills
  came out with its village frames). Record only when no python recorder runs (scratchpad rec_when_free.sh).

## Look pass 2026-12-14 ~16:00 (look_gate work)
- Round 1 tune_check per set (out/back-row/set_*): class FAIL 7, genkan FAIL 12, stairs FAIL 10, yard FAIL 8.
- Eye faults fixed before the numbers: white getabako washed out (now grey steel 160,170,172); stairs lenses
  point-blank (pair moved to step 6, lenses 6-8 studs back); sakura balls read as balloons (now chunky blocks in
  deeper pinks); genkan/yard-21 lenses moved off walls (lens_probe clean).
- Sets end with a smoothing pass (small parts -> SmoothPlastic); moods Sat up, Contrast down; genkan Exposure -0.15.
- Next: raw frames (REC_POLISH=0) + tune_search.py for blacks/p95/grain/sharpness (grade numbers).
- 16:36 stop for zaiyh (two honest fix rounds, look_gate still FAIL). Best grade so far (offline on out/back-row/gate5_raw):
  REC_GAIN=0.883 REC_COOL=0 REC_LIFT=0.383 REC_BP=0.043 REC_GAMMA=0.020 REC_GBP=0.099 REC_GMID=1.193 REC_GWARM=0.054
  REC_GSAT=0.22 REC_GSOFT=0 REC_GRAIN=0.002 REC_SHARP=0.5 -> tune_check fails class 3, genkan 7, stairs 6, yard 4.
  Faces: anime face accessories (cast.luau). Stairs lenses still too alike; genkan shows backs.
- Cast (zaiyh 2026-12-14): everyone rebuilt on Light's body ("Everyone looks perfect except for Hana"); Hana = option C:
  long black hair 15742900777 + red-eye face 72585260411631 (zaiyh: "C"). Girls wear the boys' uniform trousers.
- Light faces TEST (zaiyh 2026-12-14, "not putting that in stone yet"): scripts/roblox/light_faces.py redraws the mouth/brows
  in his head texture. sad = rbxassetid://122161202453247, happy (with Hana) = rbxassetid://121264171641227; set
  MC Head.TextureID per shot. Brows sit under his fringe, so the mouth carries it. Not wired into shots yet.
- zaiyh 2026-12-14 on the Light face test: "I like it. It looks great. Make sure you focus on the facial emotions ...
  This one will be more of an emotional one for the characters, so don't just have still faces going forward."
  -> every named character (Light, Hana, Ryo, RyoA, RyoB, Teacher) gets per-shot emotion faces (sad / happy / worried /
  shocked ...) + talking mouths; the shot table gets an EMOTION column; faceLevel learns MeshPart.TextureID (face
  accessories + Light's head). Light: sad + happy textures approved as a start.
- 2026-12-14 ~18:15 look pass on the new cast (gate8): tune_check misses class 2, genkan 4, stairs 6, yard 2. Grade
  search can't move genkan/stairs (content-bound). Stairs notice board + posters + 2F fill lamp: detail 0.74x -> 0.83x
  but tune FAIL 7 (close framings: big faces + dark seated knees fill the frame). STOPPED for zaiyh (3rd honest fix).
- ~19:00 stairs (zaiyh: "Re frame it we need it done correctly and fix the sitting animation to look normal"):
  stair sit = hips 50 + lean 6 + arms 10 (legs down onto the lower step, not straight at the lens); 3 wides + 2
  waist-up mediums from the landing (was 2 close-ups + tight two-shots). Stairs mood Sat 0.25->0.5 (stairsset 0.3->0.5),
  grade COOL 0.14 SHARP 0.35 LIFT 0.2 GSAT 0.9. tune_check stairs 7 -> 4 (p50 0.498, sat 0.361, blobs 39, local
  contrast 0.117); look_check sharpness 1.07x + detail 0.85x PASS, brightness 1.25x + black 12.7% FAIL. Grade can't go
  further (darker = crushed fails): remaining gap is the beige set + beige uniforms (saturation) and midtone level.
- Emotion faces built (2026-12-14 ~19:40): scripts/roblox/cast_emotions.py redraws the mouth (sad/happy/worried/shocked)
  on Hana, Ryo, RyoA, RyoB, Teacher face textures (assets/roblox/talkfaces/backrow, uploaded); Light sad/happy
  (light_faces.py). build_shots.py BRFACE: shot(..., { Hana = "sad", MC = "happy" }) swaps the face per shot (MC head
  texture, others the face accessory). Mouth-only: eyes stay as drawn. Talking mouths per emotion not built yet.
- ~20:25 board v8 (gate15, new cast on Light's body, Hana C, relaxed stair sit, wider stairs): look_check PASS class +
  genkan, FAIL stairs (brightness 1.26x, black 12.6) + yard (brightness 1.19x). tune_check misses class 2 (blobs 29.5,
  flat 62.9%), genkan 2 (sat 0.459, local contrast 0.116), stairs 4, yard 3. Genkan mood Contrast 0.14->0.04, Ambient up,
  Sat 0.38->0.5; yard mood tried softer, reverted. Remaining misses are content-bound (grade searches flat).
- zaiyh 2026-12-14 ~20:30: "I want to judge it by eye." -> look_gate is his eye on board v8 (renders/back-row/look board
  v8 ...), not the tune_check numbers. Waiting for his verdict. V1 = the classroom scene, which passes look_check.
- 2026-12-14 ~19:45 V1 (s1-s12, 12.0 s) take 3 (out/back-row/v1c): video_check PASS (motion 76% of OS, 0 frozen, 0 pops),
  shot_mix PASS (W20 F50 M10 I20), overlap 0, tech PASS; look_check FAIL on detail only (0.79x; per shot s2 door 0.55,
  s3 insert 0.49, s10 teacher at the blank blackboard 0.36). Fixes so far: wider/moving cameras, SHARP 0.5->0.75.
  zaiyh: "Make sure he's not standing on top of the chair" -> s6 now opens with his seat on the chair. s11 paper W->F
  (every lens over the front desks lost him behind column 1); the desk in front of him is empty. Corridor built outside
  2-A's doors (doorway showed sky). tech_check now accepts face accessories / painted heads.
- 2026-12-14 ~20:05 V1 APPROVED: "V1 is approved. Don't slack on the fine details in the next projects, though. By
  projects, I mean the rest of this project." -> every later shot: detail >= 0.85x measured per shot before recording.
- 2026-12-14 ~20:55 Block 2 (s13-s34) + block 3 (s35-s56) built (b2_shots.lua, b3_shots.lua). First block-2 take: video_check
  FAIL (motion 59%, 2 pops, s29 frozen), look_check FAIL (detail 0.83x; per shot under 0.85x: s16 s19 s21 s23 s26-s32).
  Fixes: classroom DetailB2 pass (names on cubby tags, stickers/scuffs/vents, corridor notices by both doors), a key light
  on the teacher (s30-s32 were 0.4x bright), s16 in the open front doorway, s19 in front of the cubbies, longer camera
  travel on 10 near-static shots. Interior wides (W) only measure as W when the nearest person is ~14+ studs away: s17/s29
  shot through the classroom doors from the corridor, s24/s40 from the high front corner, stairs wides from the yard
  through the landing window. Genkan aisle is only 2.7 studs wide; the scrape is played standing. Pre-record checks on
  s1-s56: overlap PASS, tech PASS, shot_mix PASS (W23 F38 M23 C2 I15).
- Two Back Row check results were logged under shield-summon by mistake (another session opened that video, and checks
  with no target go to the newest one): tech_check PASS ~20:22 and look_check FAIL ~20:47. Fixed: run_luau.py takes
  projects/<video>, and checklog matches out/<video>.
- 2026-12-14 ~21:25 all 105 shots built (b4 s57-s82 twist, b5 s83-s110 ending). overlap_check PASS (0 LENS, 0 in view),
  tech_check PASS, shot_mix PASS (W25 F30 M27 C5 I13 of 105, 0 closer than paper). Process slip noted: blocks 2-3 were
  recorded before the storyboard; recordings stopped, rec_gate now gates --frames lists over 450 frames.
  Open look question for zaiyh: the sakura crown covers the 2-A window from the ground, so the yard-to-window shots
  (s86, s89-s93, s97) look DOWN from above the tree, not up from the grass as the paper said.
  Crowd round MC's desk stands on free floor found by a Studio box test (12 spots). Flashbacks: classfb / stairsfb moods.

## 2026-12-14 22:10 reviewer round 1 fixes (stills only)
- Fixed and re-checked on stills: s34 seated two-shot at the desks; s35-s38 Hana kneels along the genkan aisle (a kneel
  facing MC does not fit the 3.1-stud aisle: legs went into lockers and MC), faces readable, MC moved to z 55.4;
  s44/s54/s56 heads whole + held hands in frame; s57/s63/s65/s79 packed crowd (11 extra free floor spots, skipped near
  lenses); s71 Hana walks toward the lens; s74 pen raised off her mouth; s78 MC's face; s81 flashback hands two-shot;
  s82 MC's sad face from his other side; s88 teacher chest-up at the board; s104 page centred; s107 her hand + purple
  pen on FREAK; s110 push stops before the face is cut; s19 high-five apart; s32 teacher writing P.40; s52 twine.
- Still open: s25 heads still overlap (6 angles tried; R6 hair hides profiles; a frontal angle puts Ryo in front of MC);
  s21 glue part sits in place in Studio but does not show in the render (cause not found); the teacher's avatar shirt
  print shows in s32/s88 (cast choice: zaiyh's); yard window block s86-s93/s97 waits on zaiyh's sakura answer.
- Checks after the fixes: overlap PASS (all 105), tech PASS, shot_mix PASS (W25 F31 M29 C4 I11).
- Correction owed to zaiyh: s102 never had a doubled title; the storyboard tile next to it (s101) did.

## 2026-12-15 04:10 zaiyh: "Do the fixes you have to do, then get finished."
- Open choices taken by default (he did not pick): sakura yard shots keep the high angle (they pass overlap/shot_mix and
  reviewer r3); look gap accepted as V1 was (black 14.7 vs 18, sharp 1.21x); teacher's printed shirt (asset
  130294734271649, "...Is king" text) swapped for a plain suit with a red tie (template 10185005443, from catalog shirt
  10185005450) in the place, saved v590. This also changes the teacher in V1 s10 (print gone, same black suit).
- studio_vrec.py now applies the per-set grade (REC_SETGRADE) like studio_rec: set names come from qa.jsonl.
- V2 draft: studio_vrec, all 3770 frames -> out/back-row/v2; mix = voice + Dreamcore bed (audio/back-row/v2_mix.wav), no
  sfx yet (twist silence / notebook hum are for the final mix).
- zaiyh 2026-12-15 ~04:20: "Nope let's see it at full quality" -> final recording uses studio_rec --tiles (no fast-recorder final). Deadline: done within 6 h (~10:15).
- zaiyh 2026-12-15 ~05:05: "All right, just record it with DSR, but you can record V2 as the final." -> the frame-by-frame DSR recording out/back-row/v2r (no --tiles) is the final picture; post + captions + mix go on it. He asked whether I read MASTER-PROMPT before each stage: I had read stage 7 (its old "studio_vrec is fine for a draft" line), not posted the checklist, and missed stage 8 + the Well lesson that rule it out.

## 2026-12-15 ~08:00 final picture fixes
- Frame-by-frame DSR recording (out/back-row/v2r, 3761 frames) checked: frozen 2.1%, 5 pops (s72, s99), motion 51% of OS.
- Fixed: s72 camera pulled back (arms swung through the lens) + frame 2450 blended; s99 holds the last walk pose and
  no fast rise (arm snap + book flip); s81/s104 push-in (frozen tails); late first frames of s3/s7 replaced by frame 2.
- After the fixes: frozen 1.3%, 0 pops; motion still 52%. zaiyh chose "B" (relayed by the parent chat): slow camera
  push-in on 70 near-static shots (DRIFT table in Shots.lua, push only, cap 0.10, s44 0.05; s38/s63 left out by
  overlap_check; V1 shots s1-s11 untouched). Re-recording 2540 frames.
- look_check: sharpness 1.25x OS FAIL (look gap already accepted), detail 0.86x PASS.
- 08:33 pushed shots re-recorded (2540 frames, 1.88 s/frame). video_check: frozen 0.1%, motion 3.97 = 72% of OS PASS,
  2 pops left in s103 (3467-3468): the notebook page flipping over, a real action, kept. look_check: sharpness 1.25x
  FAIL (accepted gap), detail 0.85x PASS. 1-fps sheet of the final watched: no black/milky frames, nothing broken.
- Final: Remotion BlenderFinal -> renders/back-row/Back Row V3 final.mp4 + HEVC phone copy.
- 09:00 shot_mix had gone stale and then FAILED: the pushes made s40/s60/s76/s79/s101 a size closer than paper. Those 5
  now pull out (DRIFT -0.10, s40 -0.08 because -0.10 put the lens in FrontWall). Motion fell to 70% (3.87, FAIL by a
  hair), so the inserts s50/s51/s52/s90/s107 and the wide s93 push 0.18 (no faces to crop). Now: motion 71% PASS,
  shot_mix PASS (W25 F31 M29 C4 I11), overlap PASS, tech PASS; video_check FAILS only on the s103 page flip.
- Send hook blocks V3 (look_check sharpness 1.25x + s103 page-flip pops). Pushed zaiyh to ask "send as is?".

## 2026-12-15 ~11:50 V3 approved
- zaiyh watched V3 (private artifact link) : "I like it but the models like the shoes and other models have 0 detail".
  3D shoe test (red sneaker 8924757886, welded to each leg, before/after in renders/back-row) worked; fixing needs a
  full re-record (~2.5 h), so he approved V3 as is. Shoes removed again in the place (not saved). Lesson in lessons.md.
- ~12:00 zaiyh meant the glue-in-the-shoe shots ("if that looks like a shoe ... why didn't you make the model for a shoe?").
  s20 restaged (Ryo faces the lens, glue tube + stream into the shoe, M in shots.md), s21 glue beads ooze round MC's
  ankle; shoe = ServerStorage.BR_Shoe (catalog 119368418319091 at 1.55x, place saved v660); s35-s38 use it too.
  Re-recorded 200 frames; checks unchanged (motion 71%, s103 page flip, sharpness 1.25x). Phone link updated.
- ~12:30 zaiyh: "Approved, it's final". Rendered frames may now be cleaned up only if he asks.
- 2026-12-15 project closed (zaiyh: "this project is finished upload everything to the vault"). In git: Shots + notes,
  checks, clothing jsons, storyboards/test sheets, phone copy, thumbnail, all back-row audio (narration, takes, mixes).
  Full-quality final (229 MB, over GitHub's 100 MB file limit) is a release asset:
  https://github.com/zaiyh/zaiyhsvault/releases/tag/back-row-final (public). Shoe model lives in the place (v660,
  ServerStorage.BR_Shoe). Recorded frames (out/back-row, ignored) kept until zaiyh says to delete them.
