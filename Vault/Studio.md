---
title: Studio
tags:
  - index
---

# Studio

How a video gets made. Back to [[00 Start Here|Start Here]].

## Pipeline (Roblox Studio, Old Souls style)
- [[lab/MASTER-PROMPT|Master prompt]]: the map. Paste it to start every new video.
- [[lab/DIRECTIVE|zaiyh's directive]] (the main workflow, his words), [[lab/professional-standards|Professional standards]],
  [[lab/recurring-mistakes|Recurring mistakes]]
- `lab/stages/`: one short file per stage, each ending in its checklist, plus [[lab/stages/send-check|Send check]],
  [[lab/stages/old-souls-numbers|Old Souls in numbers]] and [[lab/stages/well-v1-dont|The Well: what not to do]].
- Progress per video: `projects/<video>/gates.json` (hooks read it).
- [[skills/fight-scenes-animations-vfx/SKILL|Fight scenes and VFX]]

## Reference
- [[lab/story/story-rules|Story rules]], [[lab/story/script-rules|Script rules]], [[lab/story/titles-and-scripts|Titles and scripts]]
- [[lab/old-souls-study|Old Souls study]], [[lab/story-old-souls|Story]], [[lab/world-old-souls|World]], [[lab/camera-old-souls|Camera]]
- [[lab/roblox-studio-know-how|Roblox Studio know-how]]: rendering, animation, faces, light, camera maths, kits, traps
- [[lab/lighting-reference|Lighting reference]]: the approved light (STRONG ON CHARACTER), all numbers, NVIDIA DSR steps, recorder/encode settings
- [[lab/lessons|Lessons]]: history; its rules now live in the stage files
- The "Fahhh" sound is for when something goes wrong for the hero or villain, with a surprised or scared face.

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
