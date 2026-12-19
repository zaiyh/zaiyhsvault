# Eyes Down: handoff for the storyboard chat (written 2026-12-19 ~14:10)

Start: read `lab/MASTER-PROMPT.md`, `lab/stages/5-shot-plan.md` (cameras after plan_yes) and the storyboard stage it
points to, then this file, `notes.md`, `shots.md`, `cast.md`. Studio id f4cf2f1f-115b-4c76-bc50-bb78e3e86d65 (place
3newwwww); set `$env:REC_STUDIO` to it before any runner.

## Where it stands
- Gates: script_yes, voice_yes ticked. look_gate open (see below). plan_yes not given yet: zaiyh has `shots.md` v1
  (96 shots, 127.2 s, median 1.27 s, mix W22/F30/M18/I12/C10, `plan_count.py` PASS on pacing).
- Sets built in Studio: SetSuburb (street, porch, behind gym, 32000), SetClassUS (35000), SetCafeteria (37000,
  stools now 3 a side, 4.6 apart). Cast: ServerStorage.ED_Cast (Nate's hair fixed: 70988763550586). Moods: EDMoods.
- Gate stills (raw, current): `out/eyes-down/gate/<set>_raw/` (street, class, cafeteria, behindgym) + `_raw_sheet.jpg`.

## Open: the look gate needs zaiyh's choice
tune_check's targets are Old Souls' mostly-night clips. Graded with the best search settings:
- street: FAIL 6/14 (warmth -0.02 vs 0.08+, bright blobs 23 vs 40+, edges 7.5 vs <=6, detail 1.37x); look_check
  brightness 0.78x, black 22.8% vs 18%. By eye the grade CRUSHED the sunny street (Eli's eyes lost): worse than raw.
  `street_raw_vs_graded.jpg`. setgrade.json keeps street neutral (Shield Summon's approved street grade) for now.
- class: FAIL 4/14 (saturation 0.445, edges 7.8, local contrast 0.123, detail 1.51x); brightness 1.17x. By eye it
  looks good (brighter, crisper). `class_raw_vs_graded.jpg`. In setgrade.json.
- cafeteria (searched, applied to the NEW frames): FAIL 3/14 (crushed 9.9%, saturation 0.45, bright blobs 81.5);
  brightness 1.19x, black 14.7%. By eye it CRUSHES Nate's dark skin almost to black (frame 4,
  `cafeteria_raw_vs_graded.jpg`): rejected, not in setgrade.json. Any grade must keep dark-skinned faces readable.
- behindgym (searched, on final frames): FAIL 6/14 (crushed 9.8, p95/p99 low, edges 7.6, flat 35, detail 1.40x);
  black 21.4%. By eye darker, Eli's hair goes black: rejected, not in setgrade.json (`behindgym_raw_vs_graded.jpg`).
  Lens faults on the raw stills: frame 2 (Eli over Nate's shoulder) puts the lens INSIDE Nate's glasses (a frame
  arm crosses Eli's face); frame 1 has Eli's arm filling the bottom. OSCam must place these.
- (old note) behindgym search was still running (logs `out/eyes-down/gate/*_search.log`; their BEST line ->
  `tune_apply.py <raw> <graded> "<BEST line>"`, then tune_check + look_check, then add to setgrade.json). Both searches
  ran on frames from before the re-record (hair/stool change); the check on the new frames is the honest one.
- Question to zaiyh (asked 2026-12-19): keep the daytime grade judged by eye against daytime Old Souls frames (and
  measure daytime-only Old Souls targets), or push to his night numbers? Don't tune toward the numbers until he says
  (memory gate-numbers-vs-eye).

## Fix in the storyboard (seen on the gate stills, not yet fixed)
- Cafeteria two-shot (s23): a diner (S5 at table 1_3, x -8.4 z 11.4) blocks Eli from the aisle lens; OSCam with
  people in `avoid` or restage that diner.
- Class: Mrs. Kemp hidden behind seated kids from the aisle lenses (frames 1, 5); she needs a clear lane or to stand
  at the board's left end.
- Mom on the porch (street frame 5): arms straight out (T-pose look) under breathing_idle: re-pose the arms.
- Standing actors' feet sink ~0.2 studs into the floor (put() helper): check feet on the first V1 frames.
- look_deep needs a clip (fails on 6 stills): use it on the V1 clip for the "Looks like Old Souls" line.
- checks.json can't be named in any shell command (hook), so it isn't committed by hand.

## Rules added today (zaiyh 2026-12-19)
- Complete hairs only, never add-ons (n/3, 2/2, Ext, ADD ON); check every head from front, above and behind.
- Seated people fit their seats: >= 4.5 studs centre to centre in a row; measure with actors sitting.
- Models not in the catalog: Meshy (stage 3 has the pipeline).

## Still to ask zaiyh (in the plan send)
- Recurring main character: Eli? (bottom of shots.md)
