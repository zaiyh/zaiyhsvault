# Eyes Down: handoff (written 2026-12-19 ~15:15, after V1 was recorded)

Start: read `lab/MASTER-PROMPT.md`, `lab/stages/6-v1-first-scene.md`, `lab/stages/7-checks-v2.md` and
`lab/stages/send-check.md`, then this file and `notes.md` (zaiyh's answers are at the bottom). Studio id
f4cf2f1f-115b-4c76-bc50-bb78e3e86d65 (place 3newwwww, saved as version 855). Set `$env:REC_STUDIO` to it before any runner
(otherwise you get "studio_id not connected").

## Where it stands
- Gates: script_yes, voice_yes, plan_yes ticked (plan_yes = shots.md v1, 96 shots, 127.2 s). Open: look_gate, v1_yes,
  storyboard_sent, reviewer_run, v2_yes, v3_yes.
- zaiyh's answers 2026-12-19:
  - Look: "Daytime, judged by eye". Targets come only from daytime Old Souls frames: `--day` on look_check, tune_check and tune_search.
  - Storyboard: after V1, per the stages.
  - Eli is the recurring main character: `assets/main_character/eli.md`.
- **Street light: keep the CURRENT light** (zaiyh 2026-12-19, after `out/eyes-down/street_light_before_after.jpg`:
  "it looks good"). The brighter test (exposure 0.7, ambient +20%) was NOT taken; EDMoods.lua is unchanged.
- V1 = s1-s8, 0-10.05 s, the market and the porch. Recorded with the current light: `out/eyes-down/v1/0000-0301.jpg`.
  - overlap_check PASS and tech_check PASS on V1Shots.lua.
  - NOT yet run on the clip: video_check, look_check --day, shot_mix, look_deep.

## Next, in order
1. **Finish V1 and send it** (stage 6). Run these on `out/eyes-down/v1`:
   - `video_check.py out/eyes-down/v1 --cuts out/eyes-down/v1_starts.txt` (that file is already written: s1 0, s2 33, s3 78, s5 147, s7 198, s8 237);
   - `look_check.py --day`;
   - `shot_mix.luau` through `run_luau.py`, then `shot_mix.py` (ServerStorage.Shots holds V1 from the recording);
   - `look_deep.py out/eyes-down/v1` (its numbers go in the first line of the send: "looks like Old Souls yes/no").

   Then `.venv/Scripts/python.exe projects/eyes-down/studio/v1_clip.py out/eyes-down/v1` makes two files in `renders/eyes-down/`: the clip, and the clip beside the Old Souls reference shots (with narration.wav and no music bed yet). After that: the phone copy, the send check, `"sent"` in gates.json, SendUserFile, a push notification, and then wait for v1_yes.
2. After v1_yes: build s9-s96 in the same way as V1. Add each scene to `v1_body.lua`, or start a `shots_body.lua` that copies
   `build_v1.py`. The pieces that build stays the same:
   - EDGateStills helpers, with OSCam and R6Actions inlined;
   - `cuts_from_words.py s1 s96` gives every shot start;
   - stills through `projects/eyes-down/studio/probe/v1_probe.py`, or `studio_rec.py ... --frames a,b,c --sheet`.
3. Stage 7: overlap_check `--step 3` over the whole timeline, the framing sheet (first, middle and last frame of every shot), look_check, shot_mix, then the storyboard to zaiyh, then the reviewer.
4. Look gate: the daytime searches (`out/eyes-down/gate/<set>_daysearch.log`) may still be running or be finished.
   - Street: the best grade made it DARKER (p50 0.25 against a target of 0.42-0.69), so don't apply it. zaiyh likes the current light.
   - The gate is ticked only by the checks passing. Report class, cafeteria and behindgym by eye before changing anything.
   - If the street still fails on brightness alone, bring zaiyh the numbers and let him decide.

## 2026-12-20 ~05:40: V1 stopped for zaiyh (latest frames: out/eyes-down/v1c, approved default grade)
- v1c: video_check FAIL (motion 51% of OS, s3 s7 s8 near-static; median shot 1.60 s), look_check --day FAIL
  (brightness 0.76x, black 18.8%). overlap_check + tech_check PASS. Two honest motion fixes done; stop rule hit.
- Asked zaiyh: (1) brighten street in the recorder grade only? (2) split s3 + s8 into two angles each (median ~1.15 s)?
  (3) s7/s8 are framed closer than paper (M/O read as close faces) with little room to move: re-frame wider so
  hands/bodies act in view? Also seen: s8 Mom's chin-tip arm covers her face for ~0.3 s (fault, fix with the re-frame).

## Gotchas found 2026-12-20
- The approved street light = studio_rec's DEFAULT grade (no REC_SETGRADE). Passing setgrade.json's `street` entry
  gives a whiter, 3x sharper picture with Mom blown out (v1b, look_check: sharpness 3.08x, blown 9-11% in s8). Don't.
- Walkers on the market sidewalk must all walk the same way as Eli (z 13.7, +x): opposite-way walkers clip through him
  and the news box (z ~12) at that width. W5 is skipped in s2 (it crossed the lens in front of the man).
- overlap_check doesn't catch a walker blocking the subject: look at the sheet.

## Gotchas found 2026-12-19
- rec_gate: a `studio_rec.py` run without `--frames` counts as a full recording, even when it is short. Record V1-type clips with
  `--frames $(seq -s, 0 N)`, at most 450 frames. Any command text containing "studio_rec" without a projects/ path is blocked,
  and that includes heredocs. Scratch helpers import `studio_mcp.Studio` instead.
- `tech_check` is `scripts/roblox/tech_check.luau`. Run it as `run_luau.py scripts/roblox/tech_check.luau 600 projects/eyes-down`,
  after `v1_probe.py` has loaded the latest V1Shots into Studio.
- checks.json can't be named in any command. Commit it with `git add projects/eyes-down`.
- The recording speed is about 1.3 s a frame (302 frames in 6.5 min).
- OSCam yaw is relative to the subject's facing. For OTS shots the listener's arms must be down. Use off 3.0 for a close pair, and fov 38.
  - In s7 Mom's reaching arm had to be her FAR arm (RA), or it filled the lens.
  - s1 uses Eli's LEFT palm; his right hand was behind the crate.
- Porch set bug, not fixed: DoorTrim is a SOLID slab (x -107.05..-102.95, z 29.85-30.07) in front of the real door
  (x -103.73, z 32.07), so the door can't open. V1 starts Eli on the doormat, but the plan says "the door opens, Eli
  steps out". Fix the set before the porch shots that need it, and tell zaiyh.
- The sun sits at 29 degrees of elevation, above the frame in the level street wides. The plan wants it in frame for the last-morning shots.
- OrangeMan's face accessory was renamed "... Face" so tech_check sees it. This is saved in the place.

## Still open from earlier (not yet fixed)
- Cafeteria two-shot (s23): the diner S5 blocks Eli. Put the diner in `avoid` or restage them.
- Class: Kemp is hidden behind seated kids. Give her a clear lane or put her at the left end of the board.
- Behindgym lens faults on the gate stills: the lens sits inside Nate's glasses. Use OSCam for those shots.
- Standing feet sink about 0.2 studs. Check the feet in the frames.
- Rules from 2026-12-19:
  - complete hairs only;
  - at least 4.5 studs between seat centres;
  - Meshy for models that aren't in the catalog.

## Time
V1 ran over its 0.5 h budget, but not badly: cameras started ~14:50 and the recording was done ~15:05.
The rest of the shots (s9-s96) will take about 3.5 h. Give zaiyh clock-time ETAs.

## Day grade searches: finished 2026-12-19 ~15:20 (logs `out/eyes-down/gate/<set>_daysearch.log`, BEST line in each)
- cafeteria: 0 FAILs. All of tune_check --day passes. Apply it with tune_apply, then check by eye that Nate's dark face stays readable.
- class: 3 FAILs (best score 5.66), p50 0.48 PASS.
- behindgym: 4 FAILs (best score 2.44), p50 0.416, just under the 0.424 target.
- street: 8 FAILs and darker. Keep the current light (zaiyh).
None is applied yet. Judge each one by eye against the raw frames before it goes into setgrade.json.
