# HANDOFF: My Little Brother Always Falls Asleep First 😴

Written 2027-01-01, near midnight, for the Claude that carries on at zaiyh's 32 GB PC. Read all of this page before you touch anything.
It explains and points. If it disagrees with `workflow/` or with zaiyh's newest words, they win. What is true right now: section 4, then the last entries of `state.md`.

## 0. The one thing you may not skip: references beside our pictures
zaiyh, at this handover: "I just want you to make sure he goes through the references and knows to put them together with the pictures."

**Before you build or pose a shot,** open its reference picture and write one line on what makes it work. **After,** put our picture under it, open the result, write down the differences, fix them, and look again. **Before a send,** every shot in it has its side by side, opened by you. A shot without one is not finished, whatever the checks say.

```
.venv\Scripts\python.exe projects/asleep-first/studio/beside.py --ref s15 s19            look at the references first
.venv\Scripts\python.exe projects/asleep-first/studio/beside.py --still <picture> s19    one still of ours under its reference
.venv\Scripts\python.exe projects/asleep-first/studio/beside.py clip/<folder> s5 s8      recorded frames under the reference
```
The pictures land in `out/asleep-first/beside/`: reference on top, ours below, first, middle and last frame. Open them one by one. How to judge them, and which reference to take for which place: section 6.

## 1. The job in one minute
- A Roblox story video for YouTube, vertical, 1080x1920, 30 fps, **91 shots, 122.2 s (2:02), 412 words**.
- zaiyh directs and is the only one who says yes. You do the work and find your own mistakes before they do.
- There are five stops: script, rough cut, **first clip (we are here)**, draft, final.
- The first clip is s1 to s14, frames 0 to 466, 15.57 s. zaiyh saw version 1 and answered: **"Fix all the weak spots."** That is not a yes. `v1_yes` in `gates.json` is empty.
- **The next thing zaiyh gets is version 2 of that clip.** The other 77 shots are not acted to the finished standard before they say yes.

## 2. Read these first, in this order
Do not skim, and do not work from memory or from a summary. Most of our rejections came from a rule that was written down and not read.

| # | File | What it gives you |
|---|---|---|
| 1 | `CLAUDE.md` | what the vault is, what never goes in the public repo |
| 2 | `workflow/RULES.md` | the 15 rules, one page |
| 3 | `workflow/MASTER.md` | **the master prompt.** The one workflow: steps, stops, cards, briefs, the loop inside every job |
| 4 | this page | the project |
| 5 | `projects/asleep-first/state.md` | where we are. Its top lines are older than its bottom lines |
| 6 | `projects/asleep-first/zaiyh.md` | everything zaiyh said about this video, word for word |
| 7 | `projects/asleep-first/gates.json` | the approvals, quoted |
| 8 | `workflow/stages/06-shots.md` | the stage we are in |
| 9 | `workflow/start-kit.md` | lessons from the last video, and the traps that come back |
| 10 | `workflow/mistakes.md`, rows M08 to M27 | the mistakes that kept returning, and what stops each |
| 11 | `workflow/rejections.md`, at least the top ten | what zaiyh turned down, why, and the change that followed |
| 12 | `workflow/rejected-models.md` | models never to use again |
| 13 | `projects/asleep-first/story.md`, `script.txt`, `look.md`, `PLACES.md`, `PROPS.md`, `shots.md` | the story, the look, why each object is there, and the 91 cards |
| 14 | `projects/asleep-first/ROUGH.md` | the studio commands and helper functions |
| 15 | `workflow/send.md` | before anything goes to zaiyh |

Search when needed: `workflow/engine.md` (Studio traps), `workflow/decisions.md` (what zaiyh has settled), `workflow/recording.md`, `workflow/learning.md` (after a no), `workflow/proof.md` (what is proven and what is not).

**The old master prompt is history.** `lab/MASTER-PROMPT.md` was replaced by `workflow/MASTER.md` and sits in the archive. Never follow a rule found in `archive/`, and never load the "blocky-3d-story-video" skill or the personal copies of "script-rewrite" and "fight-scenes-animations-vfx".

**Skills.** `scene-match` comes first for every set, hard shot, light and face. Then the one for the job: `camera`, `lighting`, `set-building`, `materials`, `characters`, `animation`, `physical-contact`, `vfx`, and `edit-and-sound` for the draft. Load it before the job starts.

## 3. What happened so far

**The idea.** zaiyh picked it from three: "Let's do 3 make sure we have a good use of props through out the story". Length may go past 1:30 when the script is better for it.

**The story.** In this town the first one asleep in every house forgets someone they love by morning. Max is proud: 200 wins over his little brother Gus. Gus makes him wear a name badge and Max hates it. He rips it off and sticks it on the dog, the dog chews it open, and a list falls out: "People I still know", with everyone crossed out except Max. Gus has lost on purpose every night so Max never has to. Max then makes himself fall asleep first. In the morning he still knows Gus. The person he forgot is their mom, making pancakes: "I just call her ma'am."

**What the pictures must do:** the viewer knows the lady in the kitchen is Mom before the boys fail to. Same hair, same blue nurse clothes, same face at s9, s23, s24, s88 and s91. Miss that and the last line is lost.

**The story prop is the orange badge:** on Max (s25), on the dog (s31), chewed open (s39), GUS written on it (s73), pinned on upside down (s74), turned the right way (s83). Bright orange belongs to the badge and nothing else. The full prop table is in `story.md`.

| Step | Result |
|---|---|
| Script, version 3c | locked: "Alright let's lock in the script..." The words, the props and the title do not change without asking |
| Song | "Let's go fallen down" |
| Voice | made, 122.2 s, 203 words a minute, `audio/asleep-first/narration.wav` |
| 91 shot cards | `shots.md`, checked by me only, not seen by zaiyh |
| Rough cut | passed: "FIX IT THEN  CONTTINUE". Plain stand-ins on purpose; every person, hair and background gets rebuilt |
| Cast | 20 people in `studio/cast.luau`: real Roblox bodies, catalog hair and clothes, drawn faces |
| Places for s1 to s14 | finished. On the street and the chalk wall: **"Yeah, I like this detail. Continue."** |
| First clip, version a | failed our own check (jumps between frames, white burn). Not sent, fixed |
| First clip, version b | sent as `Asleep First V1.mp4`: "Fix all the weak spots." |
| First clip, version c | the weak spots reworked, see section 4 |

## 4. Exactly where we are
**Version c is the best clip: `out/asleep-first/clip/asleep-first_clip_s1-s14_c.mp4`** (467 frames, 15.57 s, voice under it; frames in `clip/rec5`). zaiyh has not seen it. All checks pass on it. `flicker_check` says LOOK, and its sheet shows only moving edges and lit windows. The helper opened all 14 shots. The main chat opened s5 s6 s8 s9 s10 s11 s12 s14, in small pictures only. **Nobody has watched it play or heard it.**

| Shot | Since version b | Still weak |
|---|---|---|
| s5 | garden window, lit archway with coats, height chart | her near sleeve is a big yellow block; the light is even |
| s6 | his face is clear, shiver and ice stayed | one foot is very large in front of the tub |
| s8 | the wife is whole above the drums with big swings, the cat crosses, the ice flies | the bass drum is the biggest shape in the picture |
| s9 | Mom kneels and kisses Gus's hair, both faces seen, he throws his arms up | her near arm and shirt burn white at frames 277 to 284; Max gets no kiss |
| s11 | tall night window and pictures instead of ceiling | the lower third is empty floor, the move is gentle |
| s12 | fist beside the face, mouth clear | the chalk tip starts just short of the stroke |

Not touched, and plain beside its reference: **s10**, a bare hill with a small flat town under it.

**One fix is saved but not recorded:** in s9 two lights now fade as Mom stands, so the arm no longer burns white. So the next recording is version d. What is still weak in the table gets fixed first, then it is recorded once.

**The place:** saved 2027-01-01 23:55. A copy is in the private repo (section 7).

## 5. The quality zaiyh wants
This is the part that decides whether the work is accepted.

**The bar:** our frame beside the reference's frame of the same kind feels like the same film, and every difference left can be named. A script that says PASS only means nothing is broken. It never means the picture is good.

**Quality comes before speed.** zaiyh, when I offered faster ways: "Nope we will not ruin quality to push content faster that will not help me grow proceed as normal". Never offer fewer places, reused towns or less on screen. Long production is accepted. Speed comes from better tools and no double work.

**What has been liked, so aim there:** the detail of the s1 street (boards, brick, shutters, flower boxes, porch lamps, grass) and the s12 chalk wall (real chalk, wood frame, panelled wall). Open `out/asleep-first/places/01_street_s1.jpg` and `02_stairs_s12.jpg`. Every new place is built to that level.

**What has been turned down:**
- "everything is like bland": bare walls, one flat material, plain floors.
- "it looks like Blocky Studio": hair made of blocks and balls, blank clothes, people built by hand.
- F Class, the whole city: smooth painted plastic, the same five houses repeated, pale light with hardly a shadow.
- F Class, the parents' room: one flat light and an empty blue window: "You know that's not acceptable quality."

**What goes where:** props and models are made in Blender. People and backgrounds are made in Roblox Studio with real bodies, catalog hair, real materials and real light.

**Every shot must pass these before it is called done:**

| | Question |
|---|---|
| Story | Would a stranger with no sound and no card see what the card says must be seen? |
| Face | Is the face clear of hands, hair, props and the picture's edge, and is the feeling readable at phone size? |
| Light | Is the person brighter than the room? One main light from a side, real shadows, darker edges? Nothing burnt white? |
| Depth | Is there something near the lens, the person, something behind, and a place beyond the window or door? |
| Detail | Does every wall, floor and prop have a real surface and a reason to be there, with the middle left free? |
| Acting | Does the body show the feeling, with a second thing and the world also moving, from the first frame? Is there one clear action, then a hold? |
| Feet and hands | Are feet on something, not sliding? Are hands really on the thing they hold? |
| Camera | Is it the size on the card, with the move on the card? Are wides really wide, the person 20 to 35% of the height? |

Emotion is carried by what people do, not by the voice and a camera push. When a line does not need its room, the shot goes somewhere beautiful with a far view (the hill, lake, square and clouds are already on the cards).

**A fault you can name is fixed before the send, not listed in it.** That is the lesson of V1: I sent six weak spots I already knew about, and the answer was to fix them all. If two tries fail, change the approach, and only then name what is left.

**Notes from zaiyh's other computers.** They reached this PC only at the handover, so the work so far was done without them. After step 3 of section 7 they are in your memory folder. Open these in full before acting or building, and hold s1 to s14 against them too:
- People: `faces-must-act`, `faces-with-character`, `calm-acting-builtin-walk` (no flying arms), `feet-never-slide`, `characters-must-move`, `roblox-avatars-not-built`, `roblox-assets-as-studio-wears`.
- Places: `sets-big-detailed-worlds`, `old-souls-check-every-set`, `real-room-layouts`, `props-layout-effects` (flat empty wides are a no; one effect with a cause), `fine-details-every-shot`, `models-from-references`, `particle-fire-smoke`.
- Camera and look: `angles-not-straight-on`, `camera-height-proportions`, `old-souls-quality-bar`, `per-set-grade`, `say-if-not-old-souls`, `gate-numbers-vs-eye`, `finished-shot-per-place`.
- Sound and finish: `music-never-stops`, `progress-low-final-high`, `no-text-thumbnails`, `keep-frames-until-final`.
- Working with zaiyh: `always-give-etas`, `straight-answers`, `detailed-prompts`, `send-update-photos`.
Some are older than the workflow. Where a note and `workflow/` disagree, the workflow wins, and zaiyh's newest words win over both.

## 6. References: how to use them
zaiyh asked "And have you put these next to the reference clips?" and I had only done it for one place. So now it happens for every shot, before every send.

1. **Where they are.** `library/references/index.md` describes each one (R01 to R60). The pictures come from the PRIVATE repo, `out/ref/`. `brief.py` cuts the right ones into `out/asleep-first/briefs/refs/`. The reference column of each card names its R-number.
2. **Open the picture before you build or pose.** Say in one line what makes it work: lens, angle, size of the person, where the light comes from, how dark the darks are, what is near and far.
3. **Judge light only against a reference lit the same way:** night beside night, daylight beside daylight. Another one may still help with layout.
4. **Put ours beside it, same size, and write the differences, biggest first.** Fix them all, look again. Three to five rounds is normal. Light and colour get rounds of their own.
5. **Numbers help, eyes decide.** F Class matched brightness numbers and the city was still turned down. Look at surfaces, shadows and depth.
6. **Technique only.** Never copy the reference's story, people, sets or props. R50 to R60 are our rejected shots: learn from them, do not aim at them.
7. **The card's reference is not always lit like our shot.** I found this at the handover: s5 is daylight and its R19 is a night alley; s8 is night and its R12 is a map by day; s11 is a lamp-lit room and its R27 a forest by day. Use the card's reference for what people do and how the shot is framed, and add one from this table for the light. These are my picks from the index, not tried yet: open them first, and take a better one if you find it.

| Our place | Look at these for light and depth |
|---|---|
| STREET and HILL by night | R01, R03 (first frame: the city), R06, R19 |
| LIVING, STAIRS, HALL, BEDROOM by night | R26, R15, R25, R08 |
| Kitchen and breakfast by day, SCHOOL | R07, R22, R16, R28 |
| STREET and LAKE by day | R21, R11, R27 |
| SQUARE at sunset | R36 |
| LOST, one rose hue | R35 |
| DREAM, CLOUDS | R37 for the dark, R11 for the far view |

8. **Cards whose reference has no picture,** because it is one of our own earlier videos (R39 to R49) or `own:`: s6 s12 s14 s18 s20 s26 s28 s31 s33 s37 s38 s39 s40 s52 s54 s60 s61 s69 s72 s73 s84 s86 s87 s89. They are NOT excused. Find the nearest entry with a picture (R01 to R38), by action and by light, and give it to the tool: `s12=R07`. Write your choice in `notes.md`.
9. **Show zaiyh the side by sides too.** Send a page of them with each new place and with the clip, and name what still differs.
10. **Never put a reference frame, or a side by side with one, in the public repo.**

Where ours was still behind at the last full comparison (version b and before): light too even and too little depth, worst in s10, s9, s5 and s11. Watch for the same in every new place. s6 and s12 name no fitting reference; the one for s14 (R49) had no picture, so s14 was never compared.

## 7. Setting up on the new PC
**One PC writes to this video at a time.** The old PC stopped writing at 23:55 on 2027-01-01. Its window stays open, untouched, only until your three test stills match.

1. In the vault: `git pull`.
2. If `out/ref` is missing: `git clone https://github.com/zaiyh/zaiyhsvault-ref.git out/ref`. If it is there: `git -C out/ref pull`.
3. `.venv\Scripts\python.exe scripts/sync_memory.py` brings over the notes about how zaiyh likes to work. Read them all.
4. Write `asleep-first` in `.claude/live_video.txt`, or the hooks show another video.
5. Put the place file where the scripts expect it: unpack `out/ref/handoff/asleep-first/asleep-first.rbxlx.gz` (the README beside it has the command, and the clips and pictures are there too) to `projects/asleep-first/studio/place/asleep-first.rbxlx`. It was not saved to the Roblox account, because this copy is complete. The window must be named `asleep-first`, because every script finds it by that name.
6. **The props will be missing at first. That is normal:** models pushed from Blender live only while Studio is open. Run these one after another:

```
.venv\Scripts\python.exe projects/asleep-first/studio/push_kit.py
.venv\Scripts\python.exe projects/asleep-first/studio/build_world.py HILL SQUARE LAKE
.venv\Scripts\python.exe projects/asleep-first/studio/build_world.py CAST
.venv\Scripts\python.exe projects/asleep-first/studio/build_world.py STREET HOUSE OTHER
```

7. **Prove this PC makes the same picture before recording anything.** Take stills of s1, s9 and s12 and hold them beside the same moments of the newest clip: same light, same colours, same hair, no missing props. Different light usually means Studio's quality level or graphics settings. Recording needs quality 21 and DSR size (`workflow/recording.md`).
8. Needed there: Git signed in to GitHub, Python `.venv`, FFmpeg, Blender, Node, Roblox Studio signed in with its MCP plugin, Moon Animator.

## 8. What to do next, in order
1. **Finish the first clip.** Start from the "still weak" column in section 4, and s10. Open all 14 shots as first, middle and last frame, and s8 and s9 frame by frame. Put the changed ones beside their references and beside version b. Fix what you can name.
2. **Record once** as version d (the s9 light fix is not in version c), then run every check again on that exact file. No other chat may use Studio during it.
3. **Send it as `Asleep First V2.mp4`** the way `send.md` says, with one question: is it a yes?
4. **On a yes:** the exact words go into `zaiyh.md` and `v1_yes`. On a no: top of `rejections.md` first, then the fix.
5. **Meanwhile, and without waiting,** build the places for s15 on to the approved detail. Send a still of each before its shots are acted:

| Place | Shots | Now |
|---|---|---|
| KITCHEN, night and morning | s15 s36, s88 to s91 | plain room |
| BEDROOM, night, memory, morning | s19 s20 s51 s54 and most of s56 to s85 | plain room. It carries the turn of the story: start here |
| BATH | s26 | stand-in |
| SCHOOL hall | s27 to s29 | stand-in |
| LOST (one rose hue) | s21 s22 s42 | stand-in |
| SQUARE, LAKE | s17, s30 | rough; s17: Kid2's feet are .5 above the ground |
| DREAM, CLOUDS | s66, s67 | rough |
| HALL, STREET by day | s23 s24, s79 | built for night; morning light still to make |

6. **Act s15 to s91 after the yes,** scene by scene, hardest first: s74 and s77 (the badge onto Gus, "Night, loser"), then s39 (the dog), s73 (writing), s61 (feet in ice), s84 (the hug). One scene passes before the next is staged.
   Weak in the rough cut, so watch them: s57 (Gus's mouth small), s77 (Max's face cut at the edge), s91 (Max half cut by the door, Mom small).
7. **Draft (STOP 4):** the whole film moving, with music, effects and captions. One song that never stops and never dips, no birdsong or background beds, only sounds of things we see.
8. **Final (STOP 5):** 1080x1920. It ends on the last word, with no tail.

**Needed from zaiyh before the draft:** the full "Fallen Down" file (only a 72 s cover is here) and the rights to use it, a known claim risk.
**To ask once:** in line 1 "asleep" may sound like "to sleep". Nobody has listened by ear.

## 9. How the work is done
- **The main chat talks with zaiyh** and keeps `state.md`, `zaiyh.md` and `gates.json`. It does not build scenes.
- **Every job goes to a fresh helper with one brief** from `scripts/brief.py <video> <job> <shots> --goal --done --extra`, at most about 20 shots. Give it the tools and information it needs; that is the main chat's job. A second brief with the same job and shots overwrites the first.
- **One helper in Studio at a time for this video.** Blender work can run beside it. With 32 GB a second Studio window for another video should fit; check memory before recording.
- **Open the pictures yourself** when a helper says it is done, and rerun its checks. A report is not proof.
- **Record only through** `sync.py` and `record.py`. `--from` and `--to` are frame numbers, and `--to` is left out.

```
.venv\Scripts\python.exe projects/asleep-first/studio/sync.py scripts/roblox/record.py projects/asleep-first/studio/Shots.lua out/asleep-first/clip/<new folder> --from 0 --to 467 --check-only
```

- `--check-only` can pass while `qa_report.txt` still has FAIL lines. Read that file too.
- After recording: `video_check`, and `flicker_check` with its sheet opened.
- **Never change a check, its limits or its results to make something pass.** `checks.json`, `checks.log` and `shot_mix.txt` are written by scripts and never edited. The hook lists a waiver for this video. zaiyh's words there were about something else, so do every check.
- Many rebuilds fill the memory (11 GB seen, then captures time out): save, close and reopen Studio before recording.
- Never touch, save or close another video's Studio window.
- Every change is committed by path, pushed, and saved in Graphify with `remember`. Other chats work in this folder.

## 10. Talking with zaiyh
- Short, plain, honest. Answer the question first. Biggest fault first. One question at most, at the end.
- Say what you looked at yourself and what nobody checked. So far nobody has watched this clip play or heard it except zaiyh.
- zaiyh wants to see work at every stage, and does not want to be asked about things you can decide. Ask about money, a story change, or a change to something approved.
- Give times as clock times, honestly. Said so far: draft Saturday evening January 2, finished late Saturday night. Fixing the first clip has taken longer than planned, so check that again before repeating it.

## 11. The first message to paste on the new PC
```
Using zaiyhs vault, carry on with the video "asleep-first". Run git pull first. Then read projects/asleep-first/HANDOFF.md from start to end,
and every file in its section 2, in that order, before you touch anything. Do the setup in section 7, and prove with stills of s1, s9 and s12 that
this PC makes the same picture. Section 0 is the most important part: open the reference for every shot before you build it, put our picture
under it with beside.py, and fix what differs before I see it. Show me those side by sides. Quality as in section 5. Then tell me in a few lines
where we are, what you will do first, and when I will see the next clip.
```
