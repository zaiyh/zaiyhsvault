---
name: fight-scenes-animations-vfx
description: Fight scenes / animations with VFX for this studio's Blender engine - Roblox R6 characters that run, swing, clash and react like an anime duel, with cut-on-impact camera work, impact frames, slash crescents, sword lightning auras, glowing eyes and fight sounds, all rendered in code on the PC. Use whenever zaiyh wants a fight, duel, sword clash, chase-into-attack, power-up or any action beat animated or improved, sends a reference fight or VFX clip, or says the fighting looks stiff, too fast, too small or "just a regular Roblox swing", even inside a story video.
---

# Fight scenes / animations with VFX

> **2026-12-14: the Blender renderer this skill used (fight_test.py, scripts/blender/world, projects/royals) was deleted: Roblox Studio is the only engine.** The skill will be rebuilt for Studio. Until then, its rules on bodies, swings, camera, impacts and sound still apply, but its commands and file paths don't. Build fights in Studio (lab/stages/4-cast-animation.md) and tell zaiyh the skill is pending its Studio rebuild.

The worked example is `scripts/blender/fight_test.py` (the royals duel, `projects/royals/notes.md`, "Blender fight test").
Start every fight by copying its structure: shots in a list, per-shot pose keys, camera keys, impacts, effects, sounds.
Render on the PC only:
```
& "C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64\blender.exe" -b -P scripts/blender/fight_test.py -- out/fight_test 100 *> out/logs/fight_test.log
```
Check the log for `Traceback`/`SyntaxError` (Blender exits 0 even on a SyntaxError) and for `fight_test: wrote`.
A full render takes about 3-4 minutes; run it in the background and give zaiyh an ETA every time.

## 1. Read the references first
zaiyh usually sends two kinds: one for the **Roblox look and movement**, one for **animation quality** (anime duels). Never
mix them up, and never change the story, characters, order of events or outcome: "the goal is NOT to make a different fight".
Pull frames from a video with a small Blender script (VSE movie strip, render every Nth frame at 50%), tile them into a
contact sheet with System.Drawing, and write down the beats with timestamps (wind-up, contact, flash, aftermath, hold).
Copy the technique and timing, never the characters or designs.

## 2. Bodies (zaiyh's rules)
- **Runs are real runs**: body leans FORWARD (lean + = forward in `set_pose`), arms pump hard, legs stride, the body
  bobs and covers ground (`run_cycle`). Never arms and legs swinging on the spot.
- **Swings are wide**: the arm loads out behind the shoulder with the body twisted away, then the body unwinds and the
  blade sweeps round and carries through (`wideWind` -> `wideHit` -> `wideFT`, `coilWide` -> `wideUp` -> `wideUpFT`).
  A plain Roblox up-down swing is wrong.
- Anticipation and follow-through on every strike; easing per key: EXPO into strikes, BACK for follow-through and
  knockback, LINEAR for travel, CONSTANT for camera cuts. Key with `key()`, which deletes the old key first so the
  new easing sticks.
- Hits throw the body (fall/tilt, flail, sprawl), then a slow recovery; held shots breathe (`idle`).
- Close-ups of a running face: tip the head up (`run_cycle(head=-15..-22)`) or the hair hides the eyes.
- A disarmed sword spins, then lands **tip first, blade in the ground** (+90 deg about x points the blade down), sinks a
  little and quivers.

## 3. Camera
- Cut between framings on the beats inside one shot: over-the-shoulder low, high wide 3/4, side medium. A cam key with a
  5th value `"cut"` jumps (`cams_with_cuts`); put cuts on impact frames so the flash hides them.
- Over-the-shoulder shots sit off the attacker's LEFT shoulder: right-side wind-ups otherwise hide the opponent.
- Keep both fighters in frame on the clash; slow push-ins through the aftermath; shake is small, follows the shot's
  own aim, and stops before a cut.
- The look before a clash must read: slow motion (half-speed run, stride every 10 frames), face A, face B, then a side
  two-shot closing in, then snap back to full speed. Inserts of 5-6 frames are too fast to see.
- Eye power-up: start tight on the eyes (~95 mm), zoom out to head and shoulders.

## 4. VFX
- Impact frames are post-processed onto the rendered JPEGs (`impact()` modes: dark, white, ink, black, redInk, invert,
  whiteout, fade, lines). Signature: a dark beat before the flash, a white frame, ink silhouette, black separators.
- **Any 3D effect placed on impact-frame frames is swallowed**: put bursts on the first normal frame after them.
- Slashes: flat crescents born at full size with a white core and a coloured rim, turned and hidden, never scaled.
- Sword lightning (zaiyh's reference: the Roger vs Whitebeard Conqueror's Haki clash): each bolt is a hot near-white core
  inside a fat glow, redrawn on 2s; a character's bolts carry a black streak. Colours follow the STORY's colour logic
  (royals: Ren is gray, white only at the end; red only as foreshadowing at the clash), so check the script first.
- Fire: the Roblox anime VFX look zaiyh sent: flat jagged cel flames turned to the camera (`shard_mesh`/`flame`: red-orange
  rim, orange body, yellow core layers, two drawings swapping on 2s, facing the camera EVERY frame or cuts show slivers)
  plus glowing spiral ribbons spinning round the fire (`ribbon_mesh`/`swirl`). Texture (`fire_tex`): a yellow core line
  that blooms, through gold and orange to a red edge fading out, with churning brush-stroke streaks along the ribbon / up
  the flame, flowing (the pattern streams up / along with frame). Keep it SMOOTH: streak noise and dark strokes read as
  wood grain ("grainy", zaiyh). Shine comes from embers and four-point twinkles (`sparks`), not texture. Keep emission low
  (~0.9 at the edge, ~3.5 at the core): higher washes everything to cream under AgX. A thrown fire attack is a BIG BALL
  (`fireball`: cel flames over a sphere + core + gold glow) that swallows the target; after it, leave only the aura
  (ribbons, `aura_glow`, small flames burning down). Rejected: volume fire (washes out on snow), solid teardrop cones
  ("too goofy"), soft wispy tongues, roblox-vfx flipbook puffs (read as explosions and smoke).
- Runs into a clash are full speed and cover ground (~0.12 m/frame at step 5). Never a slow-motion run that strides in
  place: it reads as "walking on air". For a slow beat, cut to faces with the camera travelling with the runner.
- A fight test is a rough: the real scene gets much more background and detail (set dressing, more watchers, lighting).
- Fit the fight to the script: every sentence of the narration about the fight needs its beat on screen (royals: gold
  fire, walk through it, one hit, the cheek cut, the silent crowd, getting up shaking and red-faced). `aura()` coats the blade (reach ~0.08 m);
  on the hit `expand()` bursts outward and `spiral()` twists the two colours round each other. Keep it modest when a
  character is holding back (~0.5 m). Bolts hang off an empty under the sword so the per-shot sword show/hide leaves
  them alone.
- Glowing eyes: `eye_glow()` puts a hot dot and a soft halo on the head mesh from its bounding box (under the fringe
  when the hair covers the eyes).
- Speed lines on 2s for rushes and shouts; snow bursts on footfalls, kept small.

## 5. Sound
Only from `sfx/` (whoosh_quick, whoosh_air, telescope_clang, cannon_fire, thunder, wind_soft; no risers, transition sound or dings such as magic_shimmer, zaiyh 2026-12-10); nothing
new is downloaded. Effects sit low (-10 to -14 dB) under the clang.

## 6. Check and deliver
Contact-sheet the frames that changed (run, clash cuts, hit, effects, faces) at half size, fix what reads wrong, then send
the MP4. Note what was done in the project's `notes.md`, save a Graphify `remember` note, and commit and push when zaiyh
says so.
