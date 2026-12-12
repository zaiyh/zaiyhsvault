---
title: Studio
tags:
  - index
---

# Studio

How a video gets made. Back to [[00 Start Here|Start Here]].

## Pipeline
- [[skills/blocky-3d-story-video/SKILL|Story video skill]]: the staged pipeline (titles, script, voice, cast, storyboard, render, review)
- [[lab/TEMPLATE|Video template]]
- [[skills/fight-scenes-animations-vfx/SKILL|Fight scenes and VFX]]

## Style rules
- [[lab/MASTER-PROMPT|Master prompt]]: paste it to start every new video (how zaiyh wants videos made, plus the send check)
- [[lab/lessons|Lessons]]: overrides the skill where they differ
- [[lab/story-old-souls|Story rules]] (from the Old Souls reference): read before writing a script
- [[lab/world-old-souls|World rules]]: read before sets and the storyboard
- [[lab/camera-old-souls|Camera rules]]
- [[lab/pacing|Pacing]] and [[lab/cine-kit|Cine kit]]
- [[skills/blocky-3d-story-video/references/voice|Voice]]: narration should match the Old Souls narrator's pitch, voice and speed
- Edits: high energy. More zoom-ins and shakes (especially in the first 2–3 seconds), quick zooms, lots of pops and sound effects.
- The "Fahhh" sound is for when something goes wrong for the hero or villain, with a surprised or scared face.
- Locations must not look the same from video to video. A reused set needs big changes.

## Engine
- Blender (main): `scripts/blender/` (storyboard.py, render_video.py, `world/` sets, R6 cast in `world/r6.py`)
- Three.js (old): `src/`. Use it only when zaiyh asks.
- [[docs/animations|Animations list]]
- For code questions, ask Graphify (repo zaiyh/zaiyhsvault) before opening big files.

## Sound
- `sfx/`: sound effects (credits in `sfx/credits.json`)
- `short Roblox story soundboard/`: background tracks, one per video
- Voice and narration audio stay out of the repo (see `.gitignore`).

## Reviews
- Scores: `lab/scores.csv` (also in [[Vault/Videos|Videos]]); reports in `lab/reports/`
- [[skills/blocky-3d-story-video/references/qa-and-learning|QA and learning loop]]: remind zaiyh when a final score reaches 85
