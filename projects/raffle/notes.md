# Raffle (`raffle`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 121 words = 0:35. Title offered first: "Never Win The Town Raffle 🎟️".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the boy is new in town (why he misreads the rule); he drops the winning ticket in Mrs. Pike's basket instead of swapping tickets; the river takes one street a year instead of one flood; he ends on the roof having not told Mum, instead of holding her ticket.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 425 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/BUjjLkgbaAnJD3Y6Xvup). Raw 43.5 s, 167 wpm, 121/121 words
  ("River view," interpolated by align.py: the model hears one word, "riverview").
- `slow_section.py raw.wav words_v1.json narration.wav words.json 92 120 1.18 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "It takes one street a year" to the end.
- voice_check PASS: speech ends 36.51 s, 200 wpm (219 before the section, 170 in it), median pause 0.30 s.
  Pitch 118.5 Hz raw -> 142.9 Hz (Memory Shop 145.5, Streetlight 140, Old Souls ~186).
- listen.py on the timed file: every word found; differences are spellings only (mum/mom). It also "heard" a stray
  "1" after the last word: the level there is the tail of "Mum." fading into silence, nothing spoken.
- Nobody has listened to it. `audio/raffle/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.

## Shot plan on paper (2026-12-25), sent for `plan_yes`
- `shots.md` (39 shots; built from `studio/mkplan.py` + `studio/shots_head.md`, timed by `scripts/plan_count.py --write`),
  `sets.md`, `cast.md`, and the phone page `Raffle shot plan.html` (`scripts/plan_page.py raffle`, settings in
  `studio/page.json`). Nothing is built in Studio.
- Count: 39 shots = 1.07 a second of voice, median 0.90 s, longest 1.48 s, W 26 / F 26 / M 23 / I 18 / C 8, 121/121 words.
  The last shot (s39) is 1.18 s of picture on "haven't told Mum.", then 1.5 s of black.
- Reviewer agent (qa-reviewer) on paper: FAIL twice. Pass 1, 13 faults; pass 2 on the rewritten table, 18 more, mostly
  rows that no longer agreed after the rewrite. All 31 fixed; no third pass. What it taught: write for R6 from the
  start (no fingers, no eye movement, no kneeling, no child on a hip: head turns, face swaps, a hand prop for inserts),
  and after rewriting rows re-read the neighbours (water level, costume, who is where).
- Mine, flagged to zaiyh in shots.md: WELCOME leaflet (s5), kid whispering the rule (s6), gate + HILL HOUSE / WINNERS
  ONLY + child at the gate (s7-s10, s34), SOLD RIVER VIEW! board (s22-s23), his face at the lit window (s25), RIVER
  STREET sign in the flood (s31), yellow dressing gown and pyjamas on the hill (s34-s36), the roof as a home (s37), Mum
  pats her pocket (s39). Also: a hand prop with fingers for s2, s4, s13; Mrs. Pike in the town cape with a plum scarf.
- Not done: music pick (promised with the plan, not listened to), reference clips not re-opened, the 10 fps hook sheet
  and the six-frame comparison (both need Studio).
- Hours: both shot plans (Raffle and Class Photo) took about 0.45 h together against 0.5 h each.

## Reviewer pass 3 on paper (2026-12-25, about 11:45): FAIL, 19 faults, NOT fixed yet
Third fail in a row (13, 18, 19). By MASTER-PROMPT 2b (a check failing after two fixes) this went to zaiyh before any
fourth rewrite. plan_count numbers are unchanged and pass; the faults are in the rows.
1. s30/s31/s34 water level: roofs-only flood, yet a street sign post and the hill gate stand out of it. One water height in sets.md (eaves); gate on a rise at that height; sign high on a gable.
2. s26-s27 water jumps from a sheet under the door to the chair seat; s26 is 0.59 s outside a burst; kitchen does not open on a wide. Merge to one 1.48 s wide, water at the ankle.
3. s24 river cannot be seen from the front gate. Stage at the side gate with the back fence and river behind Mum.
4. s1 hook: his body hides the ticket, card unreadable in a wide, 42 lands at 0.4 s not frame 0. Over-shoulder, card up by his head near the lens, board already on 42.
5. s16 "Her kids cried" hidden (faces in her coat). Crying faces to the lens.
6. s8 "big house on the hill": a full shot shows neither; family from behind = no-face 1.17 s. Door 1.6x their height, three-quarter to the lens; s7 shows the whole house.
7. s11 (s5, s12) fist and pockets fall below a waist frame; a block hand cannot look shut. Fist held at chest; widen or lower aim.
8. s35 nothing says it is Mrs. Pike. Keep the plum scarf over the yellow gown; basket on the rail.
9. Pacing 3-10 s runs 0.73-1.17 s (rule 1.2-2.3 s, one per clause); too few long holds; 12 shots under 0.8 s. Merge s7+s8 (1.90 s) and s9+s10 (2.03 s): 36 shots with fault 2.
10. s17 gate is not in the square set; "breathes out" unreadable from behind in 0.63 s. Pikes walk away past Mum; her head tilts up.
11. s13 lens cannot look down into the basket (pitch cap 6 degrees). Card lands standing against the loaf, basket tipped to the lens.
12. s28 pose impossible (arms round neck and torch out); waist frame misses the water. Arms straight over her shoulders; make it a full shot.
13. s39 realisation gets a quarter second. Picture to about 2.0 s, 0.7 s black.
14. s27-s29 anorak appears from nowhere. Anorak on from s27; fix cast.md.
15. s5 WELCOME leaflet unreadable at 0.8 s and reads backwards (the newcomer offers it). Hand out, neighbour turns away; drop from the readable count.
16. s25/s30/s34 faces and figures tiny in wides (needs a still to settle). s34 push 25%, house lower on the slope.
17. Place changes mid-sentence at s17-s18, s25-s26 (s33-s34, s35-s36 are looks where someone points: keep). s18 as Mum's view from the square; s25 from inside.
18. s25, s28 action beats without the 25% move and roll.
19. Reference clip notes were not written from the frames for this plan.
Files that disagree with rows: cast.md (yellow gown "on the hill" vs s18 grey capes; shot lists miss s36, s14, s17; town child hood up vs back; missing faces "flat" for Boy and "eyes shut" for Pike; no height for Boy); head point 5 (anorak); head "new place" row (s18 is on the hill road); head hook row (42 in frame 0); sets.md (square has no gate, no light for s18, hill "the only green").
Also done 2026-12-25: [sounds.md](sounds.md) (music proposal, sounds shot by shot, 4 missing sounds).

## Reviewer pass 4 (2026-12-25, on the 34-shot table): FAIL, 10 faults, all answered in the text, NOT reviewed again
Of the 19 pass-3 faults: 13 fixed, 6 partly. New or left (old 34-shot numbers), with what was done:
1. s26 street plate "under the eaves" would be under water. Plate moved to the gable triangle above the eaves (row, sets.md).
2. s14 Pikes tiny on the hill road seen from the square. The hill road now passes close behind the stage roof; she is a third of the picture high. Needs a still.
3. s29/s30/s31: kids too small in a wide that holds the whole hill; the lens cannot look up at a balcony (6 degree cap); 0.62 s wide with two backs. s29 is now a full shot of the two kids holding the gate bars from inside; s30 is shot level from the air outside the rail; s31 has the boy in profile and the hill set closer.
4. s9, s34 pockets at the bottom edge under the captions. Both framed down to the knees (aim 3.2 / 2.6); s34 from her pocket side at yaw 45. Needs a still.
5. s22 biggest action beat had a 12% pull and a lens with nowhere to back into. Lens starts mid-room and pulls 25% with roll toward the back door.
6. s8 gate shut by an arm with no body. The gate swings shut on a counterweight.
7. s7 lens inside the gate could not have the gatepost in front of it. Lens moved outside the gate.
8. s3/s4 hid the card twice and split one clause. Merged into one 1.9 s shot; s10 became an insert of the card travelling past Mum's pocket to the basket. 34 shots -> 33.
9. s12 Mrs. Pike had no free hand. Free-hand beat dropped; basket on the ground in the next shot.
10. Camera moves against their clips (s30, s17, and three rows not saying the extra is ours). s17 now cites 136; s30 pushes 25%; the rows say what is ours.
New numbering: old s1-s2 unchanged, old s3+s4 = s3, every later shot one lower. Count after the fixes: 33 shots, 0.90 a second, median 1.03 s,
W 24 / F 33 / M 21 / I 12 / C 9, median move 14%. Declared exception: the return to the hill gate (s28) is a full shot, not a wide.
Lesson for the next plan: write the geometry (heights, distances, which side the lens is on, what each hand holds) into
the row the first time; three of four passes failed on things a sketch with numbers would have caught.

## Reviewer pass 5 (2026-12-26, on the fifth version): FAIL, 16 faults (10 blocking), all answered in the text, NOT reviewed again
Of the 10 pass-4 faults: 5 fixed, 5 partly. New or left (fifth-version numbers), with what was done:
1. The plan predates zaiyh's MORE MOVEMENT rule (2026-12-26). Every row now has a whole-body move under way at frame 0, a second mover and a moving world; no zoom made bigger.
2. s1 card hidden by his own back. It stays up beside his head; printed 42 on both sides.
3. s14 pocket out of a waist frame. She pulls her collar closed instead.
4. s5, s16, s19 face turns away to the hill or river. Both now sit at the side of the picture: a quarter turn.
5. s21 door behind the lens. Split in two: the water under the door (s20, detail) and the room (s21, table corner in front); one walk for the boy through s19-s21.
6. s33 pocket hidden by her body. Front lens, pocket between them, one arm pats and then goes round him; full size.
7. s25 gutter and drainpipe under water. Foreground is roof edge tiles.
8. s8 knees-to-chin frame cut her face. Full shot, shins to above her head; pockets 2.3 to 2.9 studs up. s3 hand and s10 card raised.
9. s6 family too small to have a face. They start near the gate, the child a third of the picture high.
10. s4, s5 too quick. Merged into one 1.9 s shot (s4). Only two holds of 2 s: declared, zaiyh's call.
11-16. s7 shot along the bars; s22 foreground; Mrs. Pike alone on the balcony; a fist, never a flat hand; Mum's face in the SOLD shot; file mismatches.
New numbering (sixth version): old s4+s5 = s4, old s6-s20 one lower, old s21 = s20-s21, s22-s33 unchanged. Count: 33 shots, 0.90 a second,
median 1.00 s, W 24 / F 30 / M 21 / I 15 / C 9, median move 14%.

## plan_yes (2026-12-26)
zaiyh: "Yes to both". The sixth version ([shots.md](shots.md)) is the approved plan: any change to it is asked first. Built on this PC (the one with D:\zaiyhsvault and the Memory Shop chat), once Studio is free.
Next: stage 3 (`workflow/stages/04-environment.md`), one look still per set beside Old Souls, then the still-only list in shots.md.

## Stage 3 started without Studio (2026-12-26)
- [layout-vs-old-souls.md](layout-vs-old-souls.md): sizes and heights read off Old Souls frames, map `layout.jpg`, check `studio/layout.py` (all long views fit the camera kit).
- Clash found in the approved plan: s12's "stage roof" foreground would hide Mrs. Pike. zaiyh 2026-12-26: "Take it out / I update shot 12: bunting and Mum's shoulder in front, stage moved clear". Done in the row, sets.md and the head; nothing else in the plan changed.
- Hand with fingers built: `library/props/raffle_hand/` (`poses.png`; parts near, far, thumb, thumbtip; pose angles in the json). Not yet seen in Studio, and zaiyh has not said yes to it.
- Next when Studio is free: Raffle's own place, plain blocks at these numbers, two daylight stills beside deep_hexed 00008.

## Everything that needs no Studio, done (2026-12-26)
zaiyh: "Studio will probably take 10 hours to be free. So do every single thing you can do."
- **Framing test:** [framing-sheet.jpg](framing-sheet.jpg), all 33 shots at start, middle and end in plain blocks (`studio/blockout.py`). It shows places, sizes and moves, never the look.
- **Props:** 13 in `library/props/raffle_*` ([props-sheet.jpg](props-sheet.jpg)) and the hand with fingers.
- **Town:** 1,829 parts from `studio/town.py`, exported as `town_street.luau`, `town_hill.luau`, `town_kitchen.luau` (terrain and river in the first).
- **Shots:** `studio/shots.py` (data), `player.lua` (poses, props, camera), `driver.lua` (rigs, faces, flood, rain, wind, smoke), joined by `build_all.py` into `RaffleShots.lua`. Change the sources, never the built file.
- **Cast:** 37 faces (`studio/faces.py`), 15 outfits (`studio/clothes.py`), `cast.luau`; light `RFMoods.lua`.
- **Tests that ran:** `studio/test_player.py` PASS (7,070 places match the plan, all 1,829 set parts right); `studio/test_driver.py` PASS (3 frames of all 33 shots on a pretend Roblox, no missing face, prop or set group). They catch wrong places and wrong names. They say nothing about looks, speed or how real rigs, hair, capes and faces sit: all of that is still unseen.
- **Sound:** `make_sounds.py` (53 cues) and `studio/mix.sh` -> `public/audio/raffle.wav`; phone_mix PASS. One song from start to end (zaiyh 2026-12-26: "don't put two tracks"). Scream, crying children, slow clapping and the spoon were made with ElevenLabs and picked by measurement; nobody has listened yet.

**When Studio is free, in this order:** Raffle's own place with ED_Cast copied in; `push_glb.py` for each prop into `RF_Props`; `faces.py --upload`, `clothes.py --upload`; `build_all.py`; run the three town scripts and `cast_built.luau`; `push_module.py RaffleShots.lua`; tech_check; plain stills beside deep_hexed 00008 before dressing.

**Differences from the approved plan that the test showed (NOT approved yet, zaiyh asked 2026-12-26):**
s4 the neighbour is partly at the edge; s6 camera just right of the gate instead of 60 degrees to the left, or the road cannot be seen behind the bars; s13 lens at 4.5 studs so Mum's face clears the boy; s16 the house front fills the picture, the river waits for s17-s18; s19 lens at 4 studs to see over the table; s21 pulls back 22% instead of 25% (wall behind); s25 a little wider; s28 the sign is at the right edge, not the left; s33 no yellow speck far off (the hill is behind the camera).

## Voice take 2: a neighbour tells them (2026-12-27)
- Why: Mum explained the flood, so she had known when she bought the house. zaiyh: "Yes" to a neighbour saying it.
- Only the ending is new: take 1 up to "roof.", then a new take from "It takes" (same voice, model and tags, 2 takes, 278 credits, first one used: 105 Hz against 106 Hz before). Joined in the silence, level matched on "Mum carried me up to the roof."
- `slow_section.py raw_a.wav words_v1.json narration.wav words.json 92 121 1.18 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5. Every word before the join is where it was. voice_check PASS, 36.79 s, 201 wpm. Nobody has listened to it.
- `neighbours()` in `shots.py` takes one neighbour who does something of his own (`TELLER`). New faces: Mum stunned, Pike polite, three townspeople talking.
- `audio/raffle/` is not in git: take 2 is on the PC that built Class Photo. The other PC needs `narration.wav` copied, or this recipe run again.
