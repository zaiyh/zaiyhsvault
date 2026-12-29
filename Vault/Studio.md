---
title: Studio
tags:
  - index
---

# Studio

How a video gets made. Back to [[00 Start Here|Start Here]].

## Workflow
- [[workflow/MASTER|Master]]: the loop, stages 0-11, three approvals. One file per stage in `workflow/stages/`.
- **[[library/scene-match/README|Scene match]]: the norm for animating, building and lighting** ([[.claude/skills/scene-match/SKILL|skill]], [[lab/reports/scene-match-test-2026-12-28|the test]]).
- **[[library/actions/index|Moves]]: the norm for walking, running, stopping, standing and talking** (`library/actions/Moves.lua`).
- Skills in `.claude/skills/`: scene-match, story-craft, art-direction, set-building, materials, lighting, characters, animation, physical-contact, camera,
  vfx, edit-and-sound, artistic-review.
- [[workflow/decisions|What zaiyh decided]], [[workflow/mistakes|Mistakes]], [[workflow/rejections|Rejections]], [[workflow/learning|How we learn]],
  [[workflow/proof|What is proven]], [[workflow/send|Send check]]

## Reference
- [[library/references/index|Reference index]]: 60 tagged moments, good and failed.
- [[workflow/numbers|Old Souls in numbers]], [[workflow/engine|Engine facts]], [[workflow/recording|Recorder settings]]
- The old workflow: [[archive/v1/README|archive]]. History only.

## Code
- `scripts/roblox/`: recording, checks (look, tune, overlap, shot mix, video), solver, faces.
- `src/remotion/`: puts the final video together (frames + captions + audio).
- `scripts/blender/props/` builds library props; `scripts/blender/mixamo_to_r6.py` converts Mixamo clips.
- For code questions, ask Graphify (repo zaiyh/zaiyhsvault) before opening big files.

## Sound
- `sfx/`: sound effects (credits in `sfx/credits.json`)
- `short Roblox story soundboard/`: background tracks, one per video
- Voice and narration audio stay out of the repo (see `.gitignore`).

## Reviews
- Scores: `lab/scores.csv` (also in [[Vault/Videos|Videos]]); reports in `lab/reports/`

## Branding
- [[assets/branding/youtube-banner/README|YouTube banner]]: the approved channel banner and its source files.
