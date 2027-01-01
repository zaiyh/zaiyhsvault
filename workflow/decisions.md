# What zaiyh has decided

Carried over from the full history on 2026-12-26. These stand until zaiyh changes them. Newest words win. Add new ones with the date and the quote.
Source codes: L = lessons.md, MP = old MASTER-PROMPT, S0-S8 = old stages, OSN = old-souls-numbers, RM = recurring-mistakes, all under
`archive/v1/lab/`; N(x) = `projects/x/notes.md`. "Old Souls" is the reference creator.

**2027-01-01**
- **Props and models in Blender, people and places in Roblox Studio.** "No, you can build props in Roblox Studio and models. I mean, Blender. You can do props and models in Blender. That's where they're supposed to be built. But it looks like the hair and the bodies were built in Blender, not Roblox Studio." and "along with the background. Obviously, it looks like Blocky Studio instead of the new one." Bodies are real Roblox R6 bodies with catalog hair and clothes; backgrounds are built and lit in Studio with its real materials; props and models are made in Blender as before. (An entry from earlier this day said "no Blender at all": that was my misreading.)
- **Plain stand-ins are fine in the rough cut only; everything is rebuilt for the first clip.** "Okay, if it's rough and every single thing gets rebuilt in the quality that I accept, then that's fine. But please hurry up." and "if we don't have to rebuild all of this, and you're just doing this to build my 15-second thing, then no, it needs to be built exactly the way I like it." Nothing of a stand-in's look (people, hair, backgrounds) goes into the 15-second clip or later. Tell zaiyh it is rough BEFORE the first still. Briefs for the clip and later hand the helper the finished recipe (`projects/three-knocks/studio/cast.luau`, materials, light).
- **Scenery changes.** "Remember, when the story doesn't call for it, add some shots in a random area just for like a scenery change and to make it look nice." Every plan moves some lines that do not need their room to a beautiful place with a far view (hilltop, lake, square). Never a clue, and never in the middle of a tense scene if it gets confusing.
- **A joke line can get its own little scene** (said on F Class): "for some scenes or some lines that don't have any attachment to the story, you can build another scene for it, just to up the comedic relief and to show off that we're pretty good. They did that in Old Souls also." Same step as scenery changes; only lines whose picture the story does not need. First list: `projects/f-class/story.md`.
- **Something always goes wrong, and what goes right comes at the very end:** "there needs to be something always going wrong. Not everything can go right, because people always swipe away when stuff goes right"; "when stuff goes right, it needs to be at the very end." Said on the F Class script. How: `stages/01-story.md`.
- **A video may be longer than 1:30 when the script is better for it:** "as long as if the script's better, it could be longer"; the longer one just uploaded is "performing extremely good". Replaces the fixed 1:30 of 2026-12-30.
- **The redone s11 and s105 (big BRAVE badge, darker wall behind the face, a lit lantern in frame, leaves near the lens):** "I think it looks nice". Asked with it: use the badge idea and the darker wall in the next video.
  How: `start-kit.md` steps 2 and 4. Seen as stills only, never in motion. Example: `projects/scaredy-cat/studio/redo.luau`, `library/props/cape_badge`.
- **The song never stops, and no birdsong or background beds:** "around 2 seconds, the music just stops"; "You can get rid of all the birds chirping in the back of the video."; on Three Knocks: "Only keep the sound effects that correlate with the story."
- **More props, set layout and effects, on ordinary shots too:** "we just need to work on props, set layout, effects"; "add a few more props in some scenes too". How: `set-building` step 8, `vfx`.
- **People never slide and a crowd never stands still:** "Still the animation shows the character sliding around"; "there's no animation or anything going on". How: the `animation` skill.
- **Old Souls is a bar for quality, never work to copy** (2026-12-31): "Not a copy, but a copy of quality, not a copy of work entirely."
- **Every video is logged at its end** in its `notes.md`: "Please log everything done in here. Obviously at the end". What the next one needs goes in `start-kit.md`.
- **Scaredy-Cat is final:** "it's an improvement for the better, but we're not there or close yet."

**2026-12-31**
- **A scene that does not need the built set goes somewhere else** (zaiyh, 2026-12-31, Three Knocks rough cut, like Gneef): "for some certain scenes that don't need an exact set, you can put those in like a random area to make it look different [...] to kind of change variety for the video." Step in `stages/03-preproduction.md`.
- **Bare characters are fine in a rough cut, never in the final:** "if you're doing a rough draft, you can just use bare characters and then clothe them, furnish them afterwards. Just let me know first before you do anything." Hair, clothes and drawn faces from the first clip on.
- **The new workflow** ("waive rules: set up the new workflow"): five stops (the rough cut is new), shot cards, one short rules page, a fresh chat per stage and scene from one complete brief, one record command. `MASTER.md`. Why the old one
  failed: "you're just kind of skipping stuff"; "it seems like we keep forgetting". Overrides every older line that says four stops or storyboard.
- **New chats get everything:** "will you be sending references and stuff to them too? So they have everything?" Yes: `scripts/brief.py` copies it all in and refuses a blank.
- **Camera instructions and rejected models each have one page:** "there should be instructions on how to do the camera work and what it needs to look like. There should be instructions of models that I rejected"; "you forget to do the wides [...] or you do
  no zooms". The `camera` skill's first table; `rejected-models.md`.
- **Add things the efficient way:** "Don't just add it randomly and then get messed up on it." One place per rule, a script that checks it where one can.
- **No still shots:** "We had a lot of still shots in My Dad is the Monster. I say you should settle it". Cameras stay in code (tested against Moon Animator, same picture). Big acting moments: Moon Animator, my pick, on trial.

**Newest (2026-12-28)**
- **2026-12-29, the score is in doubt, nothing replaced yet.** "our grading system is flawed because this is the best thing we've ever made. [...] We might have to devise a new grading system".
  Said of the Monster Dad first clip, which zaiyh then passed although two picture checks failed. A replacement was proposed; zaiyh has not answered it. Until then, checks and
  are reported and zaiyh decides what passes (the reviewer is out since 2026-12-29).
- **`library/actions/Moves.lua` is the way people walk, run, stop, turn, stand and talk.** "Yes, this is the new animations. I love them." It answers, on Memory Shop:
  "some of the characters just walk and they just stop". It replaces gait and the calm-room walk in new videos; finished ones stay as they are.
- **Scene match is the norm** for animating, building and lighting (`scene-match` skill, `library/scene-match/`). "this is the best thing you've done by far"; "this
  needs to affect the main or whatever I'm currently using in the vault to animate with. This needs to be in there and the new norm." From a 4 s practice clip:
  the stops and "never his story, characters, sets or props" stay. Approved work in progress is not redone for it.

**2026-12-30**
- **A quick check against the master prompt at every step change.** "Every time [...] you finish a task, you're going on to the next step, review it, do a quick review over it with a master prompt to make sure you completed
  everything. Instead of having to review it all and then go back and fixing it." Said after the Scaredy-Cat bridge and street were built without the reasons table (`set-building` step 0). How: finish a step, open `MASTER.md` and the stage
  file, tick each line done or missed in the chat, fix the misses, then start the next step. Also after a chat is condensed: the files, never the memory of them.
- **Next stories: two family members, no dad, about 1:30, the rule in the first line.** "Doesn't really have to be exactly a brother or sister, but it has to be 2 family members. No dad";
  "let's go back to putting [...] the rule in the first line"; "We'll make it 1:30". Opening on a moment was "not bad", so it is a change of habit, not a ban. The rule's cost stays in the same line.
- **The script workflow was checked against the new strategy.** "we're doing a new strategy for scripts. Could my old workflow be flawed for the script writing". It was, in three places, now fixed: the shape of the hits
  was only in the research note; two lines still asked for an event before the rule; one line left room for a calm ending. The old personal `script-rewrite` skill still says the opposite of today's rules: never follow it.
- **zaiyh judges a script, the AI reader does not.** "The reviewers are flawed. You guys are flawed because all it took me was one watch to tell what the story was about". Readers kept asking for a better-hidden twist;
  zaiyh guessed the love in Float at once and still liked it all the way through. What holds people: clues that all turn out to be for the other person, the hero putting it together, then the hero going to save them.
- **The script reader is fixed, not dropped.** "if we can get him to not be flawed, then boom". It now reads piece by piece as a viewer. How and what the test showed: `stages/01-story.md`, step 5.
- **The twist is obvious to the viewer, hidden from the main character.** "just enough to where everybody watching can tell, and they want to figure out how the main character plays out and how he figures it out and handles it".
- **Scaredy-Cat tests a longer video, about 2:30.** "we'll see how this longer video does. And if it's a wash, we'll go back to shorter content". Shorter ones have done best on this channel so far.
- **A shared idea is fine, a copy is not.** "our idea doesn't have to be entirely new [...] as long as our story differentiates. We'll never have a truly original story"; "But I'm not saying be a copycat".
- **Explaining the twist has a right way.** "explaining the twist always makes people leave. Not saying you can't do it, but you have to do it the correct way". How: `stages/01-story.md`.
- **The script reader was tested on a hit channel's scripts.** "give it to our reviewer. See what he says of it". It passed two hits and two slow videos with nearly the same scores, so its score decides nothing; only the places where it got lost are used.
  His four script checks are now in `stages/01-story.md`. Numbers: `lab/research/New channels that blew up fast/pinky_view_jail.md`.
- **Brother and sister stories next.** "I think the family one sounds pretty nice [...] everything we have been doing has been about dads. We haven't really stepped into [...] siblings territories". Why: `lab/research/New channels that blew up fast/pinky_view_jail.md`.
- **Props help tell the story, starting in the script.** "make sure this in the scripts it makes use of props too in our stories to help more to bring our storytelling together". One story prop per script:
  early, changed, paid off. A reason for every other object, one acting prop per wide. In `MASTER.md`, stages 1 and 3, and `story-craft`. Tried on one practice clip, not yet in a finished video.
- **Substance, not slop.** "I'm trying to make a channel that actually has substance and looks like more authentic content". The model is Gneef's kind of channel, "just more refined and better, because their videos mean
  something [...] It's more of a longevity type of channel". Fast mass-posted template channels are never the model, whatever their views. Example channels are judged by story, camera and art in motion.
- **About ten sad stories first.** "we might just do 10 videos of sad stories. And if I don't have a breakout by the 10th video, then we go to funny stories". The 6-week plan is on hold. zaiyh brings each idea.
- **Search each idea in depth on YouTube before its script.** "I will do a in depth search for the next videos".
- **Progress is low quality, the final is high quality.** "I like seeing the progress at low quality, then the final is recorded at high to save usage and time". Clips and drafts sent for progress may be
  under 1080p; the final stays 1080x1920. Overrides the older "never 720p" for everything but the final.
- **No fixed retention target: as high as possible.** "I don't necessarily want to aim for 80% exactly. I want to aim for as high as we can go possibly". Applies to stayed to watch and % viewed.

**2026-12-29**
- **The reviewer agent is out of the workflow.** "I've realized the reviewer is the reason why my videos take long usually it makes my quality worse find a workaround it". Replaced by my own
  look, two fix rounds at most, one on grey blocks (`stages/07-artistic-review.md`). The technical scripts and the stops stay. Overrides every older line that says the reviewer stays.
- **Every video ends on the last word**, no tail, hold or fade after it. "No I want the vid to end at the last cut"; "Last word it keeps my retention higher". Overrides the older 0.3 s tail and "hold the music at the end".
- **The story itself cuts off at its strongest moment.** "cut off at the strongest moment so the retention doesn't go down at the end. Because whenever you calm down a video, what happens is people leave at the spike." The twist and any explaining come BEFORE the spike; no calm scene, moral or wrap-up after it.

**2026-12-26 and 27**
- V2 replaces the old workflow and is the only one; old files are archived, not deleted.
- "if it kept giving us issues that means it needs to be replaced in the new workflow". Keep only what finished work proves.
- Switching V2 on: "Yes it's a ok".
- **2026-12-27, every video: four stops: script, first clip, draft, final.** "I want to see the script before you start creating stuff"; "Then after the script, I want to see the
  first shot. Draft in the final." The shot plan is no longer a stop. Small shot changes (angle, size, poses, which shots go wide) are mine, each listed with the draft so he can
  reverse it. Changes to an approved script, voice, character, set or look, and money, are still asked first. Checks stay.

- **2026-12-27, story openings:** the four opening rules go first in `stages/01-story.md`, before any writing. "Yes and make sure it's added in a way that's easier to
  understand and before". Changes one older line below: a rule may be line 1 if its cost is in the same line. Based on patterns, not proof: check them over the next 10 uploads.

- **2026-12-27, pictures:** four fill-in lines open `stages/03-preproduction.md`; face, hair and action rules sit inside steps in stages 5 and 6. "without overcrowding the current
  rules and make the easy to follow so the next agent" doesn't skip them. From comparing our scenes with gneef's by eye: patterns, not proof. For new plans; approved plans stay.

**Working together**
- The directive is the main workflow. DIRECTIVE:3
- Consider three approaches for big creative choices; take initiative, but never bypass approvals. DIRECTIVE:121, 146-150
- He should never be the one who finds an obvious mistake. MP:13; "rely too much on me" L:46
- Stops: five since 2026-12-31 (`MASTER.md`); the first clip comes with a still of every set and main character.
- The storyboard goes to him before other scenes are recorded, without waiting; his notes are fixed before the long recording. MP:43-44
- Nothing approved changes without asking, including "bug fixes" (small shot changes: see Newest, 2026-12-27). MP:39; L:613-616
- One round of questions, each with a suggested answer; do not over-ask. MP:50; L:1463
- He gives notes in one message; fix exactly those, touch nothing else. MP:101; L:1419
- Redo by the exact master prompt; no skipped steps; reread it at each stage. L:65; N(streetlight):40
- Only he waives a check, by typing it. MP:86. Hook edits need "waive rules" from him. User memory: waive-rules-before-hook-edits
- Never send a known fault or claim checked, fixed or unchanged without looking. MP:28; L:645, 1451, 39
- Say plainly when a check failed. MP:107. Lead with the biggest visible fault. L:665
- First line of a send: looks like Old Souls, yes or no. send-check:9
- Rejections are logged at once, before the fix. MP:132
- No reviewer agent unless he asks (2026-12-29, see Newest). Own fixes: two rounds at most. Before: "7 reviews is a lot" L:711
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
- Class Photo and Memory Shop keep their approvals exactly as given.

**Story**
- He gives a rough idea; I write script and title. MP:8. What he names never changes. SKILL:15
- Old Souls is the bar for everything: techniques, never copies. MP:34-36
- A mystery with planted clues and a human motive; one rule, about 3 characters, one twist; ~15% for the ending. S1:11-13
- (Changed 2026-12-30: the rule comes first, with its cost.) Line 1 is the personal cost or shock, then the rule; frame 0 is the event, already moving. S1:14; L:939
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
- One song unless he asks for two. S8:33. S8:34 (hold the music at the end) is replaced by the next line.
- **No dead space at the end (zaiyh, 2026-12-28):** "Just cut it right when it's over, so people don't have to skip the last 2 seconds and mess up my retention graph." (Now even tighter: it ends on the last word, see "Every video ends on the last word".)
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
- Great close-ups AND great wides (zaiyh 2026-12-30, after Pie: "limited to close-ups, which close-ups can only get you so far"). Close to Old Souls' balance, never his exact numbers, and
  it may lean either way for the story. `plan_count.py` and `shot_mix.py` hold the bands. Keep from Pie: the pace, the voice speed, our own animation style; animation still has to pass his.
- Close-ups on the speaker in dialogue; never cut between the same two angles. L:914, 1411
- Not a slideshow; no shot under 0.6 s except his sound-word hits. S5:34; N(back-row):46
- Camera close to Old Souls' numbers. S5:65. More movement from people and world. S5:93

**Delivery**
- Final: 1080x1920, 30 fps, full screen. Progress clips and drafts may be lower quality (zaiyh 2026-12-30). OSN:12; L:930, 664
- One white caption word, hard switch. OSN:40
- The final comes with title options, thumbnails, full quality, and a 30 MB phone copy named as compressed. S8:39-40
- Thumbnails have no text: crop out signs too; one face with a clear feeling and the key object. zaiyh 2026-12-28

**Per video**
- Star Gap: do not re-record. N:59. Shield Summon: final; motive unsolved. N:11, 131. Streetlight: final, thumbnail A; song rights unconfirmed. N:347-350
- One More Second: run, V1 grade, uniform, house grades approved; keep the plan. N:11, 12, 91, 244, 264
- **Compare like with like (zaiyh, 2026-12-28):** "make sure you're comparing the daytime frames to the daytime frames, the inside frames to the inside frames, nighttime frames to the nighttime frames". Old Souls (`old-souls.mp4`): day 43, 53, 57-60, 102-103 s; lamplit rooms 107-124 s; night 61-69, 91-93 s. Never darken a day set to match a night one.
- Eyes Down: fate open; daytime judged by eye, against daytime clips. N:34, 48. Back Row: judged by eye. N:98
- Memory Shop: script, title, cast, two songs, all five picture ideas. N:18-24, 105. V1 approved, more movement later. L:76. DAD'S BOAT board awaits his word. N:232
  2026-12-27, zaiyh: "You only have to ask for my checks 3 times." Story and look are given; only the finished video is left to ask. "we keep trying to chase the arm
  movements, but they'll never be really that good. We'll focus on it in another video": no more hug restaging here.
- Class Photo: script, voice, plan, layout and look locked. N:108, 126, 141. Splitting four shots is not agreed. N:148
- Candles: script and plan approved. `projects/candles/gates.json`

**Waiting for him:** the six swipe-study proposals; one song or the approved two for Memory Shop.
- **Faces, 2026-12-28 (Monster Dad):** "Remember, we just made new faces. Please use new faces we just made." and "In the Old Souls copy video, we just did a new baby face... I like ones that". Asked for in this video: the Old Souls study's faces (solid dark ovals, thin curved mouth, ^ ^ laugh, red open mouth). More feelings in the same marks: `projects/monster-dad/studio/Faces.luau`. Whether it is the norm for every video has not been asked.
