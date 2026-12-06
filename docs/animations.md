# Animations in the vault
Every body animation (clip) the engine has, in `src/engine/anim/clips.ts`. Use them in a shot as `"clips": [{"clip": name, "word": i}]`.

## Clips
- `rest`
- `shrugOut`
- `wave`
- `handUpQuick`
- `pointUp`
- `slipFall`
- `armsUp`
- `castForward`
- `castUpBoth`
- `reachForward`
- `presentPlate`
- `cheerLoop`
- `walk`
- `runLeaning`
- `sit`
- `sitLap`
- `standUp`
- `patHead`
- `sitFloor`
- `cower`
- `peek`
- `tugForward`
- `hug`
- `headShake`
- `pushUp`
- `lieBack`
- `karateKick`
- `holdHandL`
- `holdHandR`
- `watchStill`
- `wag`
- `bark`
- `holdUmbrella`
- `holdTiny`
- `hangOn`
- `hangBoth`
- `pullDown`
- `braceWind`
- `noHands`
- `handOver`
- `crawl`
- `diveCatch`
- `pointSide`
- `cry`
- `samba` (mocap, 5 s, plays once: a full-body samba with hip sway, arm swings and bounce)

## Mocap clips
Motion capture from a Mixamo-rigged file, converted by `scripts/mocap_retarget.py` (Blender as a prep tool; renders stay in Three.js):
`pip install bpy`, then `python3 -I scripts/mocap_retarget.py <file.glb|.fbx> <action> data/mocap/<name>.json [startSec] [lengthSec]`,
then register it at the bottom of `clips.ts` like `samba`. Mixamo downloads need a free Adobe login, so the user downloads them.
The blocky rig keeps the whole-arm and whole-leg directions, head turn and nod, torso lean and bounce; elbows, knees, spine twist
and body turning are dropped. Arms use the `L/R.armZ` channel (raw sideways angle) instead of `shoulderRoll`, which flips sign at pitch 90.

## Changes
- 2026-12-06: mocap clips. `scripts/mocap_retarget.py`, `data/mocap/samba.json` (Mixamo samba from the three.js example
  model Michelle.glb, seconds 1-6), clip `samba`, and `Avatar.setPose` reads `L/R.armZ` when a clip has it.
  Tested on Blaze (final-circle) next to `chickenDance`; the test MP4 was sent in the thread.
- 2026-12-05 (pirate): `walk` rebuilt as a fluid cycle: eased passing poses, arms lagging the legs, a dip on each foot contact,
  head bob and sway. `reel.ts` fades the walk in and out with the actor's speed along its path, so starts and stops ease.
  Before/after test: `projects/pirate/refs/walk_old_vs_new.jpg` (frames; the clip itself was sent in the thread, MP4s are not stored).
- 2026-12-05 (pirate): camera `sway` {ampDeg, period, phase}: the ship's slow roll under a shot.
