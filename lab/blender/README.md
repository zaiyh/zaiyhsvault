# Blender look test (2026-12-06)

Render gotcha in the cloud workspace: Remotion `--concurrency=2` with the system Chrome scrambled half the frames; `--concurrency=1` is clean.

Question: would rendering the shorts in Blender instead of Three.js raise quality?

- `blaze_test.py` builds Blaze (final-circle, shot 7) from bevelled boxes in a forest with the purple storm, then renders it.
  Run: `pip install bpy` then `python3 lab/blender/blaze_test.py out.png cycles 32`
- `blender_vs_threejs.jpg` — current engine frame (left) vs the Blender test (right).

Findings on the cloud workspace (2 CPUs, no GPU):
- Blender installs with `pip install bpy` (5.3.0) in about a minute.
- Eevee (the fast renderer) does not run here: no display/GPU (EGL error).
- Cycles works: about 30 s per 720x960 frame at 32 samples with denoising.
  A 65 s short is ~1,970 frames, so about 16-17 hours per video on this machine.
- Look: softer shadows, bevelled edges and bounce light. The characters/sets are still
  hand-built boxes, so faces, outfits and textures from the Three.js engine would have to be ported.

Outcome: the look stayed on Three.js. Blender is kept as a prep tool for motion capture: see `docs/animations.md` (Mocap clips).
