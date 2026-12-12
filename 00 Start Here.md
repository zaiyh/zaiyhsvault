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
- In progress: [[Vault/Videos#Nobody Goes Above Ground|Nobody Goes Above Ground]] (sky-drill): v2 rendered 2026-12-12 (out/Sky Drill v2.mp4), waiting for zaiyh's notes. Next: test a 0.1 s hold in studio_vrec.py for faster renders (promised to zaiyh); after Sky Drill, build the QA reviewer agent. Start with [[projects/sky-drill/HANDOFF|its handoff]].
- Test ready: [[Vault/Roblox Studio Test|Roblox Studio Test]], building a city with Claude + the Roblox Studio MCP.
- Last finished: Don't Outshine The Royals (royals), approved 2026-12-11.

## How this vault is kept
- Website: https://zaiyh.github.io/zaiyhsvault/ (Quartz). It rebuilds by itself on every push to main ([[site/README|how it works]]).
- Hub notes live in `Vault/`. Facts live in one place only: the hubs link to `lab/`, `projects/` and `skills/` instead of copying them.
- After each video: update its row in [[Vault/Videos|Videos]], add lessons to [[lab/lessons|Lessons]], and update "Right now" above.
