# Stage 3: shot cards, voice, rough cut

## Do this FIRST: copy these four lines to the top of `shots.md` and fill them in

Something in the picture must change every few shots. If only the narrator says it changed, the plan is not ready.

1. **New look by 5 seconds** (new place, colour or strange thing). Shot code and what changes:
2. **It leaves a mark.** What the big event changes that we still see afterwards (her hair stays green). Shot codes:
3. **Person and threat in one shot** (the monster, or the thing they could lose), then a big reaction. Shot codes:
4. **The past is acted out**, never only a photo or letter. Shot codes, or "no past in this story":

Write the ideas first and add the shot codes once the rows exist. A blank line, or a shot that does not show it, means change the shots before going on.

## Steps

Skills: `camera`, `animation`, `physical-contact`. Mistakes: M06, M07, M26.

1. `shots.md`, one card per shot, every column of `MASTER.md` "Shot cards" filled in. Sizes and camera moves: the table at the top of the `camera` skill.
   Open the reference picture of each card while writing it. No fitting entry: `own: <why>`.
2. "Must be seen" is one thing: a face, a hand on an object, a sign, a place. Two things usually means two shots.
   **Props act:** each wide has one prop doing something that tells the line, written in "what moves besides them". Mark the rows where the story prop is first seen, changes and
   pays off. A wide may go without when the person's own action is the point.
   **Places:** for every shot in the busiest place ask "does this line need this set?" No (a memory, a joke, a comparison, a general line): put it somewhere else that shows the line, and use that place twice. Never move a clue, a shot in the middle of a tense scene, or one that breaks the story's logic.
3. Read the rows without the script. The story should still be clear.
4. Check the paper once myself, the four lines first: each named shot must really show it. Fix, then stop.
   **Then `scripts/plan_count.py <shots.md> <words.json>` must say PASS** before any set is built: wides, full bodies, close-ups, zooms in, pull-backs, sideways moves, no blank card.
   A wide shows the place with depth (something near, the person doing something, a far end worth looking at). A car or a door alone does not show the world.
5. **Do not stop for zaiyh here.** Write in `plan_yes`: "own check, not seen by zaiyh", the date and what was looked at. Never write it as if he had seen the plan.
6. Voice: locked voice and settings, delivery tags, ~205 wpm, slower reveal. `voice_check.py`, then `listen.py` after any edit.
7. **Rough cut: the whole video, one simple still per shot, under the real voice.** Fast on purpose: grey blocks, library sets and undressed figures are fine (tell zaiyh so before the first still: it was missed on Three Knocks and Asleep First). Every one of them is rebuilt for the first clip, none is carried over, but every camera stands where its card says,
   and people are the size the card says. Name the stills `s1.jpg`, `s2.jpg` ... then `scripts/roughcut.py <video> <stills folder>`. Watch it once myself for order, sizes and pace, fix, one round.
   **STOP 2, ROUGH CUT.** Send it: "nothing here is finished; look at the order, the camera and how close we are". Quote the yes into `roughcut_yes`, notes into `zaiyh.md` and the cards. No set is finished before that yes.
   A change to the script goes to zaiyh first; shot changes are mine and are listed.
8. Song and sounds: write source and licence for each. No licence, no use.

**Exit:** the four lines filled in and true of the plan, every card full, `plan_count` PASS, voice passed, licences written, `roughcut_yes` quoted.
