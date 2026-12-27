# Class Photo: state

**DONE (2026-12-27):** zaiyh: "Yes it's the final". File: `renders/class-photo/Class Photo - FINAL 2026-12-27.mp4` (made from `out/class-photo/final_1227b/`). Shipped on zaiyh's call, not on a pass: last review 60/100 (s10, s16, s33 restaged after it, not re-reviewed), movement 57% of Old Souls. Not uploaded. Song: zaiyh 2026-12-27, asked about the right to use it: "Yes I have the right please make final" (the upbeat One More Second song). Open: nothing but the upload; thumbnail approved by zaiyh 2026-12-27 ("Yes now I need a title"); title "Don't Count The Class Photo 📸" confirmed by zaiyh 2026-12-27 ("Ok we are goin with the first") (`renders/class-photo/Don't Count The Class Photo thumbnail.jpg`, no words).

**Newest (2026-12-27 07:50):** zaiyh said yes to version six ("Yeah, that's fine. Go ahead."). All 33 shots are staged in `studio/V2Shots.lua` with the calm acting; overlap, tech, shot_mix and zfight pass on the whole timeline. I looked at first, middle and last frame of the new shots and six frames in a row of the walks and hops. Sizes changed in `shots.md`: s12, s14, s23, s26 wide; s16, s25 full. Next: reviewer on stills, record, sounds, full draft to zaiyh.

**Newest (2026-12-27 07:26):** zaiyh watched version five: his only issue was "too animated", arms like flying, bad walk. Version six (`out/class-photo/v1_1227i/`) fixes that and waits for his eye. In s7 Junie stands but keeps drawing on a held board.

**Now (2026-12-27 06:15):** the first scene is recorded as a clip, NOT PASSED. Blind reviews of five recorded versions: 55, 60, 50, 65, 62 (80 needed; reports in `reviews/`). Newest: `out/class-photo/v1_1227h/`. look, overlap, shot_mix, tech and zfight checks pass; video_check fails (movement 62% of the reference against 70%, median shot 1.50 s against 1.3).
Open Majors: s1/s2 counting not readable, s3 walk looks like a waddle, s4 taps not seen, s7 a lineup, and Junie stands in s7 between two shots of her drawing (keep her seated). Stopped to ask zaiyh how to go on.
Learned: a raised R6 hand facing the lens reads as a phone; swing it along the wall. Arm "out" in `pose()`: 0 hangs straight, negative pushes the shoulder block out. Studio records only a range written as plain numbers.

**Review bar tested (2026-12-27):** two known openings were scored blind with the same rubric. Old Souls got 50 (small copy, its last shot cut short by the test) and Eyes Down V1, which zaiyh approved, got 20. Class Photo version five got 62. So "lowest part 80" does not separate approved work from rejected work. The bar is unchanged until zaiyh approves a new one. Measured the same way, movement and median shot: Old Souls opening 7.98 and 1.1 s, Eyes Down V1 6.34 and 1.1 s, Class Photo 3.40 and 1.50 s. Pace is the measured gap.

**Before that:** stage 6, first scene (s1-s8) as stills in `studio/V2Shots.lua` (`V1Shots.lua` is the rejected version); `studio/stills.py` captures any frames. zaiyh said "Yes" (2026-12-26) to one action per shot in s1, s3-s7 (end of `shots.md`).
Stills, 2026-12-26 23:32: s1-s8 all passed at 80 or more (s3 80 and s6 82 in scene39; separate reviews). s3 is zaiyh's pick B, wide from the back of the room. Nobody may look at the boy before s24 (planted clue): looks removed from s3 and s6. overlap, tech, zfight pass on the current file. shot_mix FAILS on s3 (it measures the tallest person, a pupil near the lens, 0.48 = full, paper says W). Asked zaiyh to list s3 as full-body, picture unchanged; that needs two later wides (s14 and s23 suggested, his to answer). Next, on his yes: s3 size F in shots.md, shot_mix, record frames 0-368 once, grade, `studio/clip.py`, reviewer on the clip, send.

**Place file:** `studio/Class Photo.rbxl`, recovered from Studio's autosave of 2026-12-26 12:06. Not on Roblox yet. Open it from the file and check the scene first.

**Approved (quoted, dated; the full text is in `gates.json`, which wins):**
- Story, title and nine answers: 2026-12-25, "Yes, change Blue Door / Approve Raffle and Class Photo; I rework Blue Door to your note first"
- Shot plan, sixth version, 33 shots: 2026-12-26, "Yes to both / Class Photo gets built on the other PC, Raffle on this one once Studio is free"
- Layout: 2026-12-26, "All right, yeah. The classroom size looks about right. Continue."
- Look stills: 2026-12-26, "Approved" (both sets, the props and the new coat). This is not the V1 approval.
- Not given: V1, storyboard, V2, V3.

**Locked by those:** script, voice take 1, the 33-shot plan, both sets, three moods, the props, the coat, the cast's faces and hair, `setgrade.json`.
**Passed (stills, reviewer):** s1 80, s5 80, s6 80, s7 80, s8 80.
**Open faults:** s4 as above. s1's card reads "COUNT U". Thin white lines still show in some stills. `video_check` fails on median shot length, 1.50 s against 1.3.
**Tries so far (V2 stills, 2026-12-26, reports in `reviews/`):** s2 50, 65, then 40 as a close-up with no face (dropped: worse than the plan); s8 55, 65; s1/s3/s4 35. Whole scene: 50, 45, then six shots 60 (s1 65, s3 62, s4 65, s5 68, s6 62, s7 60). s6 passed once at 80, then failed twice.
**What worked:** for a hand on a wall photo, put the lens near the wall and look ALONG it, the person beyond the photo: the arm stays behind the picture, the face stays in.
For a hand by a card, the lens square to the wall and the person facing the room, so the arm is seen side-on and stops short of the words.
**White lines:** locking the parts in `stills.py` did not remove them all (s3 84, s8 335); cause not proven. Check the recording for them.
**One-shot cheats to tell zaiyh:** Ada's green coat is hidden in s4 only.
**Not yet agreed by zaiyh:** splitting s1, s3, s4 and s5 in two; the staging changes listed at the end of `notes.md`.
**Look:** moods class, hall, halldim (`CPMoods.lua`); V1 grade `studio/setgrade_v1.json`. A warm fill light turns the coat violet.
**Gates:** keeps the five approvals it started with.
**Unchecked:** sound has not been heard; nothing seen at playback speed.
**Hours used / budget:** started 2026-12-25; working hours are not recorded in one place.
