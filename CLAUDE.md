# zaiyhsvault: the blocky story-video studio (RI Studios)

This repo IS the studio: engine (`src/`), scripts (`scripts/`), every video (`projects/<name>/`), lessons (`lab/`),
sound library (`sfx/`, plus "short Roblox story soundboard" for background tracks).

## Obsidian vault
This repo is also an Obsidian vault (zaiyh, 2026-12-11). Start every task with `00 Start Here.md`, then follow only
the links the task needs. Hub notes live in `Vault/` (Videos, Studio, Characters) and link to the real files rather than
copying them. After each video: update its row in `Vault/Videos.md` and "Right now" in `00 Start Here.md`.

## Making a video
- The pipeline is the skill in `skills/blocky-3d-story-video/SKILL.md`. Read it when the user says "next video",
  "continue from stage N", or asks for titles, a script, a storyboard, a render or a quality check. Follow its gates.
  Its references are in `skills/blocky-3d-story-video/references/`.
- Always read `lab/lessons.md` first (it overrides the skill where they differ), then `lab/TEMPLATE.md`.
- Resuming a video: read `projects/<name>/notes.md` (decisions so far) and only the files the next stage needs.
  Last video: `projects/liars-blue` ("Liars Turn Blue Here"), finished and approved by zaiyh 2026-12-09 (out/liars-blue_blender.mp4).
  Finished: `projects/sky-drill` ("Nobody Goes Above Ground"), approved by zaiyh 2026-12-12 (out/Sky Drill v4b.mp4).
  Finished: `projects/royals` ("Don't Outshine The Royals"), final approved by zaiyh 2026-12-11 (out/Royals full render v14.mp4).
- **New video: zaiyh pastes `lab/MASTER-PROMPT.md`.** Read it and run its SEND CHECK on everything you send.
- Roblox Studio videos (Old Souls style): `lab/old-souls-study.md`, then `lab/roblox-studio-know-how.md` (rendering, animation, faces, light, camera maths, kits, traps).
- Fights and action beats: follow `skills/fight-scenes-animations-vfx/SKILL.md` ("Fight scenes / animations with VFX").
- Past results: `lab/scores.csv`, `lab/reports/`.
- Engine questions: use Graphify (repo zaiyh/zaiyhsvault) for definitions, callers and impact before opening big files.

## Rules from zaiyh
- Every change to a script, rule, lesson or note is committed and pushed here AND saved in Graphify with `remember`.
- Save work to this vault, not elsewhere on the PC; sound files must not fill the PC's storage.
- Render on the PC only, never online (zaiyh, 2026-12-09; replaces "render online first").
- **Blender is the main engine** (zaiyh, 2026-12-09: "the new engine I made should be Blender", merged to main the same day).
  Blender renderer: `scripts/blender/` (storyboard.py, render_video.py, world/ sets and the R6 cast in world/r6.py).
  The Three.js engine (`src/`) is the old engine: use it only if zaiyh asks.
- Keep usage low (see "Keeping usage low" in the skill): quiet logs to `out/logs/`, few and half-size images.
