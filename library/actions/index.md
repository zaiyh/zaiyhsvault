# R6 action library (R6Actions)

**Running: `Run.lua`** (2026-12-29, zaiyh: "This is nice"), timed on Gneef's run. Walk, stop, turn, stand, talk: `Moves.lua`.

Built in the prep chat (2026-12-13) so nobody stands idle (The Well v1: 80 of 123 shots static, people in A-pose).
File: `library/actions/R6Actions.lua` (ModuleScript source). Every action is a pure function of time:
`Act.play(rig, name, t, o)` poses the rig for second `t` of the action, so any frame renders alone. Then the driver
`solve()`s the rig as usual.

- Mixamo clips (ReplicatedStorage.MixamoR6, converted from FBX like the walk: `scripts/blender/mixamo_to_r6.py`,
  `scripts/roblox/r6_anims_to_rbxm.py`) are used where one fits. The others are key poses on the R6 joints, eased
  between keys and HELD at the end (Old Souls: posed and held, never noodling), on top of a Mixamo base clip so the body
  still breathes. New Mixamo downloads need zaiyh's Mixamo sign-in; drop the FBX in `assets/mixamo/_incoming/` and convert.
- Arm poses were tuned by measuring where the hand lands (torso space), not by eye: pointing ends 1.5 studs forward,
  hug hands meet behind the partner, cry puts both hands at the face, knock lands at door height.
- Fixed on the way: the left arm's "out" in Shots.lua `arm()` turns the wrong way (it mirrors twice). R6Actions uses
  the same sign on both arms, so poses are symmetric.

Setup once: `Act.setClip(function(r, clipName, t) R.clip(r, clipName, t) end)` (SetRigs' Mixamo player).

| action | source | what it does | the caller provides |
|---|---|---|---|
| `point` | keys + breathing_idle | right arm out to the target, body and head turn with it (0.3 s), held | face the rig at what it points at |
| `wave` | keys + breathing_idle | arm up beside the head, waves at 2.2 Hz | |
| `carry` | keys + walk_in_place (`walking = true`) or breathing_idle | both hands forward at the waist, slight lean back | a prop at `Act.handsCF(rig)` |
| `reach` | keys + breathing_idle | leans in 24 deg, arm up and forward to a shelf | the shelf/top within reach |
| `turnLook` | keys + breathing_idle (Mixamo `looking_around` for a longer search) | head 62 deg and body 24 deg round, held | |
| `shout` | Mixamo `yelling` + a lean | | the wide-mouth face (`mouth(r, 2)`) |
| `hug` | keys + breathing_idle | both arms round the other, lean in | a second rig facing it, torsos 1.5 x scale apart, also playing `hug` |
| `pull` | keys + walk_in_place | arm back holding the other's hand, lean forward, looks back | `pulled` 2.0 studs behind on the same line, both `walking = true` |
| `pulled` | keys + walk_in_place | arm forward to the puller's hand, leaning back, stumbling | as `pull` |
| `sitDown` | keys + breathing_idle | legs forward, lean, slides back onto the seat (0.7 s) | stand `o.back` x scale in front of the seat centre (clear of its edge), back to it; `o.seat` = seat top above the floor |
| `standUp` | keys + breathing_idle | the reverse (0.65 s) | as `sitDown` |
| `climb` | keys + breathing_idle | hands over hands, legs alternating, 1.1 Hz | a ladder: the rig 1.15 x scale off it, rising ~1.3 x scale per second |
| `kneel` | keys + breathing_idle | back knee down, front leg up, head bowed (0.45 s) | |
| `knock` | keys + breathing_idle | arm raised to door height, three knocks | a door 1.6 x scale ahead |
| `drop` | keys + breathing_idle | holds a prop at the waist, lets go at 0.4 s, hands fly open, looks down | the prop at `Act.handsCF` until 0.4 s, then let it fall (see kit_shots `meDrop`) |
| `startled` | Mixamo `surprised` + a hop back | | the scared face |
| `cry` | Mixamo `disappointed` + hands to the face, shoulders shaking | | the scared/sad face |
| `nod` | Mixamo `head_nod_yes` | | |
| `talk` | Mixamo `talking_general` | | the talking mouth |

Options: `o.walking` (the walk clip owns the legs), `o.ph` (clip phase, so extras never move in step), `o.seat`,
`o.back`. Flags set for the QA checks: climb/sit/kneel set `QA_Air`, walking sets `QA_Walk`.

## Tested (2026-12-13)

`library/test/action_shots.lua` -> `library/test/ActionTest.lua`: every action on a Well rig, 1.2 s each, framed by
`OSCam.push`; frame sheet `out/kit/act_sheet.jpg`; hand positions measured per action (point forward, hug hands
behind the partner, cry hands at the face). In the kit clip (`library/test/kit_shots.lua`) the actions run under the
camera kit with `overlap_check` clean (no limb through a body, chair, counter or wall).

## From One More Second (2026-12-24)
The approved Old Souls run/jog/walk (`gait.lua`), the rig helpers (`OMSRig.lua`) and an index of every animation that video made, with file and function: [[library/actions/one-more-second|one-more-second.md]].

## Moves.lua (2026-12-28): THE NORM for walk, run, stop, turn, stand, talk (zaiyh: "Yes, this is the new animations. I love them.")
Walk, run, stop, turn, stand, talk, listen, startled, wave from one score per person (how to: top of `Moves.lua`). Made after zaiyh, on Memory Shop: "some of the characters
just walk and they just stop". Cause: the body was slid with `lerp` while the leg swing faded. Now legs come from the distance covered, the last step is a real step, body, arms
and head sit on springs, and standing is an uneven stance that breathes and shifts weight. `gait.lua` stays for videos already using it. Not yet used in a finished video.
Test `moves-test/run.py`, 10 s, old against new: walker's planted feet slid 37.4 studs, now 4.7; biggest jerk between frames 3.12, now 0.23. The waist gap when startled was fixed after his yes.
Does not do: carrying, hugging, sitting, stairs, curved paths.
