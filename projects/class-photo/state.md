# Class Photo: state

**Now:** stage 6, first scene (s1-s8), all eight restaged as stills in `studio/V2Shots.lua` (`V1Shots.lua` is the rejected version). `studio/stills.py` captures
any frames of it. Three review rounds done: s2 and s8 pass, the other six do not. Next: zaiyh's answer on simplifying those six rows (sent 2026-12-26). No recording until the stills pass.

**Place file:** `studio/Class Photo.rbxl`, recovered from Studio's autosave of 2026-12-26 12:06. Not on Roblox yet. Open it from the file and check the scene first.

**Approved (quoted, dated; the full text is in `gates.json`, which wins):**
- Story, title and nine answers: 2026-12-25, "Yes, change Blue Door / Approve Raffle and Class Photo; I rework Blue Door to your note first"
- Shot plan, sixth version, 33 shots: 2026-12-26, "Yes to both / Class Photo gets built on the other PC, Raffle on this one once Studio is free"
- Layout: 2026-12-26, "All right, yeah. The classroom size looks about right. Continue."
- Look stills: 2026-12-26, "Approved" (both sets, the props and the new coat). This is not the V1 approval.
- Not given: V1, storyboard, V2, V3.

**Locked by those:** script, voice take 1, the 33-shot plan, both sets, three moods, the props, the coat, the cast's faces and hair, `setgrade.json`.
**Passed hard samples (stills, reviewer):** s2 80, s8 82.
**Open faults:** two reviews, both 45 (`reviews/`, 2026-12-26 11:46 and 12:07); the second had 0 critical, 13 major. Same causes: the face lost or cut (s4), hands
that read as cards (s1, s3, s6), arms held out (s5, s7), Junie smiling at the lens (s8), two empty front desks (s3). `video_check` fails on median shot length, 1.50 s against 1.3.
**Tries so far (V2 stills, 2026-12-26, reports in `reviews/`):** s2 50, 65, then 40 as a close-up with no face (dropped: worse than the plan); s8 55, 65; s1/s3/s4 35. Whole scene: 50, 45, then six shots 60 (s1 65, s3 62, s4 65, s5 68, s6 62, s7 60). s6 passed once at 80, then failed twice.
**What worked:** for a hand on a wall photo, put the lens near the wall and look ALONG it, the person beyond the photo: the arm stays behind the picture, the face stays in.
For a hand by a card, the lens square to the wall and the person facing the room, so the arm is seen side-on and stops short of the words.
**Known small faults:** none open. The thin white line was Studio's hover box; `stills.py` now locks the parts while it captures (`workflow/engine.md`).
**Not yet agreed by zaiyh:** splitting s1, s3, s4 and s5 in two; the staging changes listed at the end of `notes.md`.
**Look:** moods class, hall, halldim (`CPMoods.lua`); V1 grade `studio/setgrade_v1.json`. A warm fill light turns the coat violet.
**Gates:** keeps the five approvals it started with.
**Unchecked:** sound has not been heard; nothing seen at playback speed.
**Hours used / budget:** started 2026-12-25; working hours are not recorded in one place.
