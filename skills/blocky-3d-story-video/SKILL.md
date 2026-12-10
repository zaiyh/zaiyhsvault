---
name: blocky-3d-story-video
description: Full production pipeline for narrated, captioned story shorts with blocky toy avatars in a lit 3D world, rendered entirely in code (Blender with Roblox R6 characters, plus Remotion for captions and sound; no AI image or video generators). Runs in approved stages - titles, script, voice-over, character sheets, beat table and storyboard, render, then a quality review scored against the target video, with lessons carried into the next video. Use this whenever the user wants title ideas, a script, character sheets, a storyboard or a finished MP4 for a blocky-avatar or Roblox-style story video, says "make a video", "next video", "new titles" in this studio, uploads a voice-over for one, or asks for a quality check or score of a rendered video, even if they don't name the style.
---

# Blocky 3D story video — production pipeline

Makes a portrait story short in a specific, measured style: rigid block characters with flat drawn faces, a textured hazy 3D town, one white word on screen at a time, a new shot on almost every sentence, and a story built on the measured shape of the user's 10 sample scripts. A code engine renders everything; you author **data files**, not code.

**Engine: Blender is the main style (zaiyh, 2026-12-09).** Every new video is made in the Blender engine (`scripts/blender/`): Roblox R6 characters (`world/r6.py`), Studio-fitted Roblox hair (`assets/roblox/hair/README.md`), Roblox face-kit faces, sets in `scripts/blender/world/`, camera work from `lab/camera-old-souls.md`. `projects/liars-blue` is the worked example (its `notes.md`, "Blender engine status"). The old Three.js engine is only a fallback when the user asks for it; where commands below differ, the Blender ones win. `blender` below means `C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64\blender.exe`.

Make **original** stories, characters and worlds in this style. Never re-create the target video's or the samples' story, characters or designs.

## The studio
One persistent working folder holds the engine, every video's project and the lessons learned. Find it before anything else:
- If the user has a studio (a folder with `lab/lessons.md` and `projects/`), use it. **Never copy the template over an existing studio**: it holds tuned presets and lessons.
- If not, create one: copy `template/` to a folder the user names (default `blocky-studio` in the working directory), then run the setup in `references/troubleshooting.md` ("First-time setup").

At the start of every session in the studio, read `lab/lessons.md`. It overrides the defaults in this skill where they differ.

## Keeping usage low
The user asked for every video to use less Claude usage without lowering quality. These rules change how the work is done, never the bar for what goes on screen.
- **One chat per stage group.** Everything lives in the studio's files, so a new chat can pick up from them. When the script is approved (end of stage 2) and when the cast is approved (end of stage 4), tell the user it is a good moment to start a new chat and say what to type there (e.g. "next video: <name>, continue from stage 3"). In a resumed chat, read `lab/lessons.md` and only the project files and reference files the next stage needs.
- **Always generate `story.json`** with a generator script, whatever the story's length. Keep the helpers (scenes, camera recipes, actors, crowds, live faces, sounds) in one shared helper file in the studio (create it from `references/long-story-example.py` the first time) and import it; each project's generator holds only its own story. Fix a shot by editing the generator, never by rewriting `story.json` by hand.
- **Fewer, smaller images.** Look at the storyboard sheet first, then open only the shots that look wrong on it or score low in `qa_score.py`. Render the 15 % / 85 % stills only for shots with travel, a tracking camera or restaging. Downscale stills to about half size before viewing (`ffmpeg -i in.png -vf scale=iw/2:-1 out.png`) unless judging fine detail such as faces.
- **Quiet output.** Send render, storyboard and other long command output to a file in `out/logs/` and read only the last lines and any error lines.
- **Short lessons.** When updating `lab/lessons.md`, merge overlapping lessons and remove those already built into the engine.
- **Engine questions.** Where Graphify is connected, use it to find definitions, callers and change impact in the engine instead of opening large files such as `outfits.ts` or `objects.ts`.
- **Quality review.** The fresh-eyes reviewer starts from the sheet and the measured scores and opens single frames only where those point.
- Never skip a gate, `script_check.py`, `voice_check.py`, the storyboard comparison or the quality review to save usage.

## Saving changes
Any change the user makes or approves to a script, a rule, a lesson or a note (in this skill, in `lab/`, or in a project) is saved in two places before the work is called done: committed and pushed to the vault repository (zaiyh/zaiyhsvault), and saved as a note in Graphify with `remember` for that repository.

## The pipeline
Nine stages. **Stop at every gate marked ✋ and wait for the user's approval.** Do not run ahead: each later stage depends on what was approved. If the user changes something after a gate, redo the stages after it.

| # | Stage | You produce | Gate |
|---|---|---|---|
| 1 | Titles | 10 titles with premises | ✋ user picks one |
| 2 | Script | the script, checked against the samples | ✋ approve |
| 3 | Voice-over | a checked recording | ✋ approve |
| 4 | Characters | cast and character sheets, compared with the target | ✋ approve |
| 5 | Beats and storyboard | beat table and storyboard, compared with the target | ✋ approve |
| 6 | Project file | the render-ready project | ✋ user says "render" |
| 7 | Render | the MP4 | — |
| 8 | Quality review | score and report | — |
| 9 | Learn | lessons for the next video | — |

**Story rules come first.** Since 2026-12-08 every story is a mystery-driven story with dark comedy, unexpected consequences and an ending that recontextualizes the opening. Read `references/story-rules.md` before stages 1 and 2: where it disagrees with the sample-derived world-story shape, it wins.

### 1. Titles ✋
Read `references/story-rules.md`, `references/title-script-style.md` (the analysis of the user's 10 sample videos) and `references/titles-and-scripts.md`. Offer 10 numbered titles in the measured title shapes, each with its one-line world, the narrator's trait and the sets it would use. None may reuse a sample's world, power or names. Wait for the choice.

### 2. Script ✋
Create the project by copying `projects/example/`. Write the story spine from `references/story-rules.md` (central question, belief ladder, one twist with its fair-play moments, clue ledger, escalation, contrast, ending) and show it for approval before drafting. Then write the script to the sample length (world story 370 to 435 words, about 2 minutes, unless the user asks for another length) into `projects/<name>/script.txt`. Run `.venv/Scripts/python scripts/script_check.py projects/<name>/script.txt` and fix every `CHECK` line: it compares the draft with the samples' numbers and structure and fails on any five-word run copied from them. Show the script, the checker's table, the final-gate scores from `references/story-rules.md` (revise anything under 4 first) and one line on what makes the story new.

### 3. Voice-over ✋
Ask the user to record the approved script and give you the file. Save it as `projects/<name>/audio/narration.wav`, then:
```
.venv/Scripts/python scripts/align.py projects/<name>/audio/narration.wav projects/<name>/script.txt projects/<name>/words.json
.venv/Scripts/python scripts/voice_check.py projects/<name>/audio/narration.wav projects/<name>/words.json
```
Report the result in plain words: pace (the raw read is then sped up to the studio default of about 270 words per minute with pitch +4; see `lab/TEMPLATE.md`, "Pace"), pauses, any words the aligner could not hear, clipping or noise. The user decides whether to re-record. Never substitute a synthetic voice unless the user asks for a test.

- **Pauses too long** (median well over 0.36 s) is the usual fault of generated voices. Offer to shorten them: keep the original, run `scripts/tighten_pauses.py <in.wav> words.json <out.wav>` (it removes only silence), run `align.py` and `voice_check.py` again, and send the new file for the user to hear before approval.
- **If the user asks for a voice description** to design a similar voice in a text-to-speech service, read `references/voice.md`. Do not generate the voice yourself unless asked; it costs the user credits.

### 4. Characters ✋
Re-read the approved script and list every character and crowd it needs, with what each must show (who is the narrator, who belongs to which side, who appears at night). Write `projects/<name>/cast.json` (options in `references/catalogue.md`; hair by catalog ID, `assets/roblox/hair/README.md`; real Roblox Shirts and Pants by catalog ID, `assets/roblox/clothing/README.md`), then render the Blender cast sheet:
```
blender -b -P scripts/blender/world/cast_sheet.py -- out/blender/<name>_cast.png 50 projects/<name>
```
Old engine only:
```
npx tsx scripts/sheet-props.ts projects/<name> sheet.cast
npx remotion still src/index.ts CastSheet out/<name>_cast.png --props=projects/<name>/sheet.json --gl=angle
npx tsx scripts/sheet-props.ts projects/<name> sheet.faces
npx remotion still src/index.ts FaceSheet out/<name>_faces.png --props=projects/<name>/sheet.json --gl=angle
```
The cast sheet shows about five characters in a row; with more, write two `sheet.json` files (main cast, supporting cast) and render two sheets, or the back row is hidden. Before showing them, compare them with the target's characters using the checklist in `references/qa-and-learning.md` (section 1) and fix what fails: in particular, no character may wear the target hero's outfit (red jacket, white sleeves, brown trousers), and no two characters may share a colour once the warm night light is on them (yellow turns orange). Show the user the sheets with one line per character.

Also list what the script needs that the engine does not have (a prop, an effect, a set). Small things are data: the `props` effect makes boxes and cylinders, and `cloud` makes a personal rain cloud (`references/catalogue.md`). Anything bigger is engine work (`references/extending.md`): say so before the storyboard, not after. **One main character in every video; everyone else is new (zaiyh, 2026-12-09).** zaiyh is making a main character who appears in every video. Once it exists, its one spec lives in `assets/main_character/` (cast entry, Roblox exports, hair with catalog ID) and every project's `cast.json` copies that entry unchanged; never redesign it per video. Every other character, crowds included, is new for each video: never reuse an earlier video's cast. Until the main character exists, ask zaiyh for it at stage 4 instead of inventing one.

**Every video gets brand-new sets (zaiyh, 2026-12-09).** Never reuse an earlier video's set (parlour, classroom, town_square, office and any later ones belong to their videos). At this stage, list the sets the story needs and build each as a new world script in `scripts/blender/world/` (named for this video), listed in `MODULE` in `scripts/blender/storyboard.py`, kept Roblox-blocky (lessons, "Blender sets stay Roblox-blocky"). The helpers (`wkit.py`, `dressing.py`, `bloxy.py`) and Poly Haven props may be reused; the room, layout, palette and lighting are new. Show the user each set's still with the cast sheet. Plan the places with `lab/world-old-souls.md` (10+ places: full sets plus one-shot vignettes, each with its own light) and the story with `lab/story-old-souls.md`.

### 5. Beats and storyboard ✋
Three rules the user set after watching the first video; they apply to every shot:
- **Faces are alive.** Nobody holds one frozen expression: the speaker's mouth follows the words (`talk`), everyone blinks (automatic), expressions change on the word that motivates them, eyes look at things (`look`), and crowds have faces with a `mood` that fits the beat.
- **Movement is real.** Anyone who walks or runs travels across the ground (`to` / `path`), what belongs to them travels with them (`follow` on the effect), and the camera moves with them. Street crowds walk (`walk`).
- **No flat side-on staging with furniture between characters.** Use an over-the-shoulder shot, then a close-up, then a front two-shot with the table low in the frame.

A storyboard shows one frame per shot, so it cannot show any of this. For every shot with travel, a tracking camera or a restaged scene, also render stills at about 15 % and 85 % of the shot from `final.json` and check both.

Write `projects/<name>/story.json` (`references/story-format.md`, `references/catalogue.md`), applying every open lesson. Then:
```
npx tsx scripts/build-video.ts projects/<name>
blender -b -P scripts/blender/storyboard.py -- out/<name>_bboard 25 projects/<name> <set>     # once per set; log to out/logs/
.venv/Scripts/python scripts/board_sheet.py projects/<name> out/<name>_bboard out/blender/<name>_storyboard.jpg
.venv/Scripts/python scripts/qa_score.py frames out/<name>_bboard lab/target/profile.json
```
Write the shots with a small generator script for every story (helpers for scenes, camera recipes and actors; see `references/story-format.md`, "Long stories", and "Keeping usage low" above). The Blender storyboard runs set by set and already writes three-digit file names. Test stills of moving shots come from the renderer: set `RV_STILLS=1` and `RV_ONLY=<ids>` and run `scripts/blender/render_video.py` for that set.

This gives the beat table (`projects/<name>/beats.md`), a storyboard sheet with one frame per shot, and colour and detail scores for it. Compare the sheet with the target as described in `references/qa-and-learning.md` (section 2). Fix `story.json` and repeat until you would approve it yourself. Then show the user the storyboard sheet, the beat table and the scores, and say what you changed after comparing.

### 6. Project file ✋
**Sound effects first.** The hit and whoosh alone are too few. Read `sfx/usage.md`: it lists every sound in the studio's library and where the user wants each one used. Two kinds work together:
- **the user's pack** (pops, clicks, whooshes, a shutter, ticking, loading, money; no risers, no transition sound and no dings (`bell_pop`, `magic_shimmer`) (zaiyh, 2026-12-10: "I will not be using those no more")): the punctuation of the edit. Use them through the whole video, following the user's own instructions in that file;
- **story-world sounds** (rain, fire, thunder, crowds and whatever this story shows): if the library lacks one, list it in `projects/<name>/sfx_wanted.json` (start from `sfx/wanted_world.json`) and, **after the user agrees to the download**, fetch public-domain recordings:
```
.venv/Scripts/python scripts/sfx_fetch.py projects/<name>/sfx_wanted.json sfx
```
Read the names it kept: reject imitations and wrong sounds and fetch again with a better query (`--redo name`). Place the sounds with each shot's `sfx` list (`references/story-format.md`), preferably by rule from what is on screen (rain effect → rain layer, flames → fire layer, something appearing → its sound), then run `build-video.ts` again and mix:
```
.venv/Scripts/python scripts/mix_audio.py projects/<name>/audio/narration.wav projects/<name>/words.json public/audio/<name>.wav --sounds projects/<name>/sounds.json --sfx-dir sfx [--music music.wav]
```
**Music.** If the user gives a music file, pass it with `--music`; if they give a video, take only its audio first (`ffmpeg -i <video> -vn -ac 1 -ar 48000 projects/<name>/audio/music.wav`). It is looped or cut to length and placed 7 dB under the voice. Tell the user that the right to use the track in a published video is theirs to check. Without a file, a plain synthesised pad is used.

If the user gives a recording that holds many sounds, split it into numbered clips with `scripts/sfx_split.py <file> sfx/<pack>`, build them a page to play (the page must embed the audio; the app's file viewer does not play sound, so open it in their browser), and ask them to label the ones worth keeping. You cannot hear them: never guess what a sound is. Add their picks with `scripts/sfx_adopt.py`, which also rewrites `sfx/usage.md`.

You cannot hear the mix. Tell the user which sounds are where and ask them to listen. To change only the sound of a finished video, re-mix and attach it without re-rendering: `ffmpeg -i out/<name>.mp4 -i public/audio/<name>.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out/<name>_sfx.mp4`.
The project is now render-ready (`projects/<name>/final.json` + the mixed audio). Tell the user it is ready, how long the render will take (about 10 seconds of start-up plus roughly 0.15 seconds per frame), and **ask them to tell you to render on this computer**. In Blender a 2-minute video takes about 26 minutes at the default 16 samples, plus about 2 minutes to encode. Give them the command too:
```
powershell -File scripts/blender/render_all.ps1 -Name <name> -Sets <set>,<set>     # -> out/<name>_blender.mp4
```

### 7. Render
Run the command when the user says so, in the background, with quiet logs in `out/logs/`. To fix a few shots later, render only those (`-Shots <ids>`) and splice them in: `.venv/Scripts/python scripts/splice_shots.py <name> <ids>`. Send the user a phone copy under 30 MB (720 wide, about 1.8 Mbit/s). `qa_score.py` calibrates Blender videos itself (file names containing "blender").

### 8. Quality review
Follow `references/qa-and-learning.md` (section 3): timing check, measured score against the target profile, then a visual review with fresh eyes (a sub-agent if you can start one), then `qa_score.py log`. Report to the user: the final score, the previous videos' scores, the weakest categories with their numbers, and the frames you looked at. If the log prints **GOAL REACHED** (85 or more), say so first: the user asked to be reminded so the self-improving loop can be switched off.

### 9. Learn
While `lab/config.json` has `"self_improve": true`: write `lab/reports/<name>.md`, update `lab/lessons.md`, and build wrong defaults into the studio's engine as described in `references/qa-and-learning.md`. Tell the user what will be done differently next time.

## Rules that hold at every stage
- Characters hold still between gestures; the camera supplies the life with a push-in on nearly every shot.
- Faces swap on the word that motivates them; gestures start on a word.
- The caption baseline is at 71 % of the frame height: keep faces in the upper 45 %.
- Only two transitions exist: a hard cut and a whip pan.
- Every claim you make to the user about quality comes from a file you rendered and looked at, or a number a script printed. If a check was skipped, say so.

## What this skill cannot do
- 9 sets and 8 lighting looks exist (`references/catalogue.md`); a story has to be staged in those or the engine extended (`references/extending.md`).
- Three looks are calibrated against the target; the others may need per-shot `lookOverrides`.
- The narration is recorded by the user. Sound effects are two synthesised sounds (a low hit and a whoosh).
- The score measures style statistics plus a visual review. It is evidence, not proof of likeness.

## Reference files
| File | Read it when |
|---|---|
| `references/story-rules.md` | stages 1, 2 and 5: the mystery, twist and retention rules (they override the world-story shape) |
| `references/title-script-style.md` | stages 1 and 2: the measured style of the 10 samples |
| `references/titles-and-scripts.md` | stages 1 and 2: procedure |
| `references/script-rules.md` | stage 2 |
| `references/voice.md` | stage 3, when the user wants a voice description |
| `references/long-story-example.py` | stage 5: a complete generator for a 102-shot story (scenes, camera helpers, live faces, walking, crowds, sounds). Copy its helpers, not its story |
| `references/catalogue.md` | stages 4 and 5: characters, expressions, gestures, sets, looks, effects, sound, camera recipes |
| `references/story-format.md` | stage 5 |
| `references/qa-and-learning.md` | stages 4, 5, 8 and 9 |
| `references/troubleshooting.md` | first-time setup; a command fails; a shot looks wrong |
| `references/extending.md` | the story needs something the engine lacks; building a lesson into the engine |