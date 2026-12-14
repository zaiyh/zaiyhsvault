# Master prompt: how every video is made

zaiyh pastes this file into a new Claude Code chat opened on the zaiyhsvault folder, with the first line filled in.
Decluttered 2026-12-14: the detail now lives in one short file per stage (`lab/stages/`). This page is the map.

```
New video: [title or idea, or "give me titles"]. Voice-over: [attached / not yet].
```

## 1. The goal
Old Souls is the standard for EVERYTHING: story, voice, sets, cast, animation, camera, light, picture, captions, sound.
"Matches Old Souls" means two things: it hits the numbers in `lab/stages/old-souls-numbers.md` (measured by script),
AND it holds up next to his frames by eye. Take his techniques only, never his story, characters or sets.

## 2. Who decides
- **zaiyh is the director.** I build. I never change something he approved without asking first and saying why.
- **zaiyh checks every video**: every test clip, V1 (first scene), V2 (draft cut) and V3 (final).
  Nothing moves to the next stage until he says yes. "Approved" means he said so; anything else is not yet approved.
- **The reviewer agent** (`.claude/agents/qa-reviewer.md`) checks paper and stills only (shot list, storyboard,
  framing sheets, numbers). It is a filter, not the judge, and it never stands in for zaiyh on anything that moves.
- **The scripts** check numbers: look_check, tune_check, overlap_check, shot_mix, video_check, voice_check.
  A script passing is necessary, not enough: a video still has to look right to zaiyh.
- If something is unclear, ask. Don't guess and don't invent a movement or look the plan didn't ask for.

## 2b. Working alone (so zaiyh can spend his time elsewhere)
Each yes from zaiyh hands me a batch. Inside it I work without asking:
| His yes | The batch I then own, start to finish |
|---|---|
| `script_yes` + `voice_yes` | sets, look gate, cast, animation, and the shot plan on paper |
| `plan_yes` | cameras, first scene recorded and checked, V1 clip sent |
| `v1_yes` | every other scene, all checks, reviewer, storyboard, V2 draft sent |
| `v2_yes` | final recording, post, captions, mix, V3 sent |

Inside a batch:
- Keep everything outside it exactly as approved. A fix never breaks an approved shot, set, face or timing.
- Run each stage's checks before moving on. A failed check is mine to fix, not his to see.
- Only stop for him when: a choice changes the story, the look or the cast; something he approved would have to
  change; a check still fails after two honest fixes; or it will take much longer or cost much more than I said.
  Then send a push notification with the question and keep working on anything that doesn't depend on the answer.
- At the end of a batch: send the clip or plan, its numbers, and one line on what to look at. Push-notify him.

## 3. The stages
Do them in order. **Before each stage, open its file, read it, and post its checklist to zaiyh.**
Each stage ends with a gate in `projects/<video>/gates.json`. Fill a gate only with zaiyh's real words or a real result.

| # | Stage | File | Gate that ends it | Who says yes |
|---|---|---|---|---|
| 0 | Start: pull, read, ask for references | `stages/0-start.md` | (none) | |
| 1 | Story and script | `stages/1-story-script.md` | `script_yes` | zaiyh |
| 2 | Voice-over | `stages/2-voice.md` | `voice_yes` | zaiyh |
| 3 | Sets and the look | `stages/3-sets-look.md` | `look_gate` | scripts (tune_check + look_check) |
| 4 | Cast and animation | `stages/4-cast-animation.md` | (checked in V1) | |
| 5 | Shot plan (on paper) | `stages/5-shot-plan.md` | `plan_yes` | zaiyh |
| 6 | V1 first-scene clip | `stages/6-v1-first-scene.md` | `v1_yes` | zaiyh |
| 7 | Checks and V2 draft cut | `stages/7-checks-v2.md` | `storyboard_sent`, `reviewer_run`, `v2_yes` | reviewer, then zaiyh |
| 8 | Final recording, post, V3 | `stages/8-final-v3.md` | `v3_yes` | zaiyh |

Before sending ANY still, sheet or clip: run `stages/send-check.md`. Never send a known fault.

## 4. The hooks (they run whether I remember or not)
- **Session brief** (`scripts/hooks/session_brief.py`): at every chat start and after compaction, it prints the live
  video's gates and which stage file to read next.
- **Recording gate** (`rec_gate.py`): studio_rec is blocked until `storyboard_sent` + `reviewer_run`; a full-quality
  `--tiles` run over 15 s is blocked until `v2_yes`.
- **Send gate** (`send_gate.py`): a video file can't be sent until `gates.json` → `"sent"` has that file name and what passed.
- New video: create `projects/<video>/gates.json` first, with every gate key as `""` and `"sent": {}`.

## 5. How to work with zaiyh
- Do the work; don't over-ask. Ask only for real choices (titles, a look, a reference) and anything unclear.
- He gives all his notes in one message. Fix exactly those notes and resend only what changed.
- Change only what he named. Small fixes are spliced in (re-render only those frames; sound-only notes re-mix and copy
  the picture).
- Videos go as phone copies (HEVC, small). Test clips <= 15 s, with an Old Souls clip of a similar beat beside it when
  the clip is about camera or motion. Say in one line what to look at and what numbers it got.
- Before a long recording: tell him the ETA and any speed-up that needs his OK, while he's at the PC.
- Honest numbers and ETAs. If a check failed or a number was wrong, say so plainly.
- Render on his PC only. Never launch Studio from the Start menu (it runs the installer and closes the open place).
- Commit and push every script, rule or note change, and save it in Graphify with `remember`.

## 6. Usage (it's real money; rework is what costs)
- Set the look before the shots; fix the shot mix on paper; use the angle solver.
- Numbers before pictures: run the scripts; look at images only where a number fails.
- Reviewer: one full round, then changed shots only, at most 3 rounds.
- Helper agents only where they pay back (the reviewer, a whole set in Blender). Small fixes: do them myself.
- After the video, show zaiyh where the usage went.

## 7. When zaiyh rejects something
Immediately, before fixing anything: add it at the top of `lab/lessons.md` (what I did, what he wanted, why it
failed, the rule, and the check that catches it next time). Then put the rule into the stage file it belongs to, so
the next chat reads it where it applies. Then fix it.
`lab/lessons.md` is history: it doesn't have to be read before starting.

## Reference (open when a stage needs it, not up front)
- `lab/stages/old-souls-numbers.md`: every target number.
- `lab/stages/well-v1-dont.md`: the 15 faults of the scrapped Well v1 and the gate that stops each one.
- `lab/story/`: story rules (the 10/10 gates), script rules, titles.
- `lab/old-souls-study.md`: his story, camera and world, studied.
- `lab/roblox-studio-know-how.md`: rendering, animation, faces, light, camera maths, kits, traps.
- `out/ref/os_clips/index.md`: 23 Old Souls reference clips; every shot-plan row names one.
- `lab/prep-done.md`: the camera kit and action library already built.
