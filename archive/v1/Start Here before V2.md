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
> - **Roblox Studio is the only engine for videos** (zaiyh, 2026-12-14). Games are separate: see [[Vault/Game Design|Game Design]]. Three.js and the Blender video renderer are deleted.

## Where things are
- [[Vault/Videos|Videos]]: every video, its status and score, and links to its notes
- [[Vault/Studio|Studio]]: pipeline, style rules, engine and sound
- [[Vault/Characters|Characters]]: casts and the Roblox wardrobe
- [[Vault/Game Design|Game Design]]: playable games in Fortnite / Unreal Engine (UEFN), separate from the videos
- [[lab/lessons|Lessons]]: history of past mistakes. The rules now live in [[lab/MASTER-PROMPT|MASTER-PROMPT]] and `lab/stages/`, which win.

## Right now
- **Raffle is ready for Studio (2026-12-26):** everything that needs no Studio is done and tested; the order of work for when Studio is free is at the end of [[projects/raffle/notes|its notes]]. Three spare ~35 s scripts: [[lab/story/ideas-2026-12-26|ideas]].
- **Candles (2026-12-26, `projects/candles`):** **story approved 2026-12-26**; voice, props, cake test and first sound mix done; waits for Roblox Studio (sets, look, V1). [[projects/candles/notes|Notes]].
- **How videos are made from now on (2026-12-26):** zaiyh's directive is the main workflow (`lab/MASTER-PROMPT.md` section 1) and he approves **three times** per new video: story (script + shot plan together), look (V1 clip + a still of every set and main character), finished video. The reviewer and the checks cover the rest. Videos already started keep their five approvals.
- **Batch of three ~35 s videos started (2026-12-25): `projects/raffle`, `projects/blue-door`, `projects/class-photo`.** zaiyh picked them from five pitches and wants them taken to approved shot plans on paper while Studio is busy. Raffle and Class Photo: `script_yes` given, voice take 1 timed and checked, shot plans on paper sent for `plan_yes` (`shots.md`, `sets.md`, `cast.md` and a phone page "<Name> shot plan.html" in each folder; nothing is built in Studio). Blue Door: zaiyh wants the script changed and has not yet said how; do not rework it without his note. **Both plans approved 2026-12-26 (`plan_yes`): Class Photo is built on zaiyh's other PC, Raffle on this one once Studio is free.** Two PCs, two videos, each in its own Roblox place, never the same one. Voices are in `audio/<video>/narration.wav`. Read each project's `notes.md` first.
- **Retention study (2026-12-24), proposals waiting for zaiyh:** [[lab/reports/shorts-swipe-study-2026-12-24|why our Shorts stall]]. Not rules until he says yes.
- **Finished (2026-12-25): "Never Let Your Streetlight Go Out" (`projects/streetlight`)**, V3 approved by zaiyh ("Yes, it's final"). Upload file: `renders/streetlight/Streetlight V3 final.mp4`. Thumbnail: A, the boy (same folder). Before posting: zaiyh confirms the right to use its two songs. Next video: read the 2026-12-25 Streetlight lessons at the top of [[lab/lessons|Lessons]] (no build-up sounds, soft openings, what cost the time).
- **Finished (2026-12-24): "One More Second" (`projects/one-more-second`)**, shipped as it is on zaiyh's call ("This is the final. This video's done."), 83.2 s, two songs + rewind sound, no captions. It failed shot mix (0 wides), video_check (30 jumps) and look_check; gates after `v1_yes` were never passed; 42 h against a 4 h budget. Before the next video read [[lab/reports/one-more-second-vs-old-souls|the comparison with Old Souls]] and, at the top of `lab/lessons.md` (2026-12-24), "How to make the next video better" (17 points in working order) and the 17 lessons on what went wrong. Upload file: `renders/one-more-second/One More Second - FINAL, sad song audible on phones 2026-12-24.mp4` (or "with music, full quality", zaiyh picks by ear).
- **Finished (2026-12-19): "Never Catch The Princess" (`projects/shield-summon`)**, V3 approved by zaiyh ("Nope this is final"). Next video: more acting motion in held shots (0.61x OS), so camera zooms are not needed to pass motion; check coplanar walls before recording.
- **Game in progress (2026-12-18): Monster Lab steal tycoon for Fortnite.** Start with [[game-design/steal-tycoon/HANDOFF|its handoff]] and [[game-design/steal-tycoon/LESSONS|lessons]]. Beast train is paused ([[game-design/beast-game/HANDOFF|its handoff]]).
- **Finished (2026-12-15): "Never Sit By The Window" (`projects/back-row`)**, V3 approved by zaiyh ("If it's a long fix then I will just approve it"). Next video: give every cast member 3D shoes and detailed clothes (lessons.md 2026-12-15).
- **Starting a new video:** zaiyh sends a rough story idea, the length, references, music and musts in one message; I write the script and title; follow [[lab/MASTER-PROMPT|the master prompt]].
- **Finished (2026-12-14): "Stars Fall On The Rich" (`projects/star-gap`)**, V3b uploaded to YouTube. zaiyh: "I approve gap. Do not re-record it."
- **Prep done (2026-12-13):** [[lab/prep-done|prep-done]]: Old Souls camera kit (library/camera/OSCam.lua), 19 R6 actions (library/actions), frozen recorder look 11/14 vs his 1080p videos (reference videos/os-ghost, os-hexed, os-skins), his-style faces, set recipe.
- Scrapped 2026-12-13: The Well Is Never Wrong (`well`). Its faults and fixes are the table in lab/stages/well-v1-dont.md.
- Finished: [[Vault/Videos#Nobody Goes Above Ground|Nobody Goes Above Ground]] (sky-drill): approved by zaiyh 2026-12-12 as v4b (out/Sky Drill v4b.mp4, new phone mix); v4 rendered 2026-12-12 (out/Sky Drill v4.mp4: king seated properly, Anti-Spiral glides in with drill-spinning spiral eyes and the painted space backdrop, stereo mix like Old Souls, music bed 5 dB under the voice: motion blur + smoothing via scripts/roblox/post_frames.py, new opening, corded drill, robots on clear ground, heroes standing on the head, Welcome To My Mind from 76.7 s). Next: build the QA reviewer agent at the start of the next video. Start with [[projects/sky-drill/HANDOFF|its handoff]].
- Test ready: [[Vault/Roblox Studio Test|Roblox Studio Test]], building a city with Claude + the Roblox Studio MCP.
- Last finished: Don't Outshine The Royals (royals), approved 2026-12-11.

## How this vault is kept
- Website: https://zaiyh.github.io/zaiyhsvault/ (Quartz). It rebuilds by itself on every push to main ([[site/README|how it works]]).
- Hub notes live in `Vault/`. Facts live in one place only: the hubs link to `lab/`, `projects/` and `skills/` instead of copying them.
- After each video: update its row in [[Vault/Videos|Videos]], add lessons to [[lab/lessons|Lessons]], and update "Right now" above.
