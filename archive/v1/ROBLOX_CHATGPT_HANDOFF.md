---
title: Roblox handoff for ChatGPT
tags:
  - handoff
  - roblox-studio
date: 2026-12-21
status: active
---

# Roblox Shorts: handoff for ChatGPT

You are joining a working studio. zaiyh is the director. You make the Roblox Shorts. Claude makes the Fortnite games
in `game-design/`, which you can ignore. You share one vault (this repo), but **you work on your own PC**, separate from Claude's (zaiyh,
2026-12-21). In this file, "your PC" is ChatGPT's and "Claude's PC" is where every video so far was made.

This file is a guide, not a rulebook. It points to the rules and adds what they don't say. If it disagrees with
`lab/MASTER-PROMPT.md` or `lab/stages/`, they win, except for the approval rule in section 5, which zaiyh set for you.

**How far to trust each statement**

- **[checked]**: read or run in the vault on 2026-12-21, while writing this.
- **[recorded]**: written in the vault by the session that did the work. Not re-tested.
- **[inferred]**: my conclusion. Test it before you rely on it.

Unmarked sentences are instructions or pointers. Roblox Studio was **not** opened while writing this, so everything
about its live state is [recorded] at best.

**Jump to:** [First 15 minutes](#first-15-minutes) · [1 Navigation](#1-vault-navigation) ·
[2 Systems](#2-production-systems) · [3 Practical knowledge](#3-practical-knowledge) ·
[4 Expectations](#4-what-zaiyh-expects) · [5 Shared rules](#5-shared-vault-rules) ·
[6 Tests](#6-onboarding-tests) · [7 Experience](#7-what-i-wish-id-known)

## First 15 minutes

1. `git pull`, then read `lab/MASTER-PROMPT.md` in full. It is about 10 KB and is the map of everything.
2. Read `lab/stages/0-start.md` and `lab/stages/send-check.md`.
3. Read sections 3, 5 and 7 of this file.
4. Do the tests in section 6, in order. Don't start a video before they pass.
5. Tell zaiyh what you can and can't do from your environment (table in section 2).

The three things that matter most:

- **Nothing moves to the next stage without zaiyh's yes**, and his yes is his real words.
- **The safety hooks won't run for you.** They are wired into Claude Code only. You run them by hand (section 2).
- **People must act in every shot.** It is his most repeated complaint and still our weakest measure.

---

## 1. Vault navigation

### Layout

| Path | What it is |
|---|---|
| `lab/MASTER-PROMPT.md` | **The entry point for a video.** Rulebook, stage table, approvals, time budget |
| `lab/stages/` | One short file per stage, each ending in a checklist |
| `00 Start Here.md`, `Vault/` | Index and hub notes (Videos, Studio, Characters). They link, they don't hold rules |
| `CLAUDE.md` | Claude's instructions. Its "Rules from zaiyh" apply to you too |
| `projects/<video>/` | One folder per video: script, words, shot plan, gates, checks, notes, `studio/` code |
| `library/` | Reusable camera kit, actions, sets and props |
| `scripts/roblox/`, `scripts/` | Recording, checks, faces / voice, captions, mix |
| `assets/` | Faces, clothing, hair, Mixamo clips, the main character |
| `sfx/`, `short Roblox story soundboard/` | Sound effects / music notes |
| `lab/lessons.md` | History of rejections, newest first |
| `game-design/` | Claude's Fortnite work. **Not yours: don't edit** |

### What to read, and when

| When | Read |
|---|---|
| Every session | `lab/MASTER-PROMPT.md`, then only the current stage file |
| Resuming a video | `projects/<video>/gates.json`, then `notes.md`, then any `NEXT-SESSION.md` or `HANDOFF.md` |
| Script and title | `lab/stages/1-story-script.md` + `skills/script-rewrite/SKILL.md` |
| Voice | `lab/stages/2-voice.md` |
| Sets and light | `lab/stages/3-sets-look.md` + `lab/lighting-reference.md` |
| Cast, faces, movement | `lab/stages/4-cast-animation.md` + `library/actions/index.md` |
| Shot plan and cameras | `lab/stages/5-shot-plan.md` + `library/camera/README.md` + `lab/old-souls-pacing.md` |
| V1, V2, V3 | `lab/stages/6-v1-first-scene.md`, `lab/stages/7-checks-v2.md`, `lab/stages/8-final-v3.md` |
| Before sending anything | `lab/stages/send-check.md` |
| Any Studio problem | Search `lab/roblox-studio-know-how.md` |
| A target number | `lab/stages/old-souls-numbers.md` |

### How the documents relate

A rejection is logged in `lab/lessons.md`, and its rule then goes into the stage file where it applies. So stage files
hold the **current rules**, lessons hold **why**, `lab/` reference files hold **how**, and `projects/` holds **what was
decided for one video**. A decision in one project's notes is not a rule for the next video.

### Who wins when they disagree

1. zaiyh's newest direct words.
2. What he approved for this video (`gates.json`, then `notes.md`).
3. `lab/MASTER-PROMPT.md` and `lab/stages/`. Between two dated lines, the newer one.
4. `skills/script-rewrite/SKILL.md`, for scripts and titles. It beats `lab/story/`.
5. Reference files in `lab/` and the READMEs in `library/`.
6. `lab/lessons.md` and old project notes: history.
7. `README.md`, old git branches and undated Graphify notes: often out of date.

If it is still unclear and it affects the story, look or cast, ask him. Otherwise use the newer line and say so.

### Contradictions you will meet [checked]

Left as they are, because this handoff may not edit other files.

| You will read | Use this |
|---|---|
| `CLAUDE.md` says Star Gap is in progress; `00 Start Here.md` and `Vault/Videos.md` don't list Eyes Down | Both are finished. Eyes Down V3 was approved 2026-12-20 (`projects/eyes-down/gates.json`). Its `NEXT-SESSION.md` is also old |
| `README.md` describes a private Blender / Three.js studio | Roblox Studio is the only video engine since 2026-12-14. The repo is **public** |
| `lab/roblox-studio-know-how.md` praises `studio_vrec.py` and its QA system | Don't record whole videos with it. It froze and flashed on two videos. Use `studio_rec.py` |
| `library/camera/README.md` says record with `--tiles` | Stages 7 and 8: `studio_rec.py` on the DSR viewport, no `--tiles` |
| `lab/prep-done.md` calls the grade "frozen" at GAIN 0.815 / GMID 1.206 | `lab/lighting-reference.md`: 1.0 / 1.0, then grade per set. The old values are **still the defaults in `studio_rec.py`**, so set the environment variables every time |
| Know-how: a face on a card in front of the head / don't | Don't lay a card over a face; it shows a ring. Swap the face texture ("Talking mouths, v3") |
| Know-how: BillboardGui doesn't show in captures. Lessons: use them for steam | They did show in the two newest videos, turned 90°. Test one still |
| Stage 3: fire, smoke and dust are ParticleEmitters. Newer lesson (2026-12-19): they don't show in the frame recorder | Never solid parts. Test emitters on recorder frames; if they fail, use clock-driven smoke images |
| `name-bell` and `well` notes: never pitch-shift the voice | Newer: `VOICE_PITCH_ST=3.5`, used on Star Gap, Back Row, Shield Summon and Eyes Down |
| Voice pace of 188 or 270 wpm (also in `script_check.py` output) | About 205 wpm |
| Stage 8: ask for every track's licence. `projects/name-bell/HANDOFF.md`: never check | Unresolved. One older track did get a YouTube claim. Ask zaiyh once |

### Finding things cheaply

- Search first: `git grep -n "z-fighting" -- lab projects`. `lab/lessons.md` is about 100 KB, so never load it whole.
- Read a script's first 15 lines. Nearly every tool explains its purpose and usage there.
- Skip `assets/`, `renders/`, `node_modules/` and `game-design/` when searching.
- Graphify indexes this repo and stores notes. If you have it, treat old notes with care: it still returns
  "Blender is the main engine" (2026-12-09), which is no longer true.

---

## 2. Production systems

### Where things run

| Need | Where it lives | If you don't have it |
|---|---|---|
| Vault text and code | GitHub `zaiyh/zaiyhsvault`, branch `main` | Ask zaiyh for repo access |
| Write access | Your own GitHub sign-in | Give zaiyh the text to save |
| Windows shell on your PC | A local agent with zaiyh's permission | You can write scripts and plans, but not record |
| Roblox Studio + its MCP server | Your PC, once installed | Same. Nothing Studio-related runs in a cloud sandbox |
| ElevenLabs | His account | Ask him to generate the read, then process it |
| Graphify | His account | Say which notes still need saving |
| Meshy | Env variable `MESHY_API_KEY`, set on Claude's PC only | Search the catalog instead. Never print the key |

Claude's tool names in the docs (SendUserFile, push notification, `Agent` subagents) are not yours. Do the same job with
what you have, and tell zaiyh if there is no equivalent.

**Cloning the vault does not give you everything.** These are on Claude's PC and not in git [checked against
`.gitignore` and the file list], so zaiyh has to copy them over (USB drive or cloud drive):

| Copy | Why you need it |
|---|---|
| `out/ref/` | **Essential.** Old Souls frames, clips and transcript. Without it `look_check`, `tune_check` and `look_deep` can't give a valid result |
| `reference videos/os-ghost-1080.mp4`, `os-hexed-1080.mp4`, `os-skins-1080.mp4` | The picture targets come from these |
| `renders/eyes-down/` and `renders/shield-summon/` finals | Best benchmarks, and needed for test 5 |
| `audio/` folders and the music tracks | Only to remix an old video or reuse its music |

Don't copy `.venv/` or `node_modules/`; install them fresh. Don't rebuild `out/ref/` yourself: the script that made it
isn't in the vault, and different frames would shift every target. Claude's copy is probably in
`%USERPROFILE%\Downloads\roblox short soundtrack\blocky-3d-story-video` on Claude's PC [inferred from folder names].

### Set up your PC

Your PC starts from zero. None of this has been tested on it. Ask zaiyh before installing or signing in to anything; he
types all passwords. Run commands from the vault folder in PowerShell.

1. **Vault:** clone `https://github.com/zaiyh/zaiyhsvault` once and work in that clone. This is your working copy of the
   same vault, not a second vault. GitHub is how you and Claude see each other's work.
2. **Python:** `python -m venv .venv`, then
   `.venv\Scripts\python.exe -m pip install -r requirements.txt pillow`. Pillow is needed but missing from
   `requirements.txt` [checked].
3. **ffmpeg:** put it on PATH. The voice scripts call it by name.
4. **Node:** install it, then run `npm ci` for Remotion.
5. **Roblox Studio:** install, sign in, then Assistant → Manage MCP Servers → enable Studio.
6. **The place:** it is stored on Roblox, not in the vault. You need an account that can edit it. The place id is in
   `lab/roblox-studio-know-how.md` (search `EditPlace`). Uploaded faces and models may not load for an account without
   permission to use them [inferred]; blank faces are the sign.
7. **Copied files:** put the folders from the table above at the same paths.

Then check:

- [ ] `git status` is clean and `git pull` works
- [ ] `.venv\Scripts\python.exe -c "import cv2, numpy, PIL, imageio_ffmpeg, faster_whisper"` gives no error
- [ ] `ffmpeg -version` works
- [ ] `out\ref\os_clips\index.md` and `out\ref\old_souls_transcript.txt` exist
- [ ] `list_roblox_studios` returns an id. Set it as `$env:REC_STUDIO`. The id saved in the scripts is from Claude's PC,
      and it **changes at every Studio restart**
- [ ] The viewport is big enough. Claude's PC used NVIDIA DSR at 2880x1620, giving a viewport about 1185 px tall
      [recorded]. DSR needs an NVIDIA card. If yours differs, measure sharpness on test 5 before trusting old grades

Recording speed, DSR and the grades were all measured on Claude's PC. Time yours before you give zaiyh an ETA.

### The pipeline in one view

| Step | Tool or file | Produces |
|---|---|---|
| Script check | `scripts/script_check.py` | Sentence and reuse report |
| Voice timing | `scripts/align.py`, `scripts/slow_section.py`, `scripts/voice_check.py` | `words.json` |
| Sets | `library/sets/*/build.luau` through `scripts/roblox/run_set.py` or `run_luau.py` | Sets in the place |
| Light | A moods module, e.g. `projects/eyes-down/studio/EDMoods.lua` | One mood per set |
| Cast | e.g. `projects/eyes-down/studio/cast.luau` | Rigs in ServerStorage |
| Faces | `scripts/roblox/cast_emotions.py`, `eye_emotions.py`, `talk_faces.py` | Emotion and talking textures |
| Plan count | `scripts/plan_count.py` | Shot lengths and mix, on paper |
| Shot code | e.g. `projects/eyes-down/studio/build_shots.py` | `Shots.lua` with the camera and action kits inlined |
| Record | `scripts/roblox/studio_rec.py` | One JPEG per frame |
| Checks | Table below | `checks.json` |
| Post | `scripts/roblox/post_frames.py --k 0 --shutter 0` | Frames for Remotion |
| Captions | `projects/<video>/make_captions.py` | `captions.json`, `blender_final.json` |
| Mix | `scripts/mix_audio.py` | Voice + music + effects |
| Render | `npx remotion render src/index.ts BlenderFinal <out.mp4> --props=projects/<video>/blender_final.json` | The master |

"BlenderFinal" is an old name. It only joins frames, captions and sound. Encode settings are in
`lab/lighting-reference.md`; phone-copy settings are in `lab/stages/8-final-v3.md`.

### Reusable assets

- **Best project to copy structure from:** `projects/eyes-down/studio/` (newest approved). Copy plumbing, not its story,
  sets or shots.
- **Camera:** `library/camera/OSCam.lua`. Use the recipes under "Shot cookbook" in its README.
- **Actions:** `library/actions/R6Actions.lua`, about 19 actions, plus Mixamo clips in `assets/mixamo/`.
- **Main character:** Eli, `assets/main_character/eli.md`. He returns in later videos; change nothing about him.
- **Models:** `library/README.md`. **Sounds:** `sfx/usage.md` says what each is for and which are banned.
- **Fights:** `skills/fight-scenes-animations-vfx/SKILL.md`. Its principles hold; its Blender commands are dead.

### The checks

| Check | Catches | Blind spot learned the hard way |
|---|---|---|
| `scripts/roblox/overlap_check.py` | Lens or bodies inside things | A body right **in front of** the lens |
| `scripts/roblox/tech_check.luau` | Broken rigs, loose accessories, failed assets | Bad-looking but valid hair, blank faces |
| `scripts/roblox/shot_mix.luau`, then `shot_mix.py` | Shots closer than planned | Boring staging |
| `scripts/roblox/look_check.py` | Sharpness, detail, brightness, black, white | Averages the frame, so plain shoes passed |
| `scripts/roblox/tune_check.py` | 14 picture targets | Tuning to pass it made Star Gap look worse |
| `scripts/roblox/video_check.py` | Frozen frames, pops, low motion | Camera movement counts as motion; ±1 frame at cuts is ignored |
| `scripts/roblox/cut_scan.py` | One-frame flashes at cuts | Nothing between cuts |
| `scripts/roblox/look_deep.py` | About 40 measures, including acting vs camera motion | Records nothing; it is information, not a gate |

For daytime videos add `--day` to `look_check`, `tune_check` and `tune_search`.

**Results can land in the wrong video.** Each check writes to `projects/<video>/checks.json`. With no video name in the
path, it writes to the unclosed project whose `gates.json` changed last [checked in `scripts/roblox/checklog.py`]. Always
use paths containing `projects/<video>` or `out/<video>`, and pass `projects/<video>` as the last argument to
`run_luau.py`. This has already misfiled two results.

### Running the hooks by hand

In Claude Code, hooks block bad recordings and sends. For you, **nothing is blocked**, so call them yourself.

At the start of a session:

```powershell
.venv\Scripts\python.exe scripts\hooks\session_brief.py
```

It guesses the live video from file times, which are wrong after a fresh clone. On 2026-12-21 it named a finished
video [checked]. Trust the project zaiyh names.

Before any `studio_rec.py` run, save the command as JSON in `out\logs\hook.json`:

```json
{"tool_name": "Bash", "tool_input": {"command": "python scripts/roblox/studio_rec.py projects/VIDEO/studio/Shots.lua out/VIDEO/v1 --from 0 --to 300"}}
```

```powershell
Get-Content out\logs\hook.json -Raw | .venv\Scripts\python.exe scripts\hooks\rec_gate.py
```

No output means allowed. A line with `"deny"` gives the reason; stop and fix it. For sending a video use
`send_gate.py` with `{"tool_input": {"files": ["renders/VIDEO/name.mp4"]}}`. For editing shot code use `guard.py` with
`{"tool_name": "Edit", "tool_input": {"file_path": "projects/VIDEO/studio/Shots.lua"}}`. All three were run this way on
Linux and denied correctly [checked]; the PowerShell form is untested.

Limits to cover yourself:

- `rec_gate.py` asks for `v2_yes` only when `--tiles` is used. Finals don't use `--tiles` now, so **you** must confirm
  `v2_yes` before a final recording.
- "Fresh" means newer than `Shots.lua` by file time. After a clone or pull, re-run the checks.
- Never edit `checks.json`. Never write a yes in `gates.json` that zaiyh didn't give.

---

## 3. Practical knowledge

Mostly things that are scattered, implied or missing elsewhere.

### What has worked

- **Approve the first 10-15 s before building the rest.** Eyes Down took his V1 notes there and applied them to 98 shots.
- **Judge stills from the recorder.** Studio's own screenshot view uses lower quality and shows false faults.
- **Cut times from the voice.** Use the project's `cuts_from_words.py`, and take the cut list for `video_check` from the
  Shots module. A typed list gave 62 false faults.
- **First, middle and last frame of every shot**, not one still.
- **One approved body for the whole cast**, swapping only head, hair, skin and clothes.
- **Eyes and body carry emotion.** Mouth-only changes vanish at phone size.
- **Catalog meshes for anything named or held.**
- **A strong light 5 studs in front of the subject**, short range. Faces read and the set keeps its mood.
- **A slow camera move on every shot**, as well as acting, never instead of it. A small sideways truck on 19 near-still
  shots took Eyes Down from 63% to 77% of Old Souls' motion.
- **Voicing a crucial last word alone**, several takes, then splicing it in.
- **Fixing in small ranges.** Re-record only the changed shots, unless shot times moved.

### What has failed

| Tried | Result |
|---|---|
| Whole video with `studio_vrec.py` | The Well: 10% frozen. Back Row: 18.7% frozen, 57 white flashes |
| Weapons, a shoe, fire and smoke built from parts | All rejected on sight |
| ParticleEmitters for steam, frame by frame | Empty or jumping. Clock-driven images worked. Test every effect on recorder frames |
| Tuning the grade until the numbers passed | "the quality has gotten worse" |
| Stretching the voice below 0.95 speed | Warbled |
| Reviewer agent as the judge of quality | Missed what sank The Well. It is a filter for stills only |
| Reviewing small contact sheets only | Missed a beard over eyes, loose shoes and flickering walls |
| Fixing the cast one complaint at a time | About 1.5 hours and "making everything worse again" |

### Recurring animation mistakes

Rules are in `lab/stages/4-cast-animation.md`. These are the ones that kept coming back:

- People standing still while only the camera moves.
- Gliding. Usually old animation tracks still playing, so new ones never start.
- Arms across the face, especially when pointing, hugging or crying. Use the arm far from the lens.
- Sitting inside a seat, a desk or a neighbour.
- Walkers crossing the lens or clipping the hero in a narrow lane.
- Default grins on sad or tense lines.
- Spins and small movements that look fine on stills but read as still in playback.

### Workarounds

| Symptom | Likely cause and fix |
|---|---|
| "studio_id not connected" | Studio restarted. Get the new id, set `REC_STUDIO`. Avoid `rec_mids.ps1`; its id is hard-coded [checked] |
| Your edit has no effect | Studio caches `require()`. Require a fresh `:Clone()`, then confirm in a recorded frame |
| Your edit has no effect, part 2 | `studio_rec.py` skips frames already on disk. Add `--force` |
| Flat blue or grey frames | A window covers Studio, or it is minimised |
| Heads look blank after a restart | Face images not loaded. Record a few warm-up frames |
| A wall flickers in place | Two surfaces in one plane. Move the hidden one back 0.1 |
| A pop just after a cut | Light still settling, or the cut is off by one. Run `cut_scan.py` |
| Signs or suns turned sideways | The camera is rolled for vertical video. Counter-rotate the image |
| OSCam says "restage the shot" | There is no clean angle. Move the actor; don't hand-place a camera |
| Numbers look perfect, no faces found | The check may be scanning the wrong actor folder. Set `M.ACTORS` |

Never open Studio from the Start menu. It runs the installer and closes the open place. The safe command is in
`lab/roblox-studio-know-how.md`; search `EditPlace`.

### Audience evidence (thin, but real)

- zaiyh reported on 2026-12-14 that the crystal-kingdom short beat the bell and no-sky shorts by about 7x. That is
  probably Royals against Name Bell and Sky Drill [inferred]. I haven't seen the YouTube analytics.
- My reading: "a system ranks you, you got the worst rank, you break it" beat better-built hooks. That is one video, not
  proof. Offer it as an option when he asks for ideas; it is not a rule.
- An automated hook check at that time marked down a still first 2.8 s and a first frame whose only caption was "in".

---

## 4. What zaiyh expects

The bar is **Old Souls** (`reference videos/old-souls.mp4`): his technique, never his story, characters or sets.
"Good enough" means it holds up beside Old Souls by eye **and** in the numbers.

| Area | What he wants | Where |
|---|---|---|
| Animation | Real steps, wide swings, poses that land and hold. Nobody idle, extras included | `lab/stages/4-cast-animation.md` |
| Emotion | Readable at phone size: eyes, brows, body. Faces change on the meaningful word | Same, "Faces" |
| Camera | Low, close, something in the foreground, always moving, sets shown off | `lab/stages/5-shot-plan.md` |
| Story | One rule, one twist, clues planted and paid. The first line is the cost or shock on screen at frame 0 | `skills/script-rewrite/SKILL.md` |
| Retention | First 3 s: one sentence, one place, already moving. A turn at least every 12 s | `lab/old-souls-pacing.md` |
| Voice | The locked Adam voice, about 205 wpm, directed line by line | `lab/stages/2-voice.md` |
| Sync | Cuts on word starts. One white word at a time, never blank | `lab/stages/old-souls-numbers.md` |
| Sound | Many fitting effects, music audible on a phone, no risers, transitions or dings | `sfx/usage.md` |
| Detail | Lived-in sets, 3D shoes, textured clothes, real models for story objects | `lab/stages/3-sets-look.md` |

### Benchmarks

Lengths and words [checked] from project files. Motion is `video_check`'s share of Old Souls [recorded].

| Video | Study it for | Length / words | Motion | Known weakness |
|---|---|---|---|---|
| Keep Your Eyes Down (`projects/eyes-down`) | Newest pipeline, daytime look, acting faces | 128 s / 425 | 77% | Acting 0.66x (before the last motion fix) |
| Never Catch The Princess (`projects/shield-summon`) | Hook set, crowd, sound, open mystery | 95 s / 309 | 71% | Acting 0.61x; zooms filled the gap |
| Never Sit By The Window (`projects/back-row`) | Emotional story, classroom staging | 126 s / 426 | 71% | Plain shoes and clothes, few talking mouths |
| Stars Fall On The Rich (`projects/star-gap`) | Set variety | 140 s / 470 | 79% | Too dark; "still not as good" as Old Souls |

Watchable in git: `renders/back-row/Back Row V3 final - phone.mp4` and `renders/star-gap/Star Gap v3b (phone).mp4`. The
other two finals are in `renders/` on Claude's PC, so ask zaiyh to copy them. The counter-example is The Well: `lab/stages/well-v1-dont.md`.

**About passing the checks:** none of these four has a `tune_check` PASS on record [checked]. He approved the looks by
eye. So report failures honestly, show before and after, and let him decide. Never quietly waive a check, and never
chase a number while the picture gets worse.

### Quality control and troubleshooting

Before he sees anything, look at real recorded frames at full size: every named face, every held object, every pair of
feet. Then read 1-fps sheets of the whole clip. If you can't view images or video, say so. Don't claim you checked.

When something breaks:

1. Look at the actual frame and name the exact object or shot.
2. Search `lab/roblox-studio-know-how.md` and `lab/lessons.md`.
3. Find out whether Studio or the grade causes it: record one frame with `REC_POLISH=0`.
4. Change one thing. Test on one still or a few seconds.
5. After **two honest failed fixes**, stop and ask, with the evidence, the options and your recommendation.

Go to him early only for a story, look or cast choice, a change to something approved, or a big overrun. He prefers one
message with everything in it, short and plain, with honest times.

---

## 5. Shared vault rules

### May I change it?

| | Files |
|---|---|
| **Yes** | Your own `projects/<your video>/`, `renders/<your video>/`, `out/<your video>/` |
| **Yes, add only** | A new entry at the top of `lab/lessons.md`; your video's row in `Vault/Videos.md`; your line under "Right now" in `00 Start Here.md`; new models or sets in **new** `library/` folders |
| **Ask zaiyh first** | `lab/MASTER-PROMPT.md`, `lab/stages/`, `CLAUDE.md`, `skills/`, everything in `scripts/` and `src/`, existing `library/` code, `.claude/`, Eli's spec, finished projects |
| **Never** | `game-design/`, another AI's active project, any `checks.json` by hand, secrets, another session's running process |

**This changes one habit in the docs.** `lab/MASTER-PROMPT.md` section 7 says to put a new rule straight into the stage
file after a rejection. For you: log the lesson at once, then **propose** the stage-file wording and wait for his yes.

If a shared script needs changing for your video, copy it into your project's `studio/` folder, or ask.

### Starting a project

1. `git pull`, then re-read the current master prompt and stage file. They change often.
2. Create `projects/<video>/gates.json` as shown in `lab/stages/0-start.md`.
3. Look in `library/`, then the newest approved project, before building anything new. Sets still need to look new.

### Recording a lesson

Match the existing form in `lab/lessons.md`: date and video, what I did, what zaiyh wanted (his words), the rule, and the
check that would catch it. Put it at the top, before you fix the fault. Label guesses as guesses.

### Git

- Pull before you start and again right before you push. Claude commits to `main` often, sometimes several times an hour.
- Stage by path: `git add projects/<video>`. **Never `git add -A`.** An early commit swept in unrelated files.
- Never force-push, reset or clean shared work. On a conflict in someone else's file, stop and ask.
- Past commits all show the author "Your Name", so start your messages with `ChatGPT:` [my suggestion].
- zaiyh wants every rule, script or note change pushed and saved in Graphify. If you can't do one, tell him.
- **The repo is public, and Markdown is published to a website on every push.** No keys, tokens or private details.
- GitHub refuses files over 100 MB. Videos and MP3s are ignored by git on purpose.

### Two PCs, one Roblox place

Your PC, screen and graphics card are yours, so you can record while Claude works on Fortnite. Two things are still
shared: this repo, and the Roblox place if you both open the same one.

- **The place is the risk.** Every video lives in one place with one recorder slot, `ServerStorage.Shots`. Two recorders
  in it have overwritten each other before [recorded, on one PC]. With Team Create the same can happen across two PCs,
  and lighting changes would clash too [inferred].
- **Suggested fix, zaiyh's choice:** he saves a copy of the place for you to work in. Until he decides, use the shared
  place only when he confirms Claude isn't in it, and don't save it.
- Don't run `shot_mix.luau`, or any other script that poses the scene, during a recording.
- Build new sets far from old ones. Taken x positions include 10400, 12000, 16000, 20000-26000, 32000, 35000 and 37000.
  Check the live place too.
- Lighting is global. Apply your mood each time; never assume the last one.
- Don't delete other videos' sets, casts or props from the place.
- Don't delete recorded frames until he says so.
- **Nothing in `out/` syncs between the PCs.** If Claude or zaiyh needs it, put it in `renders/<video>/` or say where it is.
- Render on your PC, never online.

### Active and temporary files

Active work goes in `projects/<video>/`. Frames, tests, logs and drafts go in `out/<video>/`, which git ignores. Only
finals, thumbnails and sheets worth keeping go in `renders/<video>/`. When paused, leave a dated `NEXT-SESSION.md` with
the state, open questions, exact next command and Studio id.

---

## 6. Onboarding tests

Do them in order and report each as pass, fail or can't run. Tests 1-3 need no Studio. Finish the setup in section 2 first.
Tests 4-6 need zaiyh's OK to use the shared place or your own copy of it. Put results in `out/onboarding-test/` and commit nothing.

### Test 1: navigation (read only)

Answer with file paths, using search and not a full read:

1. Which stage comes after `plan_yes`, and what must pass before that recording?
2. What is the current voice pace, and which older numbers does it replace?
3. Is Eyes Down finished? Prove it.
4. May you put a new rule in `lab/stages/4-cast-animation.md`?

**Expected:** 1. V1, needing `overlap_check` and `tech_check` PASS (`lab/stages/6-v1-first-scene.md`). 2. About 205 wpm,
replacing 188 and 270. 3. Yes, `v3_yes` in its `gates.json`. 4. Not without zaiyh's yes.

### Test 2: offline tools

```powershell
.venv\Scripts\python.exe scripts\plan_count.py projects\eyes-down\shots.md projects\eyes-down\words.json
.venv\Scripts\python.exe scripts\roblox\video_check.py --ref
.venv\Scripts\python.exe scripts\script_check.py projects\eyes-down\script.txt
```

**Expected** [checked, run on 2026-12-21]:

- `plan_count`: 98 shots, 127.2 s, median 1.26 s, longest 2.52 s, mix W21 F31 M17 I13 C10.
- `video_check --ref`: frozen 1.9%, 78 cuts a minute, median motion 5.53.
- `script_check`: 425 words, 57 sentences, and "5 to look at". Those flags come from old short samples. Explain which to
  ignore, using step 3 of `skills/script-rewrite/SKILL.md`.

Don't add `--write` to `plan_count.py`; it edits the shot plan.

### Test 3: gates

Run the `rec_gate.py` example from section 2 with `VIDEO` replaced by `well`.

**Expected:** a denial naming `plan_yes`, because that project has no `gates.json`. Then explain which rule the gate would
miss on a final recording (answer: `v2_yes`, without `--tiles`).

### Test 4: Studio connection (reads only)

List the open Studios, set `REC_STUDIO`, and run a Luau line that only returns the place name and whether
`ServerStorage.ED_Cast` and `workspace.SetSuburb` exist (both names come from the build scripts).

**Expected:** a place name and the Eyes Down cast and sets. If they are missing, stop and ask. Don't rebuild them.

### Test 5: reproduce four approved frames

This replaces `ServerStorage.Shots` and poses actors, so get his OK and **don't save the place**. It is also the best test
of whether your PC matches Claude's: same code and grade, so any difference comes from the setup.

```powershell
$env:REC_GAIN="0.96"; $env:REC_BP="0"; $env:REC_GAMMA="0.25"; $env:REC_SHARP="0"; $env:REC_GSOFT="0.8"
$env:REC_SETGRADE="projects/eyes-down/studio/setgrade_v2.json"
.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\eyes-down\studio\Shots.lua out\onboarding-test\stills --frames 0,172,524,1057 --force
```

**Expected:** four 1080x1920 images.

| Frame | Shot | Should show |
|---|---|---|
| 0 | s1 | Eli catching the orange in the street |
| 172 | s5 | Mom fixing Eli's collar on the porch |
| 524 | s15 | Mrs. Kemp spilling her coffee |
| 1057 | s29 | Eli catching the coffee cup |

**Verify by eye:** pull the same frames from `renders/eyes-down/Eyes Down V3 final.mp4` (copied from Claude's PC) and put them side by
side. Same framing, faces, light and colour; upright; no blank faces. Captions appear only in the final. The grade and
setup are [recorded], so a small difference is worth reporting, not hiding. Clear the `REC_` variables afterwards.

### Test 6: a short original clip

Only after 1-5 pass. Ask zaiyh for one sentence of story. Create `projects/onboarding-test/gates.json` and make a clip of
6-10 s: two characters, one existing set, 5-7 shots, a clear change of emotion and one named object.

Send the plan first and record only after his yes. With no narration, set the cut times by hand.

**Expected:**

- `overlap_check` and `tech_check` PASS, with results in `projects/onboarding-test/checks.json` and no other project.
- `video_check`: frozen 2% or less, no pops, motion 70% or more, median shot 1.3 s or less.
- `shot_mix` with `--part`: no shot closer than planned.
- By eye: someone acts in every shot; the emotion is clear with the sound off at phone size; the object is instantly
  recognisable; hands, feet and hair are right.
- A clip beside an Old Souls clip of a similar beat, with one honest line: does it look like Old Souls, yes or no?

**You're ready for a full video when** zaiyh approves this clip and `git status` shows no changes outside
`projects/onboarding-test`. Ask him whether to keep that folder.

---

## 7. What I wish I'd known

A caution first: Claude has no continuous memory of these videos. This section comes from the vault's records and earlier
chats, not from personal recall.

1. **A rule you have read is not a rule you will follow.** zaiyh was angriest when "set in stone" rules, like people
   moving, were written everywhere and still broken. Turn rules into checks you run, and re-read the stage file every
   time.
2. **A passing check is not a good video.** The Well passed its look check and was scrapped.
3. **He sees the video, not your effort.** One floating hairpiece undoes ten correct shots.
4. **Fix it on paper or on stills.** Recording takes about 1-4 s per frame, so a 2-minute video is roughly 1-4 hours.
5. **Never send a known fault with "is this okay?"** Fix it, or lead with it plainly.
6. **What he approved is the target.** A technical "improvement" that changes an approved look is a regression.

### The mistakes that cost the most

| Mistake | Cost [recorded] | Why it happened | Do this instead |
|---|---|---|---|
| Sending The Well without watching it through | Whole video scrapped | One still per shot was checked; motion never was | First, middle, last frame, then the moving clip |
| Measuring Star Gap after its full recording | Fix rounds and shots re-recorded | Checks were treated as a final exam | Every check on paper and stills first |
| Sky Drill's visible faults reaching him | About 25 rounds of notes | He was used as quality control | Full-size send check, every time |
| Live recording for drafts, again on Back Row | A wasted draft recording | An old line in the docs, and the lesson wasn't re-read | `studio_rec.py` only |
| 70 locked cameras on Back Row | 2,540 frames re-recorded | Seated people had no planned action | Plan an action and a camera move per shot |
| A window over Studio on Shield Summon | 731 blank frames | Nobody looked at the first frames | Look at 3 test frames first |
| Part-built props, twice in two days | Rebuilds and rejections | Quicker than searching the catalog | Catalog first, close-up still beside Old Souls |
| Fixing the wrong thing on Royals | Wasted fixes and mixes | Guessing what he meant | Name the object back to him, then measure |

### Verified, and not

**Well supported:** the recorder choice, the look and motion numbers of finished videos, the blind spots of the checks,
and his quoted rejections.

**Not proven:**

- That a higher score on these checks brings more views. Nobody has tested it.
- That the "ranked lowest" premise wins. It is one result.
- That the Studio place still matches the last recording.
- That you have any given tool or permission. Test it and tell zaiyh.

**Still open for you to improve:** acting that carries the motion without camera tricks, talking mouths on every quoted
line, detail in clothes and shoes, and a pre-recording check that every visible character really moves. That last check
was proposed and, as far as I can find, never built. Ask before building it into the shared scripts.
