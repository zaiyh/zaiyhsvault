# Master prompt: how every video is made

zaiyh pastes this file into a new Claude Code chat opened on the zaiyhsvault folder, with the first line filled in.
Decluttered 2026-12-14: the detail now lives in one short file per stage (`lab/stages/`). This page is the map.

```
New video: [rough idea of the story]. Length: [~1 min / ~2 min]. References, music, musts: attached.
```
zaiyh gives a rough idea of the story and hands over everything else at once (2026-12-14). I write the script and the
title by his rules (`skills/script-rewrite/SKILL.md`); after his yes I make the voice-over myself with the
ElevenLabs connector; he is not needed for it.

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
| `script_yes` (my script + title) | voice-over, sets, look gate, cast, animation, and the shot plan on paper |
| `plan_yes` | cameras, first scene recorded and checked, V1 clip sent |
| `v1_yes` | every other scene, all checks, reviewer, storyboard, V2 draft sent |
| `v2_yes` | final recording, post, captions, mix, V3 sent |

Inside a batch:
- Questions: ONE round per video, in the same message as the script questions (no extra stop): every production choice I'd otherwise guess
  (how the sets should feel, who's cast, references, musts), each with my suggested answer. After that, only the
  stop reasons below. (Checked 2026-12-14: a question round per batch would add 3 needless stops; later batches run
  on an approved plan.)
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
| 1 | Story and script | `stages/1-story-script.md` | `script_yes` | zaiyh (I write it from his idea) |
| 2 | Voice-over | `stages/2-voice.md` | `voice_yes` | me: voice_check PASS (zaiyh handed it over) |
| 3 | Sets and the look | `stages/3-sets-look.md` | `look_gate` | scripts (tune_check + look_check) |
| 4 | Cast and animation | `stages/4-cast-animation.md` | (checked in V1) | |
| 5 | Shot plan (on paper) | `stages/5-shot-plan.md` | `plan_yes` | zaiyh |
| 6 | V1 first-scene clip | `stages/6-v1-first-scene.md` | `v1_yes` | zaiyh |
| 7 | Checks and V2 draft cut | `stages/7-checks-v2.md` | `storyboard_sent`, `reviewer_run`, `v2_yes` | reviewer, then zaiyh |
| 8 | Final recording, post, V3 | `stages/8-final-v3.md` | `v3_yes` | zaiyh |

Before sending ANY still, sheet or clip: run `stages/send-check.md`. Never send a known fault.

## 4. The hooks (they run whether I remember or not)
Two files per video. `gates.json` holds zaiyh's yeses (his words). `checks.json` holds the check results, and ONLY the
check scripts write it (look_check, tune_check, video_check, overlap_check, shot_mix, tech_check via run_luau).
I can't tick a check's box: the guard blocks me from writing that file. A result is "fresh" when it is newer than
the video's Shots.lua.
- **Session brief** (`scripts/hooks/session_brief.py`): at every chat start and after compaction, prints the live
  video's gates, its check results, and which stage file to read next. `look_gate` opens only from the checks.
- **Guard** (`guard.py`): blocks any write to `checks.json`; blocks shot/camera code (`*shots*.lua`) before `plan_yes`.
- **Recording gate** (`rec_gate.py`): any studio_rec clip needs `plan_yes` + fresh overlap_check and tech_check PASSes;
  over 15 s also needs `v1_yes`, `storyboard_sent`, `reviewer_run`; a full-quality `--tiles` run over 15 s needs `v2_yes`.
- **Send gate** (`send_gate.py`): a video file needs fresh PASSes of look_check, video_check, overlap_check, tech_check
  and shot_mix, plus the eyes half of the send check written in `gates.json` → `"sent": {"<file name>": "..."}`.
- New video: create `projects/<video>/gates.json` first (see `stages/0-start.md`).

## 5. How to work with zaiyh
- Re-read this file and the stage file before ANY creative task (script, voice, set, cast, prop, shot, sound), never
  from memory. Every prompt I hand a tool or agent is detailed (zaiyh 2026-12-14: "Do not slump"): the goal, the beat and
  emotion, the Old Souls bar, size/materials/colours, what must not change, the checks it must pass, what to return.
- Do the work; don't over-ask. Ask only for real choices (a look, a reference) and anything unclear.
- He gives all his notes in one message. Fix exactly those notes and resend only what changed.
- Change only what he named. Small fixes are spliced in (re-render only those frames; sound-only notes re-mix and copy
  the picture).
- Videos go as phone copies (HEVC, small). Test clips <= 15 s, with an Old Souls clip of a similar beat beside it when
  the clip is about camera or motion. Say in one line what to look at and what numbers it got.
- Before a long recording: tell him the ETA and any speed-up that needs his OK, while he's at the PC.
- Honest numbers and ETAs. If a check failed or a number was wrong, say so plainly.
- Render on his PC only. Never launch Studio from the Start menu (it runs the installer and closes the open place).
- Commit and push every script, rule or note change, and save it in Graphify with `remember`.
- Before adding a rule (zaiyh 2026-12-14): read the stages it touches, check it against the existing rules and the time
  budget, tell zaiyh in one line if it's better or worse, and save only the version that helps.

## 5b. Time budget: set per video by its length (zaiyh 2026-12-14: "1-2 days isn't gonna work"; "it just depends on per video time")
Pick the column for the length his script times to (words / 205 wpm). Between lengths, scale between the columns.
| Stage | ~1 min | ~2 min |
|---|---|---|
| Questions, script (2 passes) + title + voice-over | 0.5 h | 0.5 h |
| Sets + look gate | 1-1.5 h | 1.5 h |
| Cast, animation, shot plan | 0.75 h | 1 h |
| V1 first scene | 0.5 h | 0.5 h |
| Other scenes, checks, V2 draft | 0.75 h | 1.5 h |
| Post, captions, mix (final recording runs unattended: ~30 min / ~1 h) | 0.33 h | 0.5 h |
| **Total** | **~4 h** | **~5.5 h** |
- Post the budget with clock times at the start. If a stage runs 50% over, say so in one line and why, AND what
  changes so the next stage does not: never multiply a slow pace out into an estimate (zaiyh 2026-12-24, Streetlight,
  on "25-30 more hours": "pretty high. Very high. My videos never took this long before").
- Never sit idle waiting for zaiyh: build the next stage's pieces that don't depend on his answer.
- Start the final recording when he's away (it needs no one); tell him when it will be done.
- After the video: actual time per stage vs budget, in `projects/<video>/notes.md`.

## 6. Usage (it's real money; rework is what costs)
- Set the look before the shots; fix the shot mix on paper; use the angle solver.
- Numbers before pictures: run the scripts; look at images only where a number fails.
- Reviewer: one full round, then changed shots only, at most 3 rounds.
- Helper agents only where they pay back (the reviewer, a big library prop in Blender). Small fixes: do them myself.
- After the video, show zaiyh where the usage went.

## 7. When zaiyh rejects something
Immediately, before fixing anything: add it at the top of `lab/lessons.md` (what I did, what he wanted, why it
failed, the rule, and the check that catches it next time). Then put the rule into the stage file it belongs to, so
the next chat reads it where it applies. Then fix it.
`lab/lessons.md` is history: it doesn't have to be read before starting.

## Reference (open when a stage needs it, not up front)
- `lab/stages/old-souls-numbers.md`: every target number.
- `lab/stages/well-v1-dont.md`: the 15 faults of the scrapped Well v1 and the gate that stops each one.
- `skills/script-rewrite/SKILL.md`: all script rules (newest), the 10/10 gates. `lab/story/` is the older version.
- `lab/old-souls-study.md`: his story, camera and world, studied.
- `lab/roblox-studio-know-how.md`: rendering, animation, faces, light, camera maths, kits, traps.
- `out/ref/os_clips/index.md`: 23 Old Souls reference clips; every shot-plan row names one.
- `lab/prep-done.md`: the camera kit and action library already built.
