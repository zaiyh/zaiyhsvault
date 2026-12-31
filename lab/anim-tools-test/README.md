# One acted beat, three ways to animate it (2026-12-30)

The brother ties the cape on his frozen sister: 3 seconds, same set, light, cape, faces, camera and beat times. Only his body differs: our code, Moon Animator 2
through moon-animator-mcp 0.1.4, and animation-mcp 0.4.0. A fourth take is the Moon body with a camera keyed in Moon.
**Verdict: zaiyh asked me to pick (2026-12-30): Moon, on trial for big acting moments; cameras stay in code.** Not a scene of the video.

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

## Camera: Moon or code? (2026-12-31, zaiyh: "settle it")
Three moves (arc, wide glide, close + jolt + pull back), same acting, code left and Moon right. Files: `cam.luau`, `moon_cam.py`, `CamShots.lua`, `cam_cut.py`.
- **Same ceiling, measured:** the code camera keyed into Moon on all 270 frames came back within 0.000 studs, 0.04 degrees (rounding) and the same lens. Moon's own camera already plays in our recorder.
- **With a few keys** (4, 2 and 5): arc off by 0.08 studs at most, glide by 0.38 degrees, story move by 1.9 studs. There Moon's preset easing made the pull back jerkier (sharpest change of speed 0.313 against 0.167).
- **So:** cameras stay in code. Moon is for a shot zaiyh wants to drag by hand. The look comes from which move is chosen, not from the tool.
- All six takes move (0 of 6 still), but the middle speed is 7.7% of the frame a second; Gneef's is 14.7. The next cameras must travel more.
- Not tested: a person keying by hand in Moon.
