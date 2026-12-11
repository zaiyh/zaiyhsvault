# How we use this skill (read before anything else in this folder)

Source: github.com/laSenu/roblox-in-this-town (MIT, commit b135266, 2026-11-20), added by zaiyh 2026-12-11.
**Old Souls is the reference, not this skill.** Where they differ, Old Souls wins (`lab/old-souls-study.md`), and
`lab/lessons.md` still overrides both. Take the technical foundation; leave its look and camera taste.

## Taken (makes us better, no cost to the Old Souls look)
- **Frame-by-frame rendering in Studio** (`pipeline.md` 0, 2): `frame(t)` as a pure function of t, a script loop that captures each frame,
  named by global index so renders resume. Replaces real-time `video_capture`, which drops frames and drifts in time.
- **Deterministic animation** (`animation_and_effects.md` 1): `Play(0)`, `AdjustSpeed(0)`, set `TimePosition`, `Animator:StepAnimations(0)`;
  stop every unused track each frame. Used with our Mixamo R6 KeyframeSequences (assets/mixamo/).
- **EditQualityLevel 21** while capturing, camera back to `Fixed` afterwards.
- **Sharp faces on a SurfaceGui card** joined by a classic `Weld` (not WeldConstraint), `pipeline.md` 4. Fits our FaceAnimator.
- **Post-effect reset** before every render (one Atmosphere, one colour correction, nothing left by plugins).
- **Camera maths**: blend look direction as yaw/pitch angles; never closer than ~2.5 studs to a head or ~1.2 to a prop; raycast the line of sight.
- **Camera-following fill light** at night so faces stay readable.
- **Creator Store kits**: search API with votes/script count, thumbnail sheet, strip every script/prompt/sound/remote, anchor, keep in
  ServerStorage. Only for pieces that reach the Old Souls bar; building stays the default.
- **Every place has its people**, doing the place's activity; archive trees/props near the camera path like a film set.
- **troubleshooting.md** in full: the bug list applies to us.
- One video = one fresh chat; a one-page `TOOLS.md` with commands and anchors.

## Not taken (would make it look less like Old Souls)
| This skill says | Old Souls / we do |
|---|---|
| "Player camera": FOV 55-70, camera 7-13 studs high looking down, 9-16 studs away | tight, low, wide lens close to the subject with foreground objects; push-ins ~15 %/s |
| Median shot 1.35-2.6 s, long glides, moves of 3 s+ | median shot ~0.95 s, 17 % under 0.4 s (cuts on words), jump-cut push-ins |
| Close-ups only 10-15 % | close and medium-close are the norm |
| No depth of field ever | no DOF **in Studio** (agreed: it breaks anti-aliasing); the soft background is added in post / Blender |
| Roblox's stock R6 animations (walk 180426354 ...) | Mixamo converted to R6, stride widened (walk ~±40°) |
| Rotation under 4°/s or whip, no in-between | Old Souls rolls ~2.4° and pans small; keep his numbers |
| Styles menu / viral_patterns / story.md | our own pipeline (`skills/blocky-3d-story-video`) decides story and format |

## Our own trap, found the day this was added
Rigs saved as stills have **every body part Anchored**: animations then do nothing. When cloning a cast rig to animate it, unanchor
everything except HumanoidRootPart (and reset Friend's posed shoulder C0s).
