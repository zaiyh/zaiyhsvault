# zaiyhsvault: the blocky story-video studio (RI Studios)

This repo IS the studio: engine (`src/`), scripts (`scripts/`), every video (`projects/<name>/`), lessons (`lab/`),
sound library (`sfx/`, plus "short Roblox story soundboard" for background tracks).

## Making a video
- The pipeline is the skill in `skills/blocky-3d-story-video/SKILL.md`. Read it when the user says "next video",
  "continue from stage N", or asks for titles, a script, a storyboard, a render or a quality check. Follow its gates.
  Its references are in `skills/blocky-3d-story-video/references/`.
- Always read `lab/lessons.md` first (it overrides the skill where they differ), then `lab/TEMPLATE.md`.
- Resuming a video: read `projects/<name>/notes.md` (decisions so far) and only the files the next stage needs.
  Current video: none (next: new titles). Previous: `projects/sunrise` ("The Kids Sing The Sun Up"), done: rendered on the PC
  (out/sunrise_v5.mp4), final 59.1 (lab/reports/sunrise.md); zaiyh called it finished 2026-12-08. Before that: `projects/gnomes`
  (final 69.0, lab/reports/gnomes.md).
- Past results: `lab/scores.csv`, `lab/reports/`.
- Engine questions: use Graphify (repo zaiyh/zaiyhsvault) for definitions, callers and impact before opening big files.

## Rules from zaiyh
- Every change to a script, rule, lesson or note is committed and pushed here AND saved in Graphify with `remember`.
- Save work to this vault, not elsewhere on the PC; sound files must not fill the PC's storage.
- Render online first; render on the PC only if online is too slow.
- Keep usage low (see "Keeping usage low" in the skill): quiet logs to `out/logs/`, few and half-size images.
