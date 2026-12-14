---
title: Start Here
tags:
  - index
aliases:
  - Index
  - Home
---

# Start Here

The front page of the studio vault. Claude reads this first at the start of a task, then follows only the links the task needs.

> [!important] Rules from zaiyh
> - Every change to a script, rule, lesson or note is committed and pushed to GitHub **and** saved in Graphify.
> - Save work to the vault, not elsewhere on the PC. Big sound files stay out of the PC's storage.
> - Render on the PC only, never online.
> - **Blender is the main engine.** Use the old Three.js engine only when zaiyh asks.

## Where things are
- [[Vault/Videos|Videos]]: every video, its status and score, and links to its notes
- [[Vault/Studio|Studio]]: pipeline, style rules, engine and sound
- [[Vault/Characters|Characters]]: casts and the Roblox wardrobe
- [[lab/lessons|Lessons]]: what to do differently. **Read before every stage.** It overrides the skill.

## Right now
- **Starting a new video: paste [[lab/MASTER-PROMPT|the master prompt]].**
- **In progress (2026-12-13, due 2026-12-14): "Stars Fall On The Rich" (`projects/star-gap`).** Script approved, shot list v1 in [[projects/star-gap/shots|shots]]; every set must pass tune_check + background checks on 6 stills before recording; zaiyh checks V1, V2, V3.
- **Prep done (2026-12-13):** [[lab/prep-done|prep-done]]: Old Souls camera kit (library/camera/OSCam.lua), 19 R6 actions (library/actions), frozen recorder look 11/14 vs his 1080p videos (reference videos/os-ghost, os-hexed, os-skins), his-style faces, set recipe.
- Scrapped 2026-12-13: The Well Is Never Wrong (`well`). Its faults and fixes are the WHAT NOT TO DO table in the master prompt.
- Finished: [[Vault/Videos#Nobody Goes Above Ground|Nobody Goes Above Ground]] (sky-drill): approved by zaiyh 2026-12-12 as v4b (out/Sky Drill v4b.mp4, new phone mix); v4 rendered 2026-12-12 (out/Sky Drill v4.mp4: king seated properly, Anti-Spiral glides in with drill-spinning spiral eyes and the painted space backdrop, stereo mix like Old Souls, music bed 5 dB under the voice: motion blur + smoothing via scripts/roblox/post_frames.py, new opening, corded drill, robots on clear ground, heroes standing on the head, Welcome To My Mind from 76.7 s). Next: build the QA reviewer agent at the start of the next video. Start with [[projects/sky-drill/HANDOFF|its handoff]].
- Test ready: [[Vault/Roblox Studio Test|Roblox Studio Test]], building a city with Claude + the Roblox Studio MCP.
- Last finished: Don't Outshine The Royals (royals), approved 2026-12-11.

## How this vault is kept
- Website: https://zaiyh.github.io/zaiyhsvault/ (Quartz). It rebuilds by itself on every push to main ([[site/README|how it works]]).
- Hub notes live in `Vault/`. Facts live in one place only: the hubs link to `lab/`, `projects/` and `skills/` instead of copying them.
- After each video: update its row in [[Vault/Videos|Videos]], add lessons to [[lab/lessons|Lessons]], and update "Right now" above.
