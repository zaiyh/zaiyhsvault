# Audit of the old workflow (2026-12-26)

Read from `zaiyhsvault` (main, around ebcd1dda). Paths are vault-relative. Short names: L = `lab/lessons.md`, MP = `lab/MASTER-PROMPT.md`,
S0-S8 = the files in `lab/stages/`, OSN = `lab/stages/old-souls-numbers.md`, RM = `lab/recurring-mistakes.md`, N(video) = `projects/<video>/notes.md`.
Method: documents, code and logs were read. No check, hook, recording or Studio was run, and I judged no pictures myself. (guess) marks a guess.

**Root causes**
1. The checks measure pixels. None asks "does this picture show what its plan row says", and the maker judges its own stills kindly (L:27).
2. Rules reach the work late or not at all (section 7).
3. Many shots, sets or faces are built before one hard sample passes. Then the same approach is nudged instead of changed.
4. Each incident added a rule. Nothing was removed, so active files contradict each other, and a gate that never passed taught overriding.
5. Enforcement has holes, and running over time never forces a change of approach.

## 1. Recurring failures

| Failure | Videos, dates | zaiyh (or the reviewer) | Rule that existed | Why it did not stop it |
|---|---|---|---|---|
| Picture does not show the line: blocked hands, hidden faces, prop unclear | Back Row 12-15 (L:538), Streetlight (L:161), Memory Shop 12-26 (L:8), Class Photo 12-26 (L:18) | "What can we do to get these shots done correctly the first time?" Reviews: 45, 45; 40, 45, 50 | N(one-more-second):199-212, every shot shows the action its words name; S6 after L:22 | Rule sat in one project's notes. No check measures it. Own stills judged too kindly (L:27). Poses nudged for three rounds (N(memory-shop):215-218) |
| Bland or part-built props | Royals (L:1389), Back Row 12-15 (L:548), Shield Summon 12-15 (L:522), One More Second (L:286), Streetlight (L:151) | "0 detail"; "very, very bland" | S3:91, real models for named objects | Checked late. look_check averages the frame, so flat clothes passed (L:550). Repeated one day after it was written (L:524) |
| A set, not a world | Liars Blue 12-09 (L:745), Royals (L:1363), Streetlight x4 (L:210-244), One More Second (L:286) | "Ours just feels like a set"; "houses need to be lined up like a regular neighborhood" | L:1363; `world-old-souls.md`:30-45 | Study not named in MP. Layout not shown before building (L:117) |
| No wides, too close | Liars Blue (L:784), Name Bell, Star Gap (paper 18%, real 9%, S7:15), One More Second 0 of 59 (L:431) | "It's like you don't listen to the guides ahead" | Shot mix in OSN | Paper was measured, not the staged camera. shot_mix came afterwards |
| Too little movement | Royals (L:1439), Well (L:702), Back Row 52% (L:555), Shield Summon 68% (L:491), Memory Shop 86% (L:76), Class Photo 70/72% | "let's try to up our movement going forward" | S4:19, every shot has an action | video_check passes at 70% while his target is 100%. Measured after recording |
| Grain, smear, soft picture | Well (L:700), Star Gap (L:656), Memory Shop (L:83) | "super grainy effect" | `old-souls-deep-look.md`, smooth materials | Not read (L:86). The blur hid the grain from the check. Stage 3 asks for both looks (section 3) |
| Hair: scalp, add-ons, two colours, over the eyes | Sky Drill (L:1451), Back Row (L:621), Shield Summon x2 (L:502, 517), Eyes Down (L:478), Memory Shop (L:96) | "his hair looks bad. Fix it." | L:519, look from the back and side | Checked front-only or full-body, too small to see. No tool |
| Faces faint or wrong for the moment | Back Row (L:678), One More Second (L:445), Memory Shop (N:211-212) | "I want the emotion ... expressed on their face" | S4:73 | Not judged at real shot size. A missing face name silently keeps the last face (RM:26) |
| Walls flicker | Shield Summon x2 (L:495, 502), Streetlight (L:133) | "fix the back wall that keeps glitching" | L:498 | Stills cannot show it. The scan ran late, once on another video's set (L:49) |
| Lens inside things, blank frames, late cuts | Well (L:693), Eyes Down (L:466), Shield Summon 731 blank (L:510), Streetlight 27 late cuts (L:119) | "extremely laggy and buggy" (Well) | L:695, check the whole move | One frame per shot was checked. cut_scan is in no hook |
| Too dark or badly lit | Star Gap (L:656), Class Photo hall (L:54), Memory Shop (L:8) | "you can't even see anything in most characters"; "not warm enough" | L:662; S3:88 | Brightness was measured, not "does the lamp light this room". Grade tuned for a light fault (L:58) |
| Sound: risers, clicks, quiet music, glitches | Royals 5 rounds (L:1426), One More Second (L:396-409), Streetlight (L:103, 125), Raffle (S8:33) | "I don't care for the risers you added" | L:817, no risers | Only file names were checked, not the sound (L:127) |
| Known fault sent, or a false claim | Star Gap (L:656), cookbook clip (L:645), Class Photo hall (L:54), Memory Shop "unchanged" (L:39) | "you knew it was off, and you just sent" | send-check | Fails were overridden or nothing measured the claim |
| Steps skipped, approved things changed | Back Row (L:562, 613), One More Second (L:409-424), Class Photo (L:65), Memory Shop (N:8) | "there should be hooks set in place for you not to skip anything" | MP order, S0 | Hooks not loaded in that chat (L:68). Long recording cut into pieces under 450 frames (L:417) |

Class Photo is the clearest case. Its plan failed paper review five times (N:39-106) and got plan_yes. V1 staging then departed from the plan rows without asking (N:150).

## 2. What works (keep)

| Keep | Evidence |
|---|---|
| Locked Adam voice, +3.5 semitones, ~205 wpm, voice_check | N(star-gap):10; pace in L:356 |
| studio_rec frame by frame, raw once, graded after | L:198-200; replaced the live recorder that froze (L:697) |
| Tested walk and run | "Great. It looks awesome." N(one-more-second):11 |
| One approved body for the whole cast | L:617 |
| Catalog clothes, hair and meshes; Meshy for gaps | S4:6; S3:94 |
| Own light, mood and grade per set | S3:24; N(one-more-second):264 |
| approved_check, cut_scan, zfight scan, sound_match | Leftover bike 19.1% vs 1.8% (L:43); 27 late cuts; 1,665 overlaps (L:133); encoder glitches (L:103) |
| shot_mix on staged cameras | Finds what paper hides (S7:15) |
| Reviewer with the plan and an approved clip | Failed the clips he rejected (L:50-53) |
| Changing the setup, not the pose | N(memory-shop):226-228; partial, the six tests still scored 45 (:231) |
| Showing him one sample early | V1s for One More Second and Memory Shop were approved after focused fixes (L:76-93) |
| Wickham, Tern Bay, prop and action libraries | Reused across videos; cast from approved masters |
| Asking all questions in one round | "Yes to all", N(memory-shop):18 |

## 3. Contradictions between active docs

| Side A | Side B | Newer evidence from zaiyh supports |
|---|---|---|
| S3:8-9 real materials, never all-smooth plastic | S3:10-13 smooth paint, SmoothPlastic, no speckle | B (12-26, grain rejected) |
| `prep-done.md`:28-33 frozen grade, don't edit | S3:88-90 gain and mid 1.0 | B (his pick) |
| S5:25 lens low, close, wide-ish | `prep-done.md`:7-9 and `library/camera/README.md`:22 level, tight lens | B (memory: camera-height-proportions) |
| S5:26 slightly up, never looking down from a corner | `camera-old-souls.md`:38 often high 3/4 looking down | Open: choose per shot type |
| Camera README:22 roll at most 1.5 deg | S5:91 action beats roll; OSN:33 ~5 deg on 20% | B |
| S5:65 camera within 5% of his; S5:91 stronger moves | S5:93 more movement from people and world, not zooms | B (12-26) |
| S5:31 each 2 s line gets 2-3 angles; S5:90 0.9 shots a second | S5:39 hold 2-2.8 s on 6-10 turning lines | Holds (his "slideshow" note, S5:34); the rate is open |
| L:425, S7:78 one fix round, then show him | MP:52 two; S3:50 three tries; MP:26 three reviewer rounds; L:60 never ask him to accept missed numbers | MP and L:60. State one number |
| S3:102, S3:104, S5:40, L:313 many things to send him | MP:40-44 three approvals | MP ("Yes, 3 approvals") |
| `well-v1-dont.md`:22, S7:22-24 reviewer: paper and stills only | MP:24, `qa-reviewer.md`:65 judges movement. Its :27 still says read well-v1-dont | MP |
| `qa-reviewer.md`:8 zaiyh only watches the final video | MP:40 three approvals | MP |
| send-check:9-10 yes/no by numbers within 5% | MP:23 numbers can pass bad pictures | MP; keep his yes/no line |
| S6:16 never record twice | S7:35 whole draft, then S8:7 whole final | S6 (guess: he objected to time) |
| S8:7 ~1 s a frame; MP:121 30 min to 1 h | L:195-196 2.1-2.8 s raw, 6.5 s graded in the recorder | L |
| S8:34 hold ~2.5 s | Swipe study:24 try ~1 s; L:358 liked a 0.3 s fade | S8 until he answers |
| script-rewrite SKILL:35 no world set-up first | Swipe study:22; Streetlight must start "In this town" (N:4) | His must wins per video |
| S8:33 one song | N(streetlight):43 and N(memory-shop):23 two-song swap | S8 (12-26). Memory Shop's approved two songs need his word |
| L:668 pitch every voice | N(name-bell):28 never pitch-shift | L (12-14, later) |
| `pacing.md`:15 no establishing wide on frame 1; :33 60-80 s | S1:54 event with the world visible; S1:27 length per video | S1 |
| S3:65 Studio mesh tool first | S3:94 Meshy; `studio-research`:24 background clutter only | Catalog, then Meshy |
| S3:76 never reuse a room | MP:20 reuse the library | Both: reuse kits and props, not rooms |
| L:3 history, not required | S0:40 read its 17 points first | Move the points into stages |
| `CLAUDE.md`:36, MP:74 use the fight skill | The skill still gives Blender commands; Studio is the only engine (`CLAUDE.md`:30) | Studio |
| `CLAUDE.md`:44 "see the skill"; :34 Star Gap in progress | :28 skill retired; N(star-gap):59 uploaded | Stale lines |

Stale pointers: the stage files' "(lessons.md line refs)" are ~683 lines out because lessons grows at the top. S1:44 "(56)" is now L:739; S8:55 "(134)" is L:817; S3:78 "(680)" is L:1363. L:3-4 still promises these references. `camera-old-souls.md`:4 gives the wrong script path. S0:22 points to the scrapped Well.

## 4. Checks and hooks

| Check | What it really measures | Real cases | Called by | Verdict |
|---|---|---|---|---|
| look_check | Whole-image sharpness, detail, brightness, black | Passed Class Photo V1 twice, grainy Memory Shop V1, flat clothes, a coat turned violet (L:24) | send_gate, session_brief, waivers, tune_fast, grade_frames, look_metrics, texture_check | IMPROVE: per set, warning only |
| tune_check | 14 light and grade numbers | Caught the Class Photo hall. **0 passes in 270 logged runs** on five earlier videos; 11 of 14 on its own reference (`prep-done.md`:31) | session_brief, waivers, studio_rec, tune_* | IMPROVE: diagnosis on raw stills, not a gate |
| look_deep | 40 look measures | Never closed the gap alone | ref_compare, tune_* | KEEP as diagnosis |
| texture_check | Fine texture | Rated the rejected clip better (L:48) | none | RETIRE |
| overlap_check | Bodies and lens inside things | Catches real faults; missed some (L:466); left 65 props behind, now fixed (L:41) | rec_gate, send_gate, waivers | KEEP |
| tech_check | Rigs, joints, faces | ~140 passes, 4 fails | rec_gate, send_gate, waivers | IMPROVE: add hair and face-name checks |
| shot_mix | Staged size vs plan | Useful at staging; passed tiny subjects in Class Photo | rec_gate, send_gate, session_brief, waivers | KEEP; add subject size |
| video_check | Freezes, pops, motion, shot length | Caught Back Row motion; Star Gap shipped on a FAIL | send_gate, waivers, cut_scan, grade_frames | IMPROVE: motion line vs his 100% |
| approved_check | New frames vs the approved clip | Caught the leftover bike | send_gate, waivers | KEEP |
| zfight_scan/fix, flicker_check | Overlapping faces, flicker | Good; once run on the wrong set | send_gate (zfight) | KEEP; name the set |
| cut_scan | Late cuts | Found 27 | no hook | IMPROVE: run before the long recording |
| reach_check (Memory Shop only) | Hand to prop distance | 20 of 58 shots off | none | IMPROVE: move to shared scripts, set a pass line |
| voice_check, sound_match, phone_mix_check | Voice, encode, phone mix | Working | session_brief; send_gate | KEEP |
| plan_count, plan_page, shot_times, retime_shots | Plan counts and timing | Working | plan scripts | KEEP |
| script_check | Word and pace ranges | Stale (SKILL:95-97) | script skill | IMPROVE |
| review_sheet, review_record | Sheets; verdict from the report | Miscounted 4 critical, 40 major (N(memory-shop):216) | send_gate | IMPROVE the parsing |
| tune_search, qa_check, studio_vrec, pitch_voice, look_metrics | Older versions | vrec failed on Well, then was reused on Back Row (L:571) | tune_fast imports tune_search; studio_rec, tune_apply and tune_check also name it | RETIRE after clearing those references |

| Hook | Hole found in the code | Verdict |
|---|---|---|
| session_brief | `past_mistakes()` reads the digit from any "digit-letter". In `6-v1-first-scene.md` it matches "6-v" and "1-f", so it prints the stage **1** script mistake. Class Photo's real brief did this on 12-26, after two 45s. RM has no row for stage 2 or 6 | REBUILD |
| rec_gate | Sees only commands naming `studio_rec.py`. Before v1_yes every run up to 450 frames is free (Class Photo used ~811, L:29) though MP:92 says shared | IMPROVE |
| send_gate | Covers one send tool. Stills of older videos pass (L:69) | IMPROVE |
| guard | Protects the checks file and waivers; gates.json stays writable by Claude, so approvals are on trust | IMPROVE |
| checklog | Fresh means newer than the shot file; set, cast or light changes do not expire a result. One result per check, target not compared. 13 videos in `BEFORE_DIRECTIVE` (:57) skip the strict gates; no video has yet been recorded under them | IMPROVE |
| zaiyh_says, waivers | Twice logged false waivers (N(memory-shop):145, N(class-photo):143), since tightened. zaiyh_says is only in the vault's settings, not the parent folder's | KEEP; register in both |

## 5. Where the hours went

| Video | Recorded time | Main causes |
|---|---|---|
| One More Second | 42 h vs ~4 (L:409) | Shot sizes unmeasured, no storyboard, scenes re-recorded, two look searches |
| Streetlight | ~30 h vs 4 (L:116) | Town rebuilt, script 3.4 h vs 0.5 (N:38), first scene 3 h 43 vs 0.5 (N:225), scenes recorded twice at up to 6.5 s a frame |
| Class Photo | Brief said 31 h elapsed (not work hours), V1 not approved; plan 4.1 h (N:14) | Five plan reviews, light fixes, V1 three times |
| Memory Shop | ~37 h elapsed (my estimate); plan 4.6 h (N:59) | 63 shots staged before one hard kind passed (L:12) |
| Back Row | ~22 h elapsed (estimate) | Cast patched for 1.5 h (L:602), 197 tune_check runs, re-recording |
| Star Gap | Total not recorded; "way too much time" (L:685) | Measured after recording; 8 shots redone |
| Well | Seven reviews at 170-280k tokens (L:711); scrapped | Look tuned after the shots; never watched through |
| Royals | 14 versions, five mix rounds (L:1426) | Fixes claimed unmeasured, whole re-renders |
| Name Bell, Sky Drill, Shield Summon | ~25 min per recording (N(name-bell):32); ~25 rounds (L:1450); parked in between | Late checks, repeated rounds |

Top five wastes: (1) staging everything before one hard sample passes; (2) recording twice, or again after late checks; (3) chasing grade numbers; (4) rebuilding sets whose layout was never agreed; (5) repeated rounds with the same approach.

## 6. Components

| Component | Purpose | Problem and evidence | Verdict: reason |
|---|---|---|---|
| MASTER-PROMPT | The map | Sound core, but it repeats and conflicts with stages | IMPROVE: one source per rule |
| DIRECTIVE | His words on how to work | 591 lines, rarely reachable | KEEP: his text |
| Stages 0-8 | Steps | Incident pile-up, stale refs, section 3 | REBUILD |
| old-souls-numbers | Targets | Mixed into prose elsewhere | KEEP as the only numbers file |
| send-check | Before sending | Yes/no rests on numbers | IMPROVE: eyes first |
| well-v1-dont | 15 old faults | Partly outdated (:22) | CONSOLIDATE into RM |
| recurring-mistakes | Short fault list | Wrong rows shown; no stage 2 or 6 | IMPROVE |
| professional-standards | Craft standards | Overlaps MP | CONSOLIDATE into the rubric |
| lessons.md | History | 1,465 lines, cited by line number | ARCHIVE; stable IDs for live rules |
| prep-done, cine-kit, pacing.md, star-gap-* , studio-research | Old findings | Retired engine or superseded | ARCHIVE after lifting live facts |
| story/world/camera-old-souls, old-souls-pacing, study, deep-look | Reference studies | Spread over files, mostly unlinked | CONSOLIDATE by stage |
| lighting-reference | Light setups | Reached only through S3:87 | KEEP |
| roblox-studio-know-how | Studio traps | Not read by me | IMPROVE: index by stage (guess) |
| lab/story | Story rules, ideas | Not read by me; likely overlaps the skill | CONSOLIDATE (guess) |
| lab/reports, scores.csv | Old comparisons | Not used in production | ARCHIVE, except the swipe study |
| script-rewrite skill | Script and title | Works; stale ranges | KEEP, small fixes |
| fight skill | Action beats | Blender commands | REBUILD for Studio |
| qa-reviewer | Independent judge | Outdated lines :8, :27; used after everything is staged | IMPROVE: judge the first sample |
| Hooks and checks | Enforcement | Section 4 | As listed there |
| OSCam and shot cookbook | Camera recipes | Limits clash with S5 | KEEP, reconcile |
| library sets, props, actions | Reuse | README jar row says Glass; S3:11 forbids it | KEEP, fix the row |
| studio_rec, grade_frames, run_luau, push_glb | Production tools | Speed quoted wrongly | KEEP |
| Remotion final, captions | Assembly | No fault found | KEEP |
| CLAUDE.md, 00 Start Here, Vault hubs | Entry | Stale lines (:34, :44); hubs only partly read | IMPROVE |
| gates.json, checks.json | State | Section 4 | REBUILD as one honest project state |

## 7. Knowledge production never reaches

| Knowledge | Where | Who, when |
|---|---|---|
| Five jobs for 0-30 s, the retention leak | `lab/reports/shorts-swipe-study-2026-12-24.md`:19-21 | Script stage, once zaiyh answers the six proposals |
| Smooth materials | `old-souls-deep-look.md` | Set builder, before materials; ignoring it caused the grain (L:86) |
| 10+ places, signs, extras with jobs | `world-old-souls.md`:30-45 | Plan and sets |
| Turn timing | `story-old-souls.md` | Script |
| The 17 points | L:305-352 | Split over stages 1-8 |
| R6 limits: the hand is the arm's end face, faces vanish in profile, two people read only when stacked in depth | L:161; N(streetlight):285-291, 319-321 | Shot planner, before writing rows |
| Working setups for a note, a hug, writing | N(memory-shop):226-233 | Shot cookbook |
| "Every shot shows the exact action its words name" | N(one-more-second):199-212 | Plan, staging and reviewer |
| Raw-still light diagnosis | L:59-63 | Look stage, before grading |
| Royals and Sky Drill post-mortems | L:1418-1465 | Fix rounds |
| Glass, particle and cut-list traps | L:491-493; RM:25 | Set builder, recorder |

## 8. zaiyh's standing decisions (must survive)

**Working together**
- The directive is the main workflow. DIRECTIVE:3
- Consider three approaches for big creative choices; take initiative, but never bypass approvals. DIRECTIVE:121, 146-150
- He should never be the one who finds an obvious mistake. MP:13; "rely too much on me" L:46
- Three approvals: Story, Look (V1 clip plus a still of every set and main character), Finished. MP:40-42
- The storyboard goes to him before other scenes are recorded; his notes are fixed before the long recording. MP:43-44
- Nothing approved changes without asking, including "bug fixes". MP:39; L:613-616
- One round of questions, each with a suggested answer; do not over-ask. MP:50; L:1463
- He gives notes in one message; fix exactly those, touch nothing else. MP:101; L:1419
- Redo by the exact master prompt; no skipped steps; reread it at each stage. L:65; N(streetlight):40
- Only he waives a check, by typing it. MP:86. Hook edits need "waive rules" from him. User memory: waive-rules-before-hook-edits
- Never send a known fault or claim checked, fixed or unchanged without looking. MP:28; L:645, 1451, 39
- Say plainly when a check failed. MP:107. Lead with the biggest visible fault. L:665
- First line of a send: looks like Old Souls, yes or no. send-check:9
- Rejections are logged at once, before the fix. MP:132
- Reviewer at most 3 rounds; change approach after two. MP:26; "7 reviews is a lot" L:711
- Refilm differently instead of adjusting poses; know when a shot is ready. N(memory-shop):224
- Recorded right the first time; no recording with known faults. S7:27-30; S8:9-12
- Budget ~4 h for 1 min, ~5.5 h for 2 min. MP:112-122; 25-30 h is "Very high" L:188
- ETA before long recordings, while he is at the PC; short, accurate ETAs. MP:105; L:1438
- Never idle; work in parallel. MP:125; L:1413
- Short tests first, 15 s or less, beside Old Souls. MP:103; L:1452
- Clock-time ETAs, progress photos, push alerts, every version shown, straight answers, one chat. User memory index
- Prompts to tools and helpers are detailed. MP:99
- Keep usage low. CLAUDE.md:44
- Start at 00 Start Here; games are a separate category. CLAUDE.md:7, 12
- Studio is the only engine. CLAUDE.md:30. Render on his PC only; never start Studio from the Start menu. MP:108; CLAUDE.md:43
- Save to the vault, push, and save in Graphify. MP:109; CLAUDE.md:41-42
- Frames are kept until he says final. L:1412
- Use his reference image directly. L:1454
- V2 replaces the old workflow; old files archived, not deleted; Class Photo and Memory Shop approvals stand. `lab/v2-build/PROGRESS.md`:4, 18

**Story**
- He gives a rough idea; I write script and title. MP:8. What he names never changes. SKILL:15
- Old Souls is the bar for everything: techniques, never copies. MP:34-36
- A mystery with planted clues and a human motive; one rule, about 3 characters, one twist; ~15% for the ending. S1:11-13
- Line 1 is the personal cost or shock, then the rule; frame 0 is the event, already moving. S1:14; L:939
- The hook never jumps ahead in time. S1:22
- Ask whether the villain's motive is explained or left open. S1:23
- No filler, stock lines or whimsical lists; sounds human. S1:19; N(name-bell):7-9
- Every story 10 out of 10; rewrite the draft once harder. N(name-bell):7; SKILL:98
- Length per video: minutes x 205, never over ~600 words. S1:27
- Last line shows the cost of the win. S1:52. Retention and one open thing for comments. S1:54
- Title 3-6 words, one emoji at the end. SKILL:22

**Voice and sound**
- I make the voice: locked Adam, +3.5 semitones, none new without asking; his own files get the same. S2:3, 8, 26-27; N(star-gap):10
- ~205 wpm; delivery tags; no section below 0.95. S2:12, 19-21
- Do not rush the closing line ("Slow it down"). S2:35; N(streetlight):78
- No mouths move on narration. S4:64
- One song unless he asks for two. S8:33. Hold the music at the end. S8:34
- No risers, transition sounds, dings or build-ups; soft opening. S8:55-57; L:817
- Use his labelled and meme sounds. S8:58. Ask for each track's licence. S8:63

**Look, sets and props**
- Big, detailed worlds, built past the frame, edges included. L:1363-1375; S3:78
- Towns lived in, dense, with land; houses in straight rows. S3:80, 104, 111-112
- New sets each video; no recycled sets unless the plot needs it. S3:76; N(streetlight):106
- Own light, mood and grade per set; strong light on the character. S3:24, 88
- Lamps light the room, warm. L:8-11. Subjects always readable. L:656-662
- Sharp, clean, not plain; no grain; no texture blur. S3:10-13
- Colour goes from bright and cool to dark and warm. S3:82
- Named objects are real detailed models; catalog first, Meshy for gaps, ask before spending. S3:91-97
- Fire, smoke and magic are particles. S3:20. Seats at least 4.5 studs apart. S3:98
- No wall flicker. L:495. Fine details wherever the lens looks. S6:27

**Cast and acting**
- Real Roblox avatars, items worn as Studio wears them. S4:6-7
- One approved body for all. L:617. Heads not too big. L:607
- A main character of his in every video, everyone else new; Eli recurs. S4:72; N(eyes-down):50
- Full hair, one colour, never over the eyes. L:96, 502, 621. Girls wear the uniform trousers. S4:24
- Clothes with folds, 3D shoes. L:548-551
- Faces act, readable at shot size. S4:73; L:680
- Everyone moves and has a job; actions happen on screen; animation is never slow. N(one-more-second):199; L:979
- Animation must not lean only on narration and camera moves. N(streetlight):31
- Walks and runs compared with Old Souls first. S4:16
- No actor perched on a chair. S6:29

**Camera and plan**
- A plan table he approves, with cookbook recipes. S5:21
- Real wides; paper size is binding. S5:83
- Close-ups on the speaker in dialogue; never cut between the same two angles. L:914, 1411
- Not a slideshow; no shot under 0.6 s except his sound-word hits. S5:34; N(back-row):46
- Camera close to Old Souls' numbers. S5:65. More movement from people and world. S5:93

**Delivery**
- 1080x1920, 30 fps, full screen; never 720p. OSN:12; L:930, 664
- One white caption word, hard switch. OSN:40
- The final comes with title options, thumbnails, full quality, and a 30 MB phone copy named as compressed. S8:39-40

**Per video**
- Star Gap: do not re-record. N:59. Shield Summon: final; motive unsolved. N:11, 131. Streetlight: final, thumbnail A; song rights unconfirmed. N:347-350
- One More Second: run, V1 grade, uniform, house grades approved; keep the plan. N:11, 12, 91, 244, 264
- Eyes Down: fate open; daytime judged by eye, against daytime clips. N:34, 48. Back Row: judged by eye. N:98
- Memory Shop: script, title, cast, two songs, all five picture ideas. N:18-24, 105. V1 approved, more movement later. L:76. DAD'S BOAT board awaits his word. N:232
- Class Photo: script, voice, plan, layout and look locked. N:108, 126, 141. Splitting four shots is not agreed. N:148
- Candles: script and plan approved. `projects/candles/gates.json`

**Waiting for him:** the six swipe-study proposals; ending hold of 1 s or 2.5 s; one song or the approved two for Memory Shop.

## Not checked
Pictures and videos themselves; `roblox-studio-know-how.md`; `lab/story/`; L:1101-1357 beyond lines naming zaiyh; parts of DIRECTIVE, the reports, the Royals and One More Second notes; Vault hubs. Preferences found only there may be missing from section 8. Hook holes come from reading code, except the brief fault, which matches a real brief.
