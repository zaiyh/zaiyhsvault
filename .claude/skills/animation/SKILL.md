---
name: animation
description: Acts and animates Roblox R6 characters for story videos - thought before action, weight, walks and runs, reactions, dialogue, crowds, fights. Use in stages 5 and 6 or when movement looks stiff, sliding, weightless, posed or lifeless, or nobody is doing anything. Replaces the old fight-scenes skill for these videos. Not for games.
---

# Animation and acting

**Job:** a viewer with the sound off knows what the person noticed, felt and did.
**Works with:** `scene-match` (the norm: act from code, beside the reference), `physical-contact` for anything touched, `characters` for faces.

## Principles
1. **Notice, think, act, react.** Eyes first, then head, then body, then the action, then what it cost.
2. Weight: something goes the other way first, the body arrives late, then settles.
3. One clear pose per idea. It must read as a black shape.
4. People act on each other, not for the camera.
5. Standing is a choice with a reason, never what is left over.
6. The lens may stay still if the person does not.

## Method
1. For each shot write: wants what, notices what, does what, how it ends. The action starts before the shot does.
2. Pick the key pose. View it as a flat black shape. Exaggerate R6: lean 10-20 degrees, turn hips against shoulders, drop or raise the whole body.
3. Time it at 30 fps. Look or head 3-6 frames before the body. Wind-up 4-8. The move 3-6 for fast, 10-20 for heavy. Settle 6-10. These are
   starting points, not rules.
4. Reaction starts 6-8 frames after its cause.
5. Hold a pose long enough to be read, with breath, blink or hair moving. Constant wobbling is not life.
6. Second layer: another person reacts or carries on with a job; something in the world moves because of it.
7. Look at eight frames in a row, three apart, plus the clip. Follow a foot, a hand and the head.

**The norm for walk, run, stop, turn, stand, talk and listen: `library/actions/Moves.lua`** (zaiyh, 2026-12-28: "Yes, this is the new animations. I love them.").
One score per person, how to at the top of the file. Never slide a body with `lerp` while the legs fade: that is the "they just stop" fault. Never leave anyone square
to the lens with both arms hanging: a turned, uneven stance. Cut before a walk ends when the stop tells nothing, as Old Souls does. Not covered yet: carrying, hugging,
sitting, stairs, curved paths.
**Running: `library/actions/Run.lua`** (2026-12-29, "This is nice"): 0.4 s a cycle, 16 studs a second, back leg kicked up nearly level, arms one frame late, body leaning in. It replaces the `run` kind in Moves.
**Calm rooms:** slow it with `speed`. Older videos used Roblox's own R6 walk (animation 180426354; `walk()` in `projects/class-photo/studio/V2Shots.lua`), scaled to the room's pace. Turn the body to face what the hand touches: an arm out sideways looks like flying
(zaiyh, 2026-12-27). No bobbing or swaying to raise a movement number.
**Big walk and run:** `Moves.lua` kinds `walk`, `jog`, `run`. `gait.lua` is the older one, for videos already using it. Straight limbs, big swings, a bounce per step, pitch forward. Match ground speed
to steps so feet grip. Give it a manner: hurry, sneak, dread. End the walk before the turn starts. Lens travels beside, or stands still
while people come to it (R21, R22).
**Dialogue:** profiles or three-quarters, turned to each other. The listener acts too. Give each a posture: crossed arms, lean in, turn away.
**Sitting:** something must happen (R25: ignored by a ghost).
**Crowd:** 5-6 people near the lens doing things, dark shapes behind, never in step.
**Fights:** wide wind-up behind the shoulder, sweep, cut or burst on contact, victim already moving in the next shot. Both fighters in frame for the
clash. Impact frames: dark beat, white, then the result. Every sentence about the fight has its own beat. Feet cover ground.

**Feet and follow-through for acted poses in code** (zaiyh on Scaredy-Cat's first clip, 2026-12-31: "The movements look miles better"; the version before was sent back for "the character sliding around").
Tools: `plant`, `tread`, `flow`, `trail` in `projects/scaredy-cat/studio/acting.luau`; the study behind them: `projects/scaredy-cat/movement.md`.
- Shoes stand on footprints and the body moves over them (`plant`); a turn or a walk is made of steps (`tread`). Turning or leaning the whole body about its middle makes the shoes skate.
- Face changes 1-2 frames before the head, the head before the body; arms dip first, then arrive after the body, then keep drifting. No two parts start or stop on the same frame.
- One clear action per shot, something answers it. In a group, people react one after another, never together.
- A solid animal moves its paws only in a hop. Before recording, measure the slide: `studio/feet.py`, about .3 stud a shoe at most. 0.00 for everybody can also mean nobody is acting.
- After any edit to a scene file run `studio/poses.py` (about a minute): every shot built and posed at its first, middle and last frame. One broken shot stops the filming of all the others (2027-01-01).
- **`walk(r, x, z, yaw, t, v)` moves the body by itself.** Give it the START place only. s15 gave it a start that also moved, so she ran at double speed and snapped back 4 studs; the slide test hardly saw it because a tilted leg lifts the middle of the sole. Look at stills half a second apart too.
- **A swinging shoe leaves and lands with no speed of its own, in the world, not beside the body.** A stamp: the leg goes up in its socket first, then swings. Somebody who falls back sits down behind planted heels: move the body back as far as the legs come forward.
- **A hand that puts something somewhere is on the lens side**, and the thing stays in the hand until it is let go (`hold`). If a post hides it from two sides, change the arm, not only the camera (s35).
- `take.py s33:.9` is .9 SECONDS into the shot, not nine tenths of it.
- **A run is `sprint(r, x, z, yaw, v, t, y, lean, phase)`** (`acting.luau`; x, z = the START place), not the library's `R.run` under a moving body: that one skated up to 1.6 studs in a single frame (five night runs, the bus run, the carry on the bridge; found with `feet.py` 2027-01-01). Each shoe lands, grips while the body passes over it, pushes off, and both are in the air between steps; measured slide .00-.03. `kicks(colour)` throws up grit at each landing. A stop is a planted heel, a lean back over it, then the other shoe steps up beside it (s70), never a glide.
- Somebody carried, or riding a bus roof, always shows a slide in `feet.py`: that is the ride, not skating.

## Big creatures
Read frame by frame from the three monster Shorts zaiyh sent ("figure out how to make the monster move quickly", 2027-01-01). Zaiyh has not judged our version yet.
1. **Stiff pieces, never bending skin.** Head, jaw, lids, neck, arms, fingers turn at their joints. Nothing squashes.
2. **The strike is 0.2 to 0.35 s**, three or four drawn frames with real blur. Before it a short pull back the other way (about 0.3 s). After it a small overshoot, then almost still for about a second. The stillness is what makes the strike feel fast.
3. **Jaw: slow open, instant shut.** It opens over about a second in pulses, each a little wider, and shuts in 0.1 to 0.2 s. When he talks, the whole head lifts a little with each opening.
4. **While he holds, one small thing lives:** a blink (0.15 s, every second or two), breath, a slow head tilt, drool, a bubble, splinters.
5. **The world takes the hit:** chips fly, the lens shakes and dies in 0.3 s, the person jolts back on the same frame.
6. Show part of him, with a small person beside him for size.
Code: `projects/f-class/studio/Troll.luau` (joints, lids, `key` and `ring` for timing), worked example `troll_move.luau`, filmed by `troll_move.py`.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R21 | one arm across a shoulder tells the relationship; legs swing about 45 degrees |
| Works | R22 | the walkers make the push-in; one worried, one set |
| Works | R17 | still first, tears second |
| Works, ours | One More Second run | "Great. It looks awesome." |
| Works, ours | R47 | begins in the middle of the run |
| Failed | R53 | lineup posed for the lens; no eye line, no contact |
| Failed | R52 | a wave with nothing at the end of it |
| Failed | Back Row and The Well | most shots had nobody moving; zooms hid it from the numbers |

## Limits
R6 has six stiff blocks: no elbows, wrists or fingers, and two people hugging hide each other's faces. Tell it with the whole body or change the
action. Pose with `Motor6D.C0`, never `Transform`. Every pose is a pure function of time. Studio's own animation generator makes R15 only.
Old library actions other than Moves and gait are unproven and tied to their scene: lift, retime, sample.

## When it goes wrong
Stiff: add the opposing move and the settle. Sliding: fix speed against steps. Weightless: drop the body on contact. Robotic: offset the parts.
Two tries at one pose: choose a different action for the same story point.

## Done when
Eight frames in a row show eight different, connected poses; the shape reads in black; feet grip; the reaction is visible; the story point is clear
with no sound.
**Tools:** `library/actions/`, `scripts/roblox/review_sheet.py`, `overlap_check.py`, `workflow/engine.md`.
