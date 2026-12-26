# zaiyhsvault: the blocky story-video studio (RI Studios)

This repo IS the studio: engine (`src/`), scripts (`scripts/`), every video (`projects/<name>/`), lessons (`lab/`),
sound library (`sfx/`, plus "short Roblox story soundboard" for background tracks).

## Obsidian vault
This repo is also an Obsidian vault (zaiyh, 2026-12-11). Start every task with `00 Start Here.md`, then follow only
the links the task needs. Hub notes live in `Vault/` (Videos, Studio, Characters) and link to the real files rather than
copying them. After each video: update its row in `Vault/Videos.md` and "Right now" in `00 Start Here.md`.

## Making a game (Fortnite / Unreal Engine)
Game design is its own category (zaiyh, 2026-12-16), not Roblox Studio animation. Start at `Vault/Game Design.md`; files
live in `game-design/`. The video pipeline below (MASTER-PROMPT, stages, gates, "only engine") does not apply to games.

## Making a video (current pipeline: Roblox Studio, Old Souls style)
- **zaiyh's directive is the main workflow (2026-12-26):** `lab/MASTER-PROMPT.md` section 1; his full text is `lab/DIRECTIVE.md`. He should
  never be the one who finds an obvious mistake: look at real frames at full size and as movement, let the independent reviewer judge,
  fix, then show him. His approvals stay as they are. For games: `game-design/STANDARDS.md`.
- **`lab/MASTER-PROMPT.md` is the rulebook and the map.** Each stage has one short file in `lab/stages/`; read the
  stage file before doing that stage, and `lab/stages/send-check.md` before sending anything. Where any other file
  disagrees (the skill, TEMPLATE.md, lessons.md), MASTER-PROMPT and the stage files win.
- Progress lives in `projects/<video>/gates.json`. A hook prints it at session start and after compaction.
- Resuming a video: read `projects/<name>/notes.md` (decisions so far) and only the files the next stage needs.
- `lab/lessons.md` is history; `lab/recurring-mistakes.md` is the short list to use. Add new rejections at the top of lessons.md AND
  into the stage file and the recurring-mistakes row they belong to.
- Reference when a stage needs it: `lab/old-souls-study.md`, `lab/roblox-studio-know-how.md` (rendering, animation,
  faces, light, camera maths, kits, traps).
- The "blocky-3d-story-video" skill may still load in a chat (installed from a .skill file): it is RETIRED. Never
  follow it; MASTER-PROMPT and lab/stages/ win. Scripts run with `.venv\Scripts\python.exe`.
- Roblox Studio is the only engine (zaiyh, 2026-12-14). The Three.js engine, the old story-video skill, TEMPLATE.md and
  the old-engine projects were deleted that day (they're in git history before that commit). What stays outside
  `scripts/roblox/`: Remotion (`src/remotion`, only the BlenderFinal composition: frames + captions + audio),
  `scripts/blender/props/` (builds library props) and `scripts/blender/mixamo_to_r6.py` (converts Mixamo clips).
- Finished videos: Star Gap is in progress; The Well v1 was scrapped; Sky Drill (2026-12-12), Royals (2026-12-11) and
  Liars Blue (2026-12-09) are approved.
- Fights and action beats: follow `skills/fight-scenes-animations-vfx/SKILL.md` ("Fight scenes / animations with VFX").
- Past results: `lab/scores.csv`, `lab/reports/`.
- Engine questions: use Graphify (repo zaiyh/zaiyhsvault) for definitions, callers and impact before opening big files.

## Rules from zaiyh
- Every change to a script, rule, lesson or note is committed and pushed here AND saved in Graphify with `remember`.
- Save work to this vault, not elsewhere on the PC; sound files must not fill the PC's storage.
- Render on the PC only, never online (zaiyh, 2026-12-09; replaces "render online first").
- Keep usage low (see "Keeping usage low" in the skill): quiet logs to `out/logs/`, few and half-size images.
