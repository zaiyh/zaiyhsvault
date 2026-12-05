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

## Changes
- 2026-12-05 (pirate): `walk` rebuilt as a fluid cycle: eased passing poses, arms lagging the legs, a dip on each foot contact,
  head bob and sway. `reel.ts` fades the walk in and out with the actor's speed along its path, so starts and stops ease.
  Before/after test: `projects/pirate/refs/walk_old_vs_new.jpg` (frames; the clip itself was sent in the thread, MP4s are not stored).
- 2026-12-05 (pirate): camera `sway` {ampDeg, period, phase}: the ship's slow roll under a shot.
