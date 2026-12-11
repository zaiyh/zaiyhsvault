# Model library (reused across every video)

Every model built for a video lives here so the next video can reuse it (zaiyh, 2026-12-11: build once, recycle sets,
houses, walls and windows across videos). One folder per model: the .glb, its texture, a preview, and the Blender script
that makes it under scripts/blender/props/. Rebuild: `blender -b -P scripts/blender/props/<name>.py -- library/props/<name>`.
Into Studio: File > Import the .glb, tick Anchored. Record the Roblox asset ids below so a video can insert them without re-importing.

| Model | Kind | Size (studs) | Mesh id | Texture id | Script |
|---|---|---|---|---|---|
| wheelbarrow | prop | 3.1 x 3.3 x 6.0 | 139244810062665 | 115116553598527 | scripts/blender/props/wheelbarrow.py |
