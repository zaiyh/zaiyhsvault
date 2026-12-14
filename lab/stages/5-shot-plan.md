# Stage 5: the shot plan (on paper, before any camera code)

Ends with `plan_yes`: zaiyh approves the plan. After that, the plan is what gets built. Anything that changes it
gets asked first.

## The plan table (`projects/<video>/shots.md`)
One row per shot:

| shot | words | seconds | size | lens height + angle | who | WHAT THEY DO | camera move | foreground | Old Souls clip it copies | what that clip does | must not change |
|---|---|---|---|---|---|---|---|---|---|---|---|

- **Old Souls clip it copies**: a clip from `out/ref/os_clips/index.md`.
- **What that clip does**: what I actually see in it, with times and numbers, never just "watched it". Example:
  "0.0-0.4 s lens at chest height, 3/4 front; pushes in ~20%; he turns and points left; cut on 'gone'".
  Open the clip's frames to write it (first, middle, last frame at least). If the clip doesn't show what I wrote,
  zaiyh catches the misread here, on paper.
- **Must not change**: what zaiyh already approved in that shot.
- Any reference zaiyh sends (a fight, a VFX clip): the same treatment. Before using it, write its beats with times
  (wind-up, contact, flash, hold) and what to copy from it, and send that with the plan.

## Old Souls camera grammar (build every row from this)
- Lens LOW (hip to chest height) and CLOSE, wide-ish lens, a foreground object near the lens (rail, table edge, bush,
  door frame, a shoulder). Looking slightly UP at people. Never a lens in a ceiling corner looking down.
- People DOING something in every shot, framed full figure or waist-up IN their set, with the set readable behind them.
- Camera always moving: push-in by default; some pull out; travel with walkers (backwards in front, or beside); whip
  moves on action. Numbers: `old-souls-numbers.md`.
- Each set opens with a wide that shows the place off, then the coverage: wide, full, low 3/4, over-shoulder, insert.
- Cut on words: a line of 2+ s becomes 2-3 angles or a jump-cut push. Crowds packed tight and moving.
- Turn actors to face into the room, not into a wall, so the lens has space.

## Count it on paper (fix the mix here, not after recording)
- [ ] Median shot <= 1.3 s, none over 3 s
- [ ] An action in every shot
- [ ] Mix ~25 wide / 30 full / 20 waist / 15 insert / 10 close-up; close-ups only on the 3-5 peak lines, eyes-to-chin, head whole
- [ ] <= 2 POV shots; a POV frames a FACE, never a ring of wall
- [ ] No setup used more than 2 shots in a row
- [ ] No-face shots <= 1 s, and only as inserts that name their line
- [ ] Every row names its Old Souls clip

## Compare before sending
Put 6 planned frames (one per set) beside 6 Old Souls frames of similar beats (`out/ref/os_shots/`): lens height,
framing, foreground, how busy. If ours look different, change the plan, not the reference.

## Placing cameras (after plan_yes)
- Every shot with a person: `close()` (full figure by default, MED list for dialogue, TIGHT for peaks only) or
  `facing()`/`twoShot()`, then `scripts/roblox/solve_angles.py` solves the angle on the real camera (no rope, arm,
  hair or wall over a face; no back of a head on a line that needs the face; nothing in front of the lens).
- Never hand-place a camera on a person. Solver score ~31 = no clean angle: restage the actor or change the shot type.
- Keep shot codes in shot order everywhere.

## From past videos (lessons.md line refs)
- Shoot an emotional beat as a sequence: establish, over-the-shoulder, the face, the prop, the clue. (716)
- The payoff word gets the biggest image. (276)
- Close-ups of an action frame the prop AND who it acts on. (137)
- Never a table between two characters with the camera side-on: over-the-shoulder, then a close-up. (361)
- Big props, horses and vehicles swallow the frame: frame part of them on purpose, from 3/4 above. (240, 304)
- Whips only on real reveals, and smaller; look at one mid-whip frame per whip. (125)
- No depth of field on a moving face with fixed focus. (750)
- Tracking: let the subject pass the camera instead of matching its speed. (442)
- Keep chins above ~62% of frame height, clear of the caption spot; check the last frame of each close-up. (365, 91)
- No view repeated within 3 shots (stricter than "no setup 3 in a row": use this one). (728)
