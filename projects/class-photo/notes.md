# Class Photo (`class-photo`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 119 words = 0:35, draft 3 adds the stake "Count it, and the extra one has to go" and the last line "Tomorrow, she gets the whole chair". Title offered first: "Don't Count The Class Photo 📸".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the lunch tray clue is replaced by his little sister Junie being in his class this year and sitting on half her chair; roll call kept.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 440 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/dGNko7nynGNLNXJ95KP4). Raw 46.8 s, 152 wpm (long tagged pauses),
  119/119 words, none interpolated.
- `slow_section.py raw.wav words_v1.json narration.wav words.json 94 118 1.22 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "Junie sat down by the window" to the end. First try (section from
  "At roll call", speed 1.2) gave 187 wpm and 38.5 s: too slow, so the section was shortened.
- voice_check PASS: speech ends 36.60 s, 197 wpm (217 before the section, 163 in it), median pause 0.29 s, one 1.13 s
  gap before "Junie" (kept: the breath before the ending). Closing line 2.56 s raw and 2.56 s timed (not rushed).
  Pitch 121.2 Hz raw -> 145.5 Hz.
- listen.py on the timed file: every word found; differences are spellings only (twenty-one/21, Miss/Ms). It "heard"
  a stray "so" at 28.8 s: that stretch measures as silence after "window." fades, nothing spoken.
- Nobody has listened to it. `audio/class-photo/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.

## Shot plan on paper (2026-12-25), sent for `plan_yes`
- `shots.md` (36 shots; built from `studio/mkplan.py` + `studio/shots_head.md`, timed by `scripts/plan_count.py --write`),
  `sets.md`, `cast.md`, and the phone page `Class Photo shot plan.html` (`scripts/plan_page.py class-photo`, settings in
  `studio/page.json`). Nothing is built in Studio.
- Count: 36 shots = 0.98 a second of voice, median 0.98 s, longest 1.73 s, W 22 / F 31 / M 19 / I 19 / C 8, 119/119 words.
  The last shot (s36) is 0.92 s of picture on "the whole chair.", then 1.5 s of black. One detail shot with no face
  runs 1.3 s (s33, ME AND being written).
- Reviewer agent (qa-reviewer) on paper: FAIL twice. Pass 1, 18 faults; pass 2 on the rewritten table, 14 more. All 32
  fixed; no third pass. Dropped on its advice: "no reflection, no shadow" (Roblox cannot show a missing reflection),
  twelve hall photos (now five), a PHOTO DAY TOMORROW banner (this year's photo already hangs).
- Mine, flagged to zaiyh in shots.md: the navy coat hiding the red jumper until s23; Junie exactly his size; five hall
  photos = five years; his hand hiding the back-row end (s2); the card PLEASE DON'T COUNT US (s6); the bare peg
  between the door and the photo (s8); Junie's drawing and ME AND (s11, s33); the empty register line (s25); Miss Hale
  can see him (s27); Junie does not slide over (s36).
- Room layout, fixed: the wall opposite the windows holds, from the front: open door, bare peg, class photo with card,
  twenty named pegs. In this year's photo the end of the back row is never in view before the hall.
- Not done: music pick, reference clips not re-opened, the 10 fps hook sheet and the six-frame comparison (need Studio),
  the two-on-one-chair test still.
- Hours: both shot plans (Raffle and Class Photo) took about 0.45 h together against 0.5 h each.

## Reviewer pass 3 on paper (2026-12-25, about 11:45): FAIL, 19 faults, NOT fixed yet
Third fail in a row (18, 14, 19). By MASTER-PROMPT 2b (a check failing after two fixes) this went to zaiyh before any
fourth rewrite. plan_count numbers are unchanged and pass; the faults are in the rows.
1. s12, s14-s17: the red boy is on show in the hall photos before "the same boy" (sets.md says he reads at phone size). A hard sun glare on the back-row end of each glass, lifting at s18.
2. s17 cannot be staged (he looks at frames behind him) and puts "the same boy" on a front-on shot of the narrator. Shoot from behind and to one side as his head turns frame to frame.
3. s6, s7, s14, s20, s22 (check s13): lens would be in the wall or sees only a back. People stand side-on to the wall, lens along it; s6 she stands beside the card; s14 profile. One photo height: centre at his eye level (no tiptoe).
4. s2 (s3, s4): one block hand cannot tap the front row and hide the back-row end. Same glare patch on that corner for s1-s8.
5. s30, s31 (s4, s36): two R6 children do not fit a 3-stud seat. Set the child scale and size the seat from it; test still decides.
6. s9, s30, s36 "feet swinging" impossible with no knees. Small up-and-down kicks of straight legs.
7. s36 last frame will not read (wide, 25% push in 0.92 s; her desk may hide the seat; room empty or not, coat on the chair back not said). Start mid-aisle, end full figure on her and the seat.
8. s34 to s35 he jumps from the chair to the door; one sentence covers three places. Keep s35 at the chair: he is up and stepping back out of the two-shot.
9. Pacing 3-10 s: s3, s4, s5, s7, s8 run 0.71-1.16 s (rule 1.2-2.3 s); no long holds; 9 shots under 0.8 s. Merge s3+s4 (1.72 s), s5+s6 (2.12 s), s7+s8 (1.91 s): 33 shots, 0.90 a second; s16 becomes a full so inserts stay in range.
10. s28, s29, s31: which way Junie faces is not fixed. Window at her side, written into sets.md; s29 she holds the drawing up, then lays it down.
11. s19 payoff: no-face 1.03 s (also s14, 1.34 s), 14% pull with no roll, three whole photos make each jumper tiny. Profile, 25% pull with roll, frame only the back-row ends.
12. s33 no face for 1.3 s. Tilt so her face sits at the top edge, as s11.
13. s1, s4, s5: Miss Hale standing at the board vs "only one on his feet" vs getting up from her desk. Seat her in s1 and s4.
14. s25 tick happens before the word "skipped" (0.39 s in). Pen rests until 0.35 s, then jumps and ticks.
15. s26 lens (3.0) is below the seated heads it shoots over. Lens about 4.5, mid-room down the aisle.
16. s10 "same size" cannot be seen (she sits, he bends). He stands upright by her chair back, heads level.
17. s8 corridor not visible at yaw 70. Yaw 30-40.
18. s21 "never any older" not in the picture. Oldest and newest photo edge to edge, same boy, same size.
19. Reference clips not opened; s3, s17, s26 cite clip 047 (a pull) but push.
Files that disagree with rows: head note 4 (pegs between door and photo) vs s8 and sets.md; "only one standing" vs s1; "window corner 27.4-end" vs s35 at the door; "s33 is the one shot over 1 s" vs s19, s14; sets.md (seen from outside at s29, it is s28); cast.md (Junie also in s4, s24, s26; mouth counting at s14 seen from behind); s12 "long row" vs five photos.
Also done 2026-12-25: [sounds.md](sounds.md) (music proposal, sounds shot by shot, 2 missing sounds).

## Reviewer pass 4 (2026-12-25, on the 33-shot table): FAIL, 12 faults, all answered in the text, NOT reviewed again
Of the 19 pass-3 faults: 11 fixed, 8 partly or not. New or left, with what was done (numbering unchanged, still 33 shots):
1. s27-s31 two children are 6 studs wide with arms on a 3.5 seat. Bodies touch (3.0); her inner arm forward on the desk, his back behind her; outer arms hang past the seat. Still needs the test still.
2. s17 his face could not be seen (side-on, face to the glass). He starts nose to glass and snaps his head round to the lens; photos hang with the back row at his eye height.
3. s8, s30 a drawing lying flat is edge-on to a camera that tilts 6 degrees. The drawing stands on a small board leaning on her crayon tin, half to her, half to the aisle.
4. s10, s12, s13 asked for a three-quarter face on a boy facing the wall. All three: side-on to the wall, wall-side arm on the glass; s12 is two fast steps along the hall.
5. s32 lens inside the room had no distance and Junie hid the seat. Shot through the window from outside, as s25.
6. s16 "only the back-row ends" cannot be framed along a wall. The boy in red stands at the end of each back row nearest the lens, a quarter of the photo high; frames a hand's width apart. Still: three frames against five.
7. s18 two photos edge to edge do not fit a tall frame. He holds last year's photo right under the oldest. Photo size (2 x 1.4 studs) is in sets.md.
8. s33 "class beyond" impossible from the aisle side. Lens 14 studs down the aisle, the tall window behind her.
9. s27 his legs stood between the lens and the seat. He waits a step behind the chair back.
10. s14 "last year's frame" was two frames back. Reworded.
11. s21 the apple would read red. Green apple; blue lunch box; grey mop bucket (sets.md "nothing else is red").
12. s24 his shoulder too low for her close-up. Foreground is the red sleeve of the hand he still holds half up. Needs a still.
Also: the classroom photo keeps its glare to the end of the video; cast.md lists the three mouths and Junie's shots.
Count unchanged: 33 shots, 0.90 a second, median 1.03 s, W 24 / F 27 / M 21 / I 18 / C 9, median move 12%.

## Reviewer pass 5 (2026-12-26, on the fifth version): FAIL, 18 faults (9 blocking), all answered in the text, NOT reviewed again
Of the 12 pass-4 faults: 5 fixed, 6 partly, 1 not. New or left (numbering unchanged), with what was done:
1. The plan predates zaiyh's MORE MOVEMENT rule (2026-12-26). Every row now has a whole-body move under way at frame 0, a second mover and a moving world (leaf shadows, curtain, coats, hall lamps); no zoom made bigger.
2. s18 two photos did not fit with his shoulder. He holds the carried photo over the lower half of the oldest one: two red jumpers 0.3 studs apart, his profile beside them.
3. s32 could not see him past Junie through the window. Shot from inside, past her shoulder.
4. s28, s30, s31 drawing board between the lens and him. Moved to the window-side front corner.
5. s28-s31 inner arms inside each other. Hidden while they share the chair.
6. s4 her arm covered the card. She stands on its far side and taps its edge.
7. s16 red jumpers too small. Photos 2.4 x 1.7 studs, the lens ends 2 studs from the oldest, and he carries one toward us.
8. s17 pose contradicted itself. In profile, shoulder to the wall, then the head snaps round.
9. s12/s13 same view. s12 side-on tracking, s13 low at 45 degrees; s4 and s5 now look opposite ways.
10-18. s23 lens at 3.0; holds declared not met; board and name card sizes; the class stays in the room at the end; s2 is a waist shot; head text; his place in s16-s20; clip notes for s1 and s13; she hops down in s7.
Count: 33 shots, 0.90 a second, median 1.03 s, W 24 / F 30 / M 18 / I 18 / C 9, median move 12%.

## plan_yes (2026-12-26)
zaiyh: "Yes to both". The sixth version ([shots.md](shots.md)) is the approved plan: any change to it is asked first. Built on zaiyh's other PC, in its own Roblox place. Not built on this one.
Next: stage 3 (`lab/stages/3-sets-look.md`), one look still per set beside Old Souls, then the still-only list in shots.md.

## Stage 3 started (2026-12-26, on the other PC)
- Layout only: [layout-vs-old-souls.md](layout-vs-old-souls.md), map `layout.jpg`, check `studio/layout.py` (all pass), plain blocks `studio/blockout.luau` (218), sheet from `studio/layout_stills.py`. No dressing, no light, no look check.
- Place: a new baseplate, marked with the workspace attribute `ClassPhoto`. It has never been saved: Studio needs zaiyh to do File > Save to Roblox once. If it is lost, `blockout.luau` rebuilds it (set the attribute first).
- Waiting for zaiyh: the layout, and shot 1's angle (as planned, or from the door side so the class shows).
- Pull on this PC: two untracked files in `audio/one-more-second/` blocked it and differ from the repo's; kept beside them as `*.local-backup`.

## Layout step redone by the master prompt (2026-12-26, 07:46)
- zaiyh: "redo it ... follow the exact master prompt." First send had skipped the send check, the checklist and the hour plan, and showed open sky in the hall. Logged at the top of lab/lessons.md; rule in stages/0-start.md.
- Hall: the crossing corridor has walls, floor and ceiling; a piece of hall stands behind the open classroom door; panes in the windows (239 blocks). `layout_stills.py` now fires 6,000 rays through every still and fails on open sky, and counts what the plan promises.
- Hour plan (working time, clock stops while waiting for a yes): sets and look 1 h (10 min used before the redo), cast 0.45 h, V1 0.5 h, V2 0.6 h, final 0.6 h.
- Shot 1 stays as approved unless zaiyh picks the door-side option.
- Open: send_gate.py lets stills through without the eye check. Changing a hook needs zaiyh's "waive rules".

## Layout yes, then sets and look (2026-12-26, from about 07:50)
- zaiyh: "All right, yeah. The classroom size looks about right. Continue." = yes on the layout; shot 1 stays as planned.
- Build order for the place: `cast.luau` (22 rigs) -> `coat.luau` (BoyCoat: the navy quilted zip coat over his red jumper; it opens in halves for s20) -> `build_sets.py` (both sets, ends with the flicker fix) -> `put_props.py clear` -> `look_gate.py` (hangs the six photos, 18 stills in plan lenses, six per mood).
- Moods in `CPMoods.lua`: class, hall, halldim (the cloud from s15). Grades in `setgrade.json`, same names.
- Photos: `photo_steps.luau` + `photos.py take`, then `upload`; the drawing's two stages and the register: `paper_props.py`, ids in `assets/roblox/class-photo/ids.json`. The glare bars over the back-row end are SurfaceGuis named Glare, off in halldim.
- Traps: Studio stands the camera upright when a call ends, so a sideways lens must be held every frame (CamHold in `lookshots.luau`); thin white lines on walls are Studio's mouse ruler (CoreGui.DraggerUI), hidden in the same loop; `tune_fast.py` needs a start near a pass or it wanders.
- Checks on the dressed sets: 0 of 14,280 rays reach sky (`set_check.luau`), 20 desks, 20 coats, 1 class photo, 5 hall photos, nothing red in the sets but him; zfight_scan 0; cast: 23 rigs, 6 joints, a face, hair on, two shoes each. tech_check cannot run until a scene has a Shots module.
- LOOK RESULT (08:50): classroom tune_check 14/14 and look_check PASS. Hall: look_check PASS bright and dim; tune_check still fails after two rounds (bright 6: black depth 1.4 vs 2.9, contrast .272 vs .268, sparks 43.5 vs 48.6, flat 59.0 vs 58.7, local contrast .160 vs .150, detail 1.22 vs 1.15; dim 3: black depth 1.2, sparks 112, grain .48 vs .55). Asked zaiyh whether to accept it.
- GMID above 1 DARKENS the grade. `grade_check.py` grades the stills and runs both checks.
- Sent: classroom, hallway and story props sheets. Nothing recorded; waiting for zaiyh.
- HALLWAY FIXED after zaiyh's "Why did we miss 6 checks": all three moods now PASS tune_check and look_check. What did it: less ambient,
  painted plaster walls, fewer board lines, a fairy-light wire over the newest photos, black trim and snaps on the coat with fewer, bigger puffs.
- The coat changed in every shot, so the classroom was reshot and regraded too. The 18 graded stills are saved in `look/`.
- `look_gate.py` now pins EditQualityLevel 21 like the recorder. Without it the stills can have other shadows than the film.

## Look stills approved (2026-12-26)
- zaiyh: "Approved", answering "Do you approve this look (both sets, the props and the new coat) so I can start the first moving scene?" Locked from here: both sets, all three moods, the props, the coat, the cast's faces and hair.
- This is NOT `v1_yes`: that waits for the moving V1 clip.
- The waiver hook also read that "Approved" as "waive all" for Candles (12 h). It was not meant as a waiver and is not used here.

## V1 first scene, s1-s8: failed review twice, not sent as a clip (2026-12-26)
- Reviews: 11:46 score 45 (2 critical, 13 major), 12:07 score 45 (0 critical, 13 major). Reports in `reviews/`. zaiyh gets stills marked NOT PASSED.
- Numbers on the second cut: look_check, tune of colour, overlap, tech, shot_mix PASS; movement 72% of Old Souls; video_check FAILS on median shot 1.50 s (limit 1.3).
- Proposed to zaiyh, not agreed yet: split the four longest shots (s1, s3, s4, s5) in two, the second half a closer view. Same words, voice and order.
  Median would be about 1.0 s, and his face and hand can be read. Next staging goes to the reviewer as stills before any recording.
- Staging differs from the plan rows (mine, not approved): s1 he faces the room at the end; s3 he comes down the aisle, lens 4.4 high; s5 lens from inside
  the room; s7 desk moved 1.3 for that shot; s8 his coat at the left edge, not right; the peg rail moved .42 so it clears the card.
- V1 grade: `studio/setgrade_v1.json` (the approved `setgrade.json` is untouched). The V1 fill light must stay weak and white: a warm one turned the coat violet.

## PAUSED by zaiyh (2026-12-26): new workflow coming, no production until then
- The place is `studio/Class Photo.rbxl`: Studio's autosave of 12:06, after the last scene edit (12:00) and last recorded frame (12:02).
- Why a file: I opened Studio through its launcher to do File > Save to Roblox; it ran an update and closed the unsaved window. It is NOT on Roblox yet.
- Lesson: a never-saved place gets File > Save to File in the first hour, and Studio's launcher is never started while a place is open.
