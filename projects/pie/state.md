# Never Eat A Pie With No Name: state

**Now (2026-12-29):** script, plan and voice done (48.0 s). The first look was rejected; the kitchen was rebuilt from store models and catalog clothes and zaiyh said yes to it. All sets and the cast are rebuilt the same way (`studio/build_world.py`, one set in the world at a time) and s1-s12 are acted on them. The street behind the queue was added at zaiyh's request, matched to Old Souls' day streets, still sent, waiting for an answer.
Approved kitchen: `studio/kitchen_ref.luau`, clothes `studio/outfits.luau` + `outfits_boy_finch.txt`, store models `studio/audition.py`. Cameras: `library/camera/AngleFinder.lua` through `studio/find_angle.py`, then look at the winners. Compare with `studio/ref_frame.py` and `ref_score.py`.
Rejected, do not use for the look: `kitchen.luau`, `places.luau`, `cast.luau`, `props.py` (Blender).
**First clip approved 2026-12-29** (s1-s12, "This is nice", "Keep goin"): shots, pie, slice, dish, `R.run` and the vault scene are locked; approved frames `out/pie/v2h`, file `renders/pie/Pie V1 fixed.mp4`. Storyboard of all 36 shots sent 2026-12-29 (`studio/storyboard.py`). s13-s35 are in `studio/middle.luau` (helpers from the top of `opening.luau`, joined by `scenes.py`); the night and morning kitchen is `home_ref.luau`, a copy, so the approved kitchen stays as it is. Night shots get a softer black point in `grade_clip.py`. s24 became a wide of the car in the rain. Next: record 386-1440 (`out/pie/d1raw`), grade, sounds, music, checks, draft (STOP 3).
**Approved (quoted, dated):** story and title: zaiyh 2026-12-29: "Yep. Go ahead. In the beginning, we animate this. I want to see him biting the pie and showing a quick flashback of robbing a bank." | look: zaiyh 2026-12-29, on "Pie kitchen corner angles.jpg" (corner angle, other side, new hair): "Yes, continue. It looks great." This is the look of the kitchen, the boy and Mr. Finch, NOT the first clip (v1_yes stays open) | finished:
**Locked by those:** every word of `script.txt` (161 words since the new ending), the title, and the opening: he bites the pie, then a quick flashback of him robbing a bank.
**Limit from zaiyh:** under a minute.
**Passed hard samples:** none
**Open faults:** song is Fallen Down (comforting), in the mix from the soundboard folder, rights not confirmed (`sounds.md`); all sounds are in and licensed (`sounds.md`), none heard; wides 19% of the time (target about 25)
**Look:** `look.md`
**Notes from zaiyh that apply to every scene:** the camera moves slowly all the time, never parked, never only a zoom (2026-12-29, `lab/reports/gneef-camera.md`); leave some holes for the comments, but only ones that do not hurt the story (2026-12-29).
**Unchecked:** the final wording has had no cold read of its own (two earlier versions did: 8.5 and 8 out of 10).
**Hours used / budget:** 0 / about 4

**2026-12-29, draft 2 at STOP 3:** `renders/pie/Pie draft 2 (phone copy).mp4`, all checks PASS, waiting for zaiyh. s26 fixed: the car model lies on its side axis, so turn it in the world (`CF * yaw * H.Rotation`), never after its own rotation; brake lights sit on its back, not inside it.

**Draft approved with changes, 2026-12-29** (v2_yes, quoted in `gates.json`). Done: new fur puppy (`scripts/blender/props/biscuit_fur.py`, pushed with `studio/push_vc.py biscuit_fur`, lives only while Studio is open) and its animation (`dog`, `gallop`, `pup` in `studio/middle.luau`); s35 cut, the video ends on "Ooh, pie." (46.2 s, 1386 frames, 161 words); glitch frames fixed (causes in `workflow/rejections.md`). House set: run `studio/home_ref.luau` by itself, never `build_world.py HOME` (it deletes the stored set and stops). **Next: STOP 4**, `renders/pie/Pie FINAL master.mp4` and its phone copy.

**FINISHED, approved 2026-12-29** (v3_yes: "Yup it's done"). The whole video is locked. Master `renders/pie/Pie FINAL master.mp4`; not uploaded, uploading needs its own yes. Song rights still not confirmed.

**Thumbnails and titles offered 2026-12-30, waiting for his pick.** `renders/pie/Thumbnail A - the note.jpg` (recommended), `B - no name`, `C - one bite`, made by `studio/thumbs.py tA tB tC` (needs the pie Studio open; the film is not touched). None shows Dad, so the twist stays hidden. For a thumbnail the fringe is lifted off the eyes and the open mouth is wide and mostly dark: a round red one read as a clown nose. Titles: Never Eat A Pie With No Name 🥧 (approved with the script, recommended), Never Eat The Pie On The Fridge 🥧, Every Pie Hides A Secret 🥧.
