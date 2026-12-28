# Candles: state

**Opening built (2026-12-27, zaiyh: "Ok now finish it"):** dining room (tea) and the Baker's street, the whole cast, the boy's grin, unsure and puffed faces, and shots s1 to s14, which are the first clip (13.3 s).
Rebuild order: `push_glb.py` ca_ props into `CA_Props`, `scripts/roblox/push_anims.py`, `studio/cast.luau`, `studio/build_sets.py dining street`, `zfight_fix.py` with ZF_ROOT=SET_DINING then SET_STREET, `studio/mkshots.py`.
Edit `studio/shots_body.lua`, never `CAShots.lua`. Stills: `studio/stills.py`. Clip: raw recording, `grade_frames.py` with `studio/setgrade.json` and `studio/cuts_v1.txt`, then `studio/clip.py`.
Passed: overlap_check, shot_mix, tech_check, zfight on both sets. Staging that differs from the rows, to list with the draft: s1 table moved 2.5 toward the lens; no pram or cat in s4; no wax running in s14; the Baker stands clear in the picture in s1, holding the cake (so the row is now F, was W: shot_mix counts him, the room is still all there); Dad alone carries the cake in s5 and Mother holds the baby in a sling; the old man has white hair and no moustache; Mum has a plain knit cardigan; the kitchen doors swing out into the dining room; Mum is not in s10.
**First clip, reviewer:** take 2 FAILED 35/100 ([review](reviews/2026-12-27%201201%20Candles%20first%20clip.md)): people stood still, carried cakes floated, s11 and s13 did not show their lines. Take 3 (`out/candles/v3`) FAILED 40/100 ([review](reviews/2026-12-27%201231%20Candles%20first%20clip.md)): doors closed through the cake, clues unseen, plank trays, dark room. Take 4: hands under the plate, box and icing on cuffs in view, warm key light (`lamp()`), restaged s1 to s14. Take 4 (`out/candles/v4`) passed the script checks but FAILED 50/100 ([review](reviews/2026-12-27%201256%20Candles%20first%20clip.md)). STOPPED here for zaiyh: three fails, scores 35, 40, 50, bar 80. zaiyh waived the review only to see take 4 (his words: "waive review: I want to see take 4 even though it did not pass"); sent marked NOT PASSED. Not a yes to the first clip. His notes on take 4: faces need more, mouths too small to see, the shop is the size of the people; voice and sound are good; the bakery stays. Take 5 changes: 30 new faces (`faces.py`, mouths 2-3x bigger, friends own eye colours), shops and houses 1.4x, dining walls green so his red jumper stands out, s1 opens close on the cake and pulls back, s4 s5 s8 s9 s10 s12 s13 restaged, undone ribbon and icing smears, Mum in s10 foreground. A changed face needs about 3 s to draw: `frame()` waits. Take 5 scrapped, never sent: recorded without `REC_POLISH=0`, so it was graded twice and came out dark. Take 6 records with `REC_POLISH=0` (always, because `finish_clip.sh` does the grade); compare raw frame 6 with a good still in the first minute. Take 6, not sent: motion passed; look_check failed (sharpness 1.26x, black -3.7); a jagged smudge crawled on the s2 wall; Gran and N1 had chalk-white faces. Take 7: grade GSOFT 0.52 BP 0.037, warmer Kemp faces, open-mouthed Boy_puzzled with his head up in s2, and `M.tile` looks away between tilts (soft shading of the last tilt stays for seconds and smudges the next). Sounds in `make_sounds.py` follow the new actions.

**Take 7 FAILED 60/100** ([review](reviews/2026-12-27%201432%20Candles%20first%20clip.md)): door through Mum's arm (s13), flat flames that lit nothing (s13, s14), heavy dark room. Shop size and mouths (his take 4 notes) judged fixed, except s12's mouth.
**Take 8 FAILED 68/100** ([review](reviews/2026-12-27%201507%20Candles%20first%20clip.md); look_check and video_check PASS after BP 0.046). Open majors: s1 grins too thin at phone size and hands over Gran's and Mum's faces; s12 to s13 cut plays as a glitch; s13 too yellow on Mum's face and cuffs; s5 baby reads as a lump. Next take waits for zaiyh: he is playing on the PC.
**After opening `Candles.rbxl`, always run `studio/rebuild.sh` first** (REC_STUDIO and STUDIO_ID set, 40 s): the ca_ meshes are not saved in the file, so cakes, hats and candles come back as boxes.
**STOP 2 DONE: zaiyh said "Yes, start the full draft" (2026-12-28). Now: staging s15-s36 for STOP 3, THE DRAFT.** Take 14 (`out/candles/v14`) PASSED 80/100, total 82, 0 Critical, 0 Major, 16 Minor** ([review](reviews/2026-12-28%201028%20Candles%20first%20clip.md)), sent to him 2026-12-28 about 10:30 with six stills and the Old Souls side by side. His yes, word for word, goes into `v1_yes`; then the draft.
**Minor faults to fix with the draft:** hands under the plate in s6; less orange and a whole ring in s14; the boy's back smaller, hair tip out of the crown, first frames lighter in s13; the Baker's hair and cap the same in both sets; something behind the roofs in s4; detail on the apron in s10; the neighbour's head out from behind Mum's in s9.
**Take 13 FAILED 66/100, total 78, light 82, 2 Major** ([review](reviews/2026-12-28%201003%20Candles%20first%20clip.md)): Mum's four-panel skirt read as a wooden crate, and its short steps made her glide. Take 14: plain trousers and the full built-in stride, cake centred in both hands, a taller candle on the carried cake (`ck`), the Baker alone in s10, Mum (not a stranger) in s8, the curly neighbour already in s1, smaller icing, the boy whole in s13, lamps on the west wall in s11.
**Take 13's changes, kept:** s13 dim then gold from the cake's own light (`room()` in shots_body.lua), orange flames, face `Baker_no`, guests further off in s8, a clock under the quiet room, a cheer at 0 s.
**Take 12 FAILED 68/100, parts total 76, no Critical, 2 Major** ([review](reviews/2026-12-28%200017%20Candles%20first%20clip.md)): the 41 candles do not light the room or Mum's face (s13, s14); the Baker's "no" in s10 is hard to read (moustache, fringe, big white apron, Mum only a sleeve). Scores so far: take 7 60, 8 68, 9 65, 10 70, 11 70, 12 68.
**For take 13 if he wants it:** darker room before the doors open, orange light from the cake on Mum, door edges, floor and the boy's back, without bleaching her skin; closer on the Baker with raised sad brows and part of Mum's face in s10.
**What take 12 changed (`out/candles/v12`, s1, s10, s11, s12, s13 recorded again):** kitchen is a real room (12 deep, cooker and hood left, sink and dusk window right); Mum's face the same tan in every shot (lamps near her are C(255,176,118) and low: about 215,165,100 after the grade); nobody behind the boy's crown in s11; Baker lit in s10.
**Take 11 FAILED 70/100** ([review](reviews/2026-12-27%202359%20Candles%20first%20clip.md)): Mum's skin lemon in some shots and tan in others, a friend's party hat growing out of the boy's crown, kitchen like a cupboard.
**What take 11 changed (`out/candles/v11`):** s11 filmed from the wall beside the kitchen door, so Mum walks towards it (the south of the room has no wall: never point a lens there); worry carries on from s1 into s3; same guests stand in the same places in s1-s3; icing is a painted smear (`Icing_smear` in faces.py), one wipe and one dab.
**Take 10 FAILED 70/100** ([review](reviews/2026-12-27%202336%20Candles%20first%20clip.md)): Mum carried the cake away from the kitchen door in s11, icing looked like bananas, smiles came back in s3.
**What take 10 changed (`out/candles/v10`):** new baby face drawn clean (`Baby_new`) in a wrapped coral blanket; bread shelves inside the shop door; Mum's arm stays in front in s9; gold on wall and floor in s13, her skin natural; longer icing smears.
**Take 9 FAILED 65/100** ([review](reviews/2026-12-27%202314%20Candles%20first%20clip.md)): baby looked like an old man, black shop doorway, Mum's arm flung out, reveal light burnt her face.
**What take 9 changed (`out/candles/v9`):** s1 chins up and arms straight, Gran and Mum raised and moved out; s5 one smooth blue bundle, baby's mouth clear, a hand reaching; s12 doors shut by 0.5 s and hold; s13 seen from behind the boy, doors start shut, gold on the walls and not on her face; paler raised icing; s6 candles clear of the 93.
Studio place saved by zaiyh 15:03 and copied to `studio/Candles.rbxl` (on this PC only, not in git): open that file, not a new place.
**What take 8 changed (`out/candles/v8`):** kitchen doorway 6.4 wide (was 4.8) and Mum in its middle; flames neon with a pale core, bloom 0.35 in the tea mood, gold lamps on the walls in s13 and s14; dusk in the windows, a rug, more room light; a lamp on the boy in s3 and s8; balloons off the doors; cupboard behind the box; Mum's frown in s12; baby's arm hidden in s5; sound peak at 0.6 so music fits.
Left as small faults: Baker only a sleeve in s1, old man's face young and candle near his 93, plain shop window and sky in s4, Mum only a sleeve in s10, N2's fringe, doors that swing with nobody touching them.

**Now (2026-12-27):** stage 4 started on the PC that made Class Photo (zaiyh: "And since the class photo video is done we can start one video on that pc"; then "But make sure this is following the same style on Roblox studio").
Kitchen first. Built in its own Studio place from scripts (nothing is saved as a file yet: Studio needs a first File > Save by hand). To rebuild it: `push_glb.py` for the ca_ props into `CA_Props`, `cast.luau`, then `REC_STUDIO=<id> studio/build_sets.py kitchen stand_in boy_test` and `studio/mood.py night`.
Seen, small pictures only ([kitchen-style-check.jpg](look/kitchen-style-check.jpg)): same rooms and characters as Class Photo; holes and blue candle read; the boy stands still in test pyjamas, catalog hair 15477920750.
**Not passed:** no reviewer, no full-size look, no look_check. The torch lights the room too evenly and is not a held torch yet. Ribbon box, glass cover and tissue not placed.
**New cake (2026-12-27, his words: "Remake that cake in blender and make it look like a good cake"):** `ca_cake`, `ca_cake_holes`, `ca_cake_cut` rebuilt, seen in Studio ([cake-new.jpg](look/cake-new.jpg)); waiting for his eye. `cake-test.jpg`, `look.jpg` and the timed reel still show the old half ball.
Next: finish the kitchen look sample, then the hard shots s23 and s19.
**To do with the draft (small shot changes, told to zaiyh 2026-12-27):** on "Mine." a quick flash of Mum at night moving her candles to his cake; at 13 to 22 s Mum's smile fades as he blows them out.
Voice rebuilt here from its first recording (`audio/candles/`, word times identical).

**Before (2026-12-26):** between stage 3 and stage 4. The story half was made under the old workflow; written from the project files at the switch to V2, 2026-12-26. zaiyh 2026-12-26:
"Yes, start the look pages for Candles and Raffle". The look page is made: [look.md](look.md), [look.jpg](look.jpg). Then "Ok" to the rough timed version: made, `renders/candles/Candles timed reel.mp4`
(frames `studio/reel.py`, put under the voice by `scripts/reel.py candles`; voice and effects, no music until there is a licence). Next, once Studio is free: stage 4, kitchen first (most shots with a hand on something).

**Approved (quoted, dated; the full text is in `gates.json`, which wins):**
- Story (script, title, 36-shot plan, "Mine." added): 2026-12-26, "Yes"
- Not given: look, finished video.

**Locked by those:** the 126 words, the title, the 35 shots of [shots.md](shots.md) (s6 and s7 joined: zaiyh 2026-12-26, "Yeah"), one song from start to end, blue only on his candle.
- Mum carries the cake at belt height in s11 and s13 (held high, the candle covers her mouth): 2026-12-26, "Ok"

**Told to zaiyh after the yes, no answer yet:** "and she" now starts s11 and "every" starts s16 (same pictures); table and worktop 2.0 high instead of 2.2; smaller tissue; the
stub lands clear of MUM; no shop bell.

**Done:** voice (39.5 s, voice_check PASS, nobody has listened); 15 props in `library/props/ca_*`; first sound mix (phone check PASS).
**Timed reel, open after the independent watch (2026-12-26; sheet: [reel.jpg](reel.jpg)):** Fixed on his yes: the old man's shot. Known: s22 to s25 long and alike; the tissue is not understood; s12 the cake is half hidden. Captions sit at 0.69 of the height: keep what must be seen above 0.62 or below 0.75.
Nothing in an approved row was changed for these; each change goes to zaiyh first.

**Missing for V2:**
- Song licence: none written down. V2 says no licence, no use. It is the One More Second opening song, whose rights are still an open question for zaiyh.

**Hard shots, first reading of the plan (each needs one of the six stagings of `physical-contact`):** s23 both arms lift the lid; s35 the stub let go and falling; s19 lifting the glass
cover; s11 carrying the cake at the lens; s1 the cake set down; s15 the whole room jumping; s5 two people carrying one cake.
**Passed hard samples:** none. The holes and the blue candle read at phone size in plain Blender pictures only ([cake-test.jpg](cake-test.jpg)).
**Open faults:** the lens fix over the cake (s1, s29, s36) was never reviewed again. The recipes in shots.md name OSCam, which is retired: cameras are chosen with ShotFinder and by eye,
keeping each row's approved picture and size.
**Look:** decided on paper in look.md (night kitchen green-grey, never blue; pyjamas cream and red; bag white). Nothing seen in Studio. Grade per set: none. In s36 Mum's held-out hand hardly shows in the tall frame.
**Notes from zaiyh that apply to every scene:** one song only. More movement (said on Memory Shop, 2026-12-26).
**Gates:** three approvals.
**Unchecked:** everything in Studio; voice, sounds and mix by ear; the plan page in a browser.
**Hours used / budget:** not recorded / about 3 h for 41 s.
