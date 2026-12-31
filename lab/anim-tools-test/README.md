# One acted beat, three ways to animate it (2026-12-30)

The brother ties the cape on his frozen sister: 3 seconds, same set, light, cape, faces, camera and beat times. Only his body differs: our code, Moon Animator 2
through moon-animator-mcp 0.1.4, and animation-mcp 0.4.0. A fourth take is the Moon body with a camera keyed in Moon.
**Verdict: waiting for zaiyh, who picks blind.** Not a scene of the video.

## Measured (hands holding the knot, frames 31-52; feet over the whole take)
| | Hand to knot | Near foot slides | Feet on the floor |
|---|---|---|---|
| Our code | 0.12-0.27 studs | 0.38 studs | yes |
| Moon | 0.09-0.20 | 0.11 | yes, after I worked out the drop |
| animation-mcp | 0.06-0.25 | 0.00 | yes, by itself |

The hand rows leave out the tugs, where the hands pull away on purpose. Numbers say nothing about which one acts better.

## What each tool needs
- **moon-animator-mcp:** Studio 0.751 refuses `127.0.0.1`; the plugin's address must say `localhost`, then reopen the place. The rig's PrimaryPart must be
  HumanoidRootPart or Moon sees no joints. Joints are named `Torso.Right Arm`. On our rigs: arm Z + = forward (left arm: Z -), arm X + = inward, torso and head X + = forward.
- **Reading Moon back:** it writes the whole motion into the joint's `C1`. Measure against the resting C0 and C1, never the current ones (`bake.py`). This cost most of the time.
- Moon's window is in the picture while recording: hide its ScreenGui in CoreGui first. Rebuilding the stage deletes the actors Moon points at: re-add them.
- **animation-mcp:** `q` and `p` in its export are already in the joint's own axes; only scale `p` by the character's size. Plants feet and slides shoulders by itself.
- An R6 arm at head height: slide the shoulder about .35 forward and .1 inward so the arm passes in front of the fringe.
