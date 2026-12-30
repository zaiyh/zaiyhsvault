# Stage 3: shot plan, voice, timed reel

## Do this FIRST: copy these four lines to the top of `shots.md` and fill them in

Something in the picture must change every few shots. If only the narrator says it changed, the plan is not ready.

1. **New look by 5 seconds** (new place, colour or strange thing). Shot code and what changes:
2. **It leaves a mark.** What the big event changes that we still see afterwards (her hair stays green). Shot codes:
3. **Person and threat in one shot** (the monster, or the thing they could lose), then a big reaction. Shot codes:
4. **The past is acted out**, never only a photo or letter. Shot codes, or "no past in this story":

Write the ideas first and add the shot codes once the rows exist. A blank line, or a shot that does not show it, means change the shots before going on.

## Steps

Skills: `camera`, `animation`, `physical-contact`. Mistakes: M06, M07, M26.

1. `shots.md`, one row per shot: code | words | seconds | **must be seen** | who and what they do (notice, act, react) | size and lens side |
   what moves besides them | light and colour beat | sound | reference entry | hard? | already approved.
2. "Must be seen" is one thing: a face, a hand on an object, a sign, a place. Two things usually means two shots.
   **Props act:** each wide has one prop doing something that tells the line, written in "what moves besides them". Mark the rows where the story prop is first seen, changes and
   pays off. A wide may go without when the person's own action is the point.
3. Read the rows without the script. The story should still be clear.
4. Check the paper once myself, the four lines first: each named shot must really show it. Fix, then stop.
   **Then `scripts/plan_count.py <shots.md> <words.json>` must say PASS** before any set is built: first wide by shot 3, wides and full bodies 20% each or more, close-ups 15% or less.
   A wide shows the place with depth (something near, the person doing something, a far end worth looking at). A car or a door alone does not show the world. Pull back on reveals.
   The story may need a rule broken: write `BREAK <key>: <reason with the shot codes>` in `shots.md` (two at most) and tell zaiyh with the storyboard. Never bend a good story to fit a number.
5. **Do not stop for zaiyh here.** Write in `plan_yes`: "own check, not seen by zaiyh", the date and what was looked at. Never write it as if he had seen the plan.
6. Voice: locked voice and settings, delivery tags, ~205 wpm, slower reveal. `voice_check.py`, then `listen.py` after any edit.
7. **Timed reel:** plan drawings or grey boxes under the real voice. Watch the order of images. Fix pace here, while it costs nothing.
   A change to the script goes to zaiyh first; shot changes are yours.
8. Song and sounds: write source and licence for each. No licence, no use.

**Exit:** the four lines filled in and true of the plan, plan and reel passed my own check, voice passed, licences written.
