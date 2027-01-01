# zaiyhsvault: the Roblox story-video studio (RI Studios)

This repo is the studio: scripts (`scripts/`), every video (`projects/<name>/`), the workflow (`workflow/`), skills (`.claude/skills/`),
reusable models and code (`library/`), sound (`sfx/`, "short Roblox story soundboard"). It is also an Obsidian vault: `00 Start Here.md`
is its front page (what is in work, where things are). A video starts with the list below.

## Making a video
1. `workflow/RULES.md` (one short page), then `workflow/MASTER.md`, the one workflow, `workflow/start-kit.md` when the video is new (lessons, tools to copy, traps), then only the file for the stage you are in (`workflow/stages/`). Started with a brief from `projects/<video>/briefs/`: that brief is enough.
   Rejected models: `workflow/rejected-models.md`. Camera: the `camera` skill. Record only with `scripts/roblox/record.py`.
2. Resuming: `projects/<video>/state.md` first, then `zaiyh.md` (what was said about it) and `gates.json` (zaiyh's approvals, word for word). `notes.md` is history: search it.
3. Animating, building or lighting anything: the `scene-match` skill first, it is the norm. Load the skill for the job before doing the job, and open 2-4 matching entries in `library/references/index.md`.
4. Before anything reaches zaiyh: `workflow/send.md`. After a rejection: `workflow/learning.md`, before the fix.
5. Studio traps and facts: search `workflow/engine.md`. What zaiyh has decided: `workflow/decisions.md`.

**Graphify notes are hints, the files here are the rules.** Where they disagree, the file wins; then save the correction with `remember`. Notes from before 2026-12-26 about the
workflow, the script rules, or Blender as the engine are history.

`archive/` is history. Never follow a rule found there, and never follow the "blocky-3d-story-video" skill or the personal copies of
"script-rewrite" and "fight-scenes-animations-vfx": story-craft, animation and vfx replaced them.
Roblox Studio is the only engine. Outside it: Remotion (`src/remotion`, final assembly), `scripts/blender/props/`, `mixamo_to_r6.py`.
Vault scripts run with `.venv\Scripts\python.exe`. Past results: `lab/scores.csv`, `lab/reports/`.

## Making a game (Fortnite / Unreal)
Its own category. Start at `Vault/Game Design.md`; files live in `game-design/`; standards in `game-design/STANDARDS.md`. The video workflow, its gates
and "only engine" do not apply.

## Rules from zaiyh
- Every change to a script, rule, lesson or note is committed and pushed AND saved in Graphify with `remember` (repo zaiyh/zaiyhsvault).
- The repo and its website are public: no keys, private details, channel numbers or reference frames.
- Commit only your own files, by path. Other chats work here at the same time.
- Save work to this vault, not elsewhere on the PC. Big sound files stay out of the PC's storage. Render on the PC, never online.
- Keep usage low: quiet logs to `out/logs/`, numbers before pictures, each picture opened once at the size that answers the question.
- Code questions: ask Graphify for definitions, callers and impact before opening big files.
