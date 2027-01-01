# Scaredy-Cat against the craft teardown (2027-01-01)

zaiyh asked for the newest uploaded video to be checked against everything the craft teardown describes, category by category.
**Status: findings, not rules.** The yardstick is [[lab/reports/story-videos-craft-teardown-2027-01-01|the craft teardown]].
The video is Never Call Your Sister Scaredy-Cat (project `scaredy-cat`, 107 shots, 166.6 s), uploaded 2027-01-01.
Our own channel numbers are left out because this repo is public.

**How to read it.** Each row is one thing the teardown found in other channels' videos, then what this video does, then a verdict.
The teardown's numbers come from small samples of other people's videos seen at low size. A small gap is noise. None of the gaps is proven to cause a hit or a miss.

## The short version

**Where it already does what the hits do**
- **Lighting numbers are in the best band.** Brightness 41, white 3.4%, plain surface 44%.
- **The fix is hidden in the rule's first sentence**, and the mocked thing (the goat headbutt) is the tool that solves it. Nothing new arrives at the turn.
- **Props return and change.** The cape is written in seven times. Skin thaws inside the shot at the big moment. Props are already in the hand when a shot starts.
- **Faces and doing.** At least 12 faces on the brother (Old Souls hero: six). 78% of shots show an action (Old Souls: about 83%). The picture is never still.
- **Sets.** About 24 corners, a middle count of 4 depth layers, openings in the far wall.
- **The opening picture.** The odd thing is on screen in frame 0, the rule is acted out by 3.3 s, 11 set-ups in the first 16 s (Old Souls: 12).
- **The ending.** A short coda, a cut 0.3 s after the last word, no ask.

**Biggest gaps, largest first**
1. **The opening words.** Nobody the viewer knows is in danger for the first 22 s, and the narrator has nothing to lose until 57.6 s. December's hits put the rule and the narrator's own deadline in the first two sentences.
2. **Cut rate.** 38.5 shots a minute against the usual 49 to 65. Caveat from the teardown: PurpleHat cuts 28 times a minute and is a hit.
3. **Pose rhythm.** Poses ease in and hold 0.7 to 2.2 s. The hits jump to a new pose every 0.2 to 0.5 s.
4. **The rule cannot be read off the worn prop.** The cape's word is on screen for 3 s of 167 s.
5. **The kind of story.** A rule world, the most crowded kind in the search sweep.
6. **Day shots are the weak light.** No light source in frame and a bright wall behind heads. The ending is the palest part.
7. **Handovers are shown.** The cape changes owner inside one shot at s53 and s76. The hits cut and swap.
8. **Template marks on the page.** Two title stems cover five of the last seven titles, a tag says "free in this town", and nothing says how the videos are made.

**Not checked:** sound against theirs (nobody heard their videos, and ours was not heard by a person before sending), comments and any pin, retention, shares and saves.
The picture was measured on the uploaded copy, because the master file is not on this PC.

## How it was measured

### The picture

- **The file.** The master is not on this PC (`renders/scaredy-cat/` does not exist here). I used the uploaded copy from YouTube, 1080 x 1920, 166.63 s, 4,999 frames. That is also how the report's videos were seen, so the two sides match in kind.
- **Shots.** The shot plan (`projects/scaredy-cat/shots.md`, 107 shots) was checked against a cut scan of every frame. All cuts land within 0.03 s of the plan. The scan missed one cut (s23 to s24) and found the three places inside s89. Shot numbers below are the plan's.
- **Two cut scans.** (1) The rule from the vault's `pacing.py`, every frame. (2) The teardown's own scan (`boot.js`, left in scratch): one sample every 0.2 s on a 16 x 28 picture. The report's cut table was made with (2), so (2) is the like-for-like number.
- **Light and plain share.** The sets researcher's pixel script was not left in scratch. I rebuilt it from the written method: 14 evenly spread frames, shrunk to 90 pixels wide, brightness 0 to 100, dark = under 15, white = over 90, colour = average colour strength, plain = a pixel whose right and lower neighbours are both within 2% brightness.
- **Check of my rebuild.** Run on the 23 Old Souls clips stored in `out/ref/os_clips`, it gives plain 55 (report 54) and white 2.6 (report 3). It gives brightness 43 (report 37), dark 23 (report 34), colour 56 (report 47). Those clips are hand-picked, not evenly spread, so part of that is the frames. Read my brightness, dark and colour numbers as good to about 5 points.
- **How much 14 frames wobble.** I moved the 14 sample points through the video 25 times. The spread is given in brackets below. It is wide. A gap smaller than the spread is noise.
- **Vault tools.** `cut_scan.py` and `shot_mix.py` need Studio frame dumps that are not on this PC, so they were not run. `look_metrics.py` was run on the 14 frames.
- **By eye.** Every shot was looked at once on contact sheets (one mid-shot frame each), plus 20 shots as strips of 8 frames 0.15 to 0.3 s apart. 13 pictures opened in all. Counts marked "by eye" can be off by a few.

### Words, story, sound and page

This part checks "Never Call Your Sister Scaredy-Cat" against the craft teardown (`lab/reports/story-videos-craft-teardown-2027-01-01.md`), section by section, in the report's order. The picture is in the other part.

- **Measured from:** `projects/scaredy-cat/script.txt` (version 24), `words.json` (word timings), `shots.md`, `make_sounds.py` (the cue list), `notes.md`, `gates.json`, `zaiyh.md`. Page facts were read on 1 January 2027, a few hours after upload.
- **Times** are seconds from frame 0. The video is 166.6 s (YouTube shows 167 s).
- **Verdicts:** matches / short of it / beyond it / cannot compare.
- **Keep in mind:** the report itself says the script numbers do not separate hits from flops, and that titles, descriptions and tags explain no hit. A "short of it" here is a difference from the usual, not a reason a video wins or loses.
- No counts for our own channel are written here. The repo is public.

## The opening

### The picture

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| First frames: about 14 of 33 show the rule or the odd thing at once | Frame 0 is a sharp, tilted high wide of a sunny garden with a frost-blue man stuck mid-swat. It shows the odd thing at once. He is small: about 22% of the frame height, upper left | matches | 0.0 s, s1 |
| First frames: about 9 of 33 start in a blur of motion | No blur. The frame starts rolled about 12 degrees and is level by 0.2 s. A small move, not a smear | cannot compare (a different choice, not a gap) | 0.0 to 0.2 s |
| The rule shown at once | The rule is acted out by 3.3 s: a postman meets a dog (1.3 s), his skin turns blue inside the shot (2.6 to 3.3 s), and he thaws when he laughs (4.2 to 4.8 s) | matches | s2, s3, s4 |
| Shots in the first 3 s | 3 shots: 0 to 1.28 s, 1.28 to 2.57 s, 2.57 to 3.38 s | matches | s1 to s3 |
| Old Souls: 12 shots from 12 angles in the first 16 s | 11 shots, 11 different set-ups, in 6 different corners of the town | matches (one shot fewer is noise) | s1 to s11, 0 to 16.4 s |
| The story prop is on screen at the start (worn rule props in seven videos) | The cape is not in the first shot. Other families' capes come at 11.4 s, the red cape at 14.6 s. The rule's own mark, blue skin, is on screen from frame 0 | short of it (for the cape) | s9, s11 |
| Caption on the first frame | None on frame 0. The first word, "in", is on by 0.1 s, at the usual place (68% down) | matches | 0.0 s, 0.1 s |

The words of the first 30 seconds only. What the pictures do there is in the other part.

### The first sentence

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| The rule is inside the first sentence (all 23 long rule stories) | Yes | Matches | 0.30 to 5.06 s |
| First sentence: middle 12 words (half between 9 and 15.5) | 16 words | Short of it (a little long) | It carries the rule and its cure in one go |
| The first sentence is a picture: a thing on every body or in the sky | A condition (scared, then frozen), not a thing you can see in the words | Short of it | The picture does show it. See the other part |
| Rule plus the narrator's own deadline in the first two sentences | Rule yes. Narrator and deadline no | Short of it | Sentence 2 is "Mr. Pell met a wasp in June." |
| First word within 0.5 s | 0.30 s | Matches | |

### The swipe study's five jobs for 0 to 30 s

From `lab/reports/shorts-swipe-study-2026-12-24.md`, proposal 1. These are the vault's own jobs, built from eight of our own curves.

| Job | What the words do | Met? | Line and time |
|---|---|---|---|
| 0 to 3 s: the event | The words state a rule. No event is told | Not met in words | "In this town, if you get too scared, you freeze," 0.3 to 3.4 s. The shot cards put events on screen here (a man frozen, frost racing up a postman) |
| 3 to 8 s: the rule, only if it can hurt someone | Met, and early. The rule can hurt, and the next line shows a man stuck since June | Met | Rule ends 5.06 s. "Mr. Pell met a wasp in June. He's still in his garden" 5.4 to 8.3 s |
| 8 to 14 s: the threat lands on the narrator or a loved one | It lands on a neighbour. Then the town gets a cure-all (the cape) | Not met | "We've tried every joke we know. So every family gets one cape. Nothing scares you in it." 9.6 to 14.6 s |
| 14 to 22 s: it gets worse, or a clue does not fit | The narrator boasts for 5 s. The clue comes right at the edge | Met, about a second late | "Then she got weird." 22.1 s. "She wears mittens, in July." 23.3 s |
| 22 to 30 s: the narrator acts at a cost | He watches and lists. His first act with a cost is much later | Not met | First act: "So I told them about the goat thing." 43.8 s. First cost to him: 57.6 s |
| World detail goes behind an action, not in its own sentence | Sentences 2 to 6 are world detail, each its own sentence, though each is a sight gag | Partly | 5.4 to 14.6 s |

**Reading:** two of five jobs are met. The opening is funny and clear, but nobody the viewer knows is in danger for the first 22 s, and the narrator is the safest person in town. The report's hits also spend this stretch on sight gags, so this is not a fault by the report's yardstick. It is one by the vault's own.

## Props

### How many, and where they go

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| 3 to 10 props in a good shot, at the edges and top, the middle left for the person | 2 to 10 or more, most often 5 to 8, counted by eye on 19 shots. In the wides the props ring the person and the middle is free | matches | s1 (about 8), s21 (10+), s25 (5), s49 (8) |
| Three props can be enough | Several shots carry 2 or 3 and still read | matches | s35 (bag, hook, girders), s73, s99 |
| Story props built larger than life (the note's advice: 1.5 to 2 times true size) | Mittens are as wide as her head or wider, and grow: about 0.8 of a head at s17, 1.0 to 1.2 at s26, about 1.3 at s103. A real mitten is about half a head. So about 1.6 to 2.6 times. The tag card at the end is as wide as a chest. The cape is true size | matches | s17, s26, s103, s102 |
| One strong-colour prop in a dull frame | Full red is kept for the cape only, and that holds in every shot. But the frames round it are not dull by day: yellow bus, green jumper, flowers. It works best at night, red on navy | short of it (in part) | s11 by day, s76 to s80 at night |
| Simple parts can still read: a clear outline and a close-up | Our props are detailed models (knitted mittens, quilt, bulldog, shark). Each key prop gets a close-up | beyond it | s18, s47, s69 |
| Close-up inserts of one prop are common | 4 inserts in 107 shots, plus the drawer shot | matches | s18, s45, s47, s71, s69 |

### The story prop: worn, readable, and it changes

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Worn on the body, with a word or number (seven videos, six channels) | The cape is worn. Its word is on a small tag that is seen twice: "WREN" for 1.4 s and "WREN + ME" for 1.6 s. That is 3 s of 167 s. For the rest the viewer cannot read anything off the prop | short of it | s47 (68.4 s), s102 (158.1 s) |
| The rule is worn or plainly visible on the person (about 21 of 46 rule stories) | Yes, as a colour: frozen people are frost blue. Visible from frame 0 | matches | s1, s3, s72 |
| Readable words on props everywhere in the good videos | At least 12 worded props: SCHOOL BUS, MILL LANE, MILL LANE SCHOOL, ZOO, NO CROSSING, LION, BUS STOP, toy blocks spelling B A A, KEEP MILL LANE TIDY, a sums sheet, the tag, and mitten sizes 3 5 7 9 | matches | s14, s26, s81, s43, s40, s64, s89, s49, s103, s99, s69 |
| A prop changing state is a story beat | Skin goes blue to normal inside the shot at the big moment (141.4 to 141.6 s). The same change is shown twice in the first 5 s. The tag's words change. The cape changes wearer. The mittens grow, then go in the bin | matches | s92, s3, s4, s47 to s102, s76, s103 |
| One prop returns: planted, reminded, paid off (at least three shots) | Cape: s11, s47, s76, s104. Mittens: s11, s69, s93, s103, s106. Bag: s35, s73, s98. Mr Pell: s1, s100 | matches | as listed |

### How hands deal with props

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Raised above the head on a pole or handle (4 examples) | Not used. No prop on a pole | cannot compare | |
| Hugged to the chest (3) | Mittens held to her chest. The cape bunched in his fist on a run | matches | s32, s56 |
| Resting on the lap (1) | The cape lies on his lap while he looks for the tag | matches | s44, s46 |
| Pushed flat toward the lens (3) | The tag card, chest-wide, held flat to the lens for the whole shot | matches | s102 |
| Worn on the hands (1) | Mittens, in most of her shots | matches | s17 onward |
| Held at chest height, below the face (2) | Scissors and card sit below the faces | matches | s44, s102 |
| Passed from one person to another: one clear case in 26 videos | The cape changes owner inside one shot, twice. At s53 her body hides the swap for about 0.6 s. At s76 he throws it over her and ties it in view | beyond it (we show what the hits skip, and it is the riskiest hand work in the video) | s53 (79.2 to 79.8 s), s76 (113.2 to 114.5 s) |
| Fingers gripping: rare | None. The thumb is one rounded block | matches | s45, s47 |
| A big bright grab point on things a hand works | Gold door knob, green scissor handles, yellow bag with a brown strap, red bow knot on the cape | matches | s19, s44, s35, s76 |
| People are put in or on things | On a shark, a lion, a bus roof, a ladder, a wall, a bed, a shoulder | matches | s12, s13, s15, s14, s25, s51, s94 |

### Props in motion

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Picking up is not shown. The shot starts with the prop in the hand | Scissors are in his hand on the first frame. The carry starts with him already on her shoulder. The card is already held. Her hands are already in the mittens | matches | s44, s94, s102, s69 |
| Handing over: never in one shot, in any of six videos | Done in one shot twice (see above) | beyond it | s53, s76 |
| Holding without fingers: on the end of a straight arm, on two arms, or floating | Scissors on the end of an arm. Card on two arms. Bag strap in her teeth | matches | s44, s102, s73 |
| Magic objects float round the hands | No magic objects in this story | cannot compare | |
| A hard hand action is very short (0.3 to 0.6 s) or the hands are hidden | Hat onto the dog: 0.3 s. Bag onto the hook: 0.2 s. Cape swap hidden: 0.6 s. Cape tie: hands at her neck in view for about 0.8 s. So one action runs a little over | matches (s76 is just over, within noise) | s4, s35, s53, s76 |
| Putting a prop down, throwing: not seen in any of the six | We show both. The cape is thrown over her (0.4 s). The mittens drop into a bin (0.5 s). The bag falls from her teeth | beyond it | s76, s103, s75 |
| Props act by themselves | Wasp, bird, flying letters, swinging bag, stones jumping on the rail, a trembling glass of water, exploding papers, cape cloth | matches | s1, s7, s2, s42, s71, s60, s98 |
| Hand props are big, one flat colour, and a different colour from the shirt | Yellow bag on teal and blue. Green scissors on yellow and red. Cream mittens on teal. Red cape on yellow stripes | matches | s73, s44, s17, s11 |
| Damage stays | Mr Pell stays frozen from s1 to s100. His arms stay iced from s85b to s97. The bag is gone for good: papers in the air, then on the grass | matches | s1 to s100, s98 to s99 |
| Flat information props get their own short shot and never move | The tag (1.43 s) and the numbered drawer (1.46 s). Street signs sit inside acting shots instead | matches | s47, s69 |
| A status prop is fixed to a person | The cape, and blue skin | matches | whole video |

### Props that move by themselves, and how it is done

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Small moving things: paper, leaves, dust, sparks, petals | White dust floats in nearly every shot. Confetti, leaves, papers, ice chips, curtain | matches | s21, s27, s57, s98 |
| Broken bits mark what just happened (about 10 to 25 pieces) | About 8 to 10 sheets of paper after the train. Ice chips at each thaw, in the air. No bits were seen left on the ground in a later shot | short of it (in part) | s98, s99, s4, s92 |
| How it is done in Studio (weld, loose track, Motor6D, two copies swapped on the cut) | Cannot be read from the picture | cannot compare | |

## Backgrounds

### Plain is normal. Here is what makes plain look detailed

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Plain surface 38% to 66% of the picture. Old Souls 54% | 43.5% (40 to 49 across sample sets; 44 on all frames). On the busy side of the band | matches | 14 frames, 6 s to 161 s |
| One band at waist height | A peg rail with hooks in the home, a shelf in his room, fence lines outdoors | matches | s19, s23, s87, s43 |
| Posts that break the wall into parts | Bridge girders in 39 shots, lamp posts, gate posts | matches | s39, s72 |
| One small shape, repeated | Wall stripes in the past room, bunting, fence pickets, window panes, flower heads | matches | s49, s21, s1 |
| A grid on the ceiling or floor | Paving grid, hopscotch, railway sleepers, floor planks | matches | s27, s40, s44 |
| Rugs with a border | Cream rug with a red border. Hall runner with a border | matches | s23, s56 |
| A window onto somewhere else | Home windows onto sky and hill. A night window in the past room. Two shots look in through her window | matches | s20, s49, s57, s60 |
| Blur on the far wall | Not seen. Backgrounds look sharp at every size, by eye | short of it | s28, s38 |
| A fall into dark at the edges | At night, and in the birthday room (dark bottom edge). Not in day exteriors | short of it (in part) | s21, s72; not s11 |
| 4 to 5 layers of depth. Weak sets have 2 | Middle count 4, range 2 to 5, on 21 shots by eye. Wides have 4 to 5. Close-ups and the top-down shot have 2 to 3 | matches | s1 (5), s21 (5), s57 (5), s28 (2), s99 (2) |
| An object at the edge, close to the lens | In about 17 of 107 mid-shot frames: fountain rim, fence, watering can, balloons, bin, chalk, bag, quilt, blocks, flower box, ball. Almost all are wides and fulls. About 3 of 35 waist shots have one | matches on wides, short of it on waist shots | s1, s21, s25, s49, s57; missing at s11, s30, s46 |
| Shooting through a frame | Through a bus door, through girders, through a window with a flower box | matches | s16, s42, s57, s60 |

### Two ways to plan the sets

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Many small corners: at least 17 places in 172 s (Old Souls) | 9 built sets, about 24 different corners in 167 s, by eye | matches | s1 to s32 use 13 corners |
| One world, many angles | The second half is one place: the bridge holds 39 of 107 shots | matches | s58 to s98 |
| The same framing used twice, to show what changed | Bus roof with arms wide: her before, her after with the cape. Stamping seen twice. Sea and zoo seen again from her side | matches | s15 and s104, s22 and s65, s12 and s63 |
| One place under different light | The bridge in late gold, then at night. The street by day and by night | matches | s33 to s42, s70 to s98, s61 |
| One big landmark shape that names the world | The iron bridge. The yellow bus | matches | s34, s15 |
| Scale as the set: a tiny person against one huge thing | A red cape under 5% of the frame height on the span | matches | s34, s58, s70 |

### Surfaces, and the trend's look

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| No outlines on parts | None | matches | all |
| 2 to 4 colour families in a set (Old Souls 2.6; the 26 videos run 1.9 to 3.9) | 3.5 on the 14 frames (2.7 to 3.6; 3.1 on all frames). Upper side of the range | matches | |
| One surface per job | Knit, quilt, planks, brick, paving, iron, grass. Each does one job | matches | s18, s43, s26 |
| Large clean texture | Knit and quilt hold at phone size. The project's own notes say some dust is large near the lens | matches | s18, s50 |
| One texture on everything reads cheap | Not the case here | matches | |
| The trend's cheap look: box houses, flat light, no blur | Our houses are detailed. But our day shots share two of the three marks: flat light and no blur. The project's own notes call the sunny shots "clean and flat" | short of it (by day) | s9, s11, s104 |
| Bright, simple 3D is rising; a dark filmic look has few rivals and no proof | A market claim, not a picture measure | cannot compare | |

## Lighting

### The measured numbers

Same method as the report (see the first section). The bracket is the spread when the 14 sample points are moved.

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Brightness 23 to 46 in the nine built-and-lit videos. Old Souls 37 | 41.2 (38.9 to 51.0; 43.3 on all frames). Inside the band, in its upper half. A different 14 frames could read just over | matches | 14 frames |
| Dark share 15% to 52%. Old Souls 34% | 21.3% (12.6 to 28.3). Low side of the band | matches | |
| White share 0% to 5%. Old Souls 3% | 3.4% (1.1 to 5.0). The white caption is counted, as in the report | matches | |
| Colour strength 42 to 59. Old Souls 47 | 51.9 (41.8 to 56.0) | matches | |
| Old Souls shots range from 13 to 64 in brightness | Our shots range from 17 to 66. Day town averages 49.5. Night bridge averages 29.6 | matches | s70 (17), s18 (66) |
| Bright and pale reads as stock: brightness over 55 with white 12% or more, or colour under 30 | Not the case for the whole video. 15 of 107 shots are over 55. Two shots have white of 12% or more. The ending is the palest part: brightness 54.8, colour 35.2 | matches (the ending is the part nearest the line) | s18, s28; s100 to s106 |
| The numbers are a gate, not a goal | We pass the gate. That proves nothing more | matches | |
| Vault look gate (`look_metrics.py`, against stored Old Souls stills: brightness 45.8, black share 15.1%) | Average of our 14 frames: brightness 42.4, black share 12.9%. Its sharpness and detail numbers do not compare, because the upload sizes differ | matches | |

### What good lighting looks like in the frame

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| You can see where the light comes from | At night, yes: lamp, moon, street lamps, bridge lanterns, the train's lamp. In day exteriors (about 45 shots) no source is in the frame | matches at night, short of it by day | s44, s58, s61, s83; not s1 to s18 |
| Windows glow as shapes | School windows, night houses, the train | matches | s31, s62, s83 |
| Warm and cool in the same frame | Night bridge: a yellow and red boy against navy and a blue girl. The past room: amber with a navy window. Not by day | matches at night | s76, s49 |
| One colour wash per place | Red minus blue by part: day town +9, gold bridge +5, his room +34, the past +23, night bridge -10, morning +5 | matches | |
| Memory shown by drained colour (or the reverse) | The past room has an amber wash (colour 55). The short day flashbacks have no treatment at all: colour 45 to 49, the same as the day scenes. They read as memory only because they cut from night to day | short of it (in part) | s49 to s55; s63 to s65, s87 to s89 |
| The story's turn changes the whole colour | The frame goes from day to night when he finds the name (s42 to s43). At the turn itself the frame stays navy and only her skin changes. The whole colour changes 13 s later, night to morning (brightness 31 to 55) | short of it (in part) | s90 to s92, s100 |
| A bright patch on the ground with dark edges | Lamp pools in the past room, the hall and the night street. Even light by day | matches at night | s49, s56, s61 |
| A darker wall behind the person, in place of a rim light | At night, yes. By day the head sits against bright sky or a cream wall | short of it by day | s11, s23, s28 (white 17.5%) |
| Haze and glow round lights | Lamp bloom, a halo on the train's lamp, the moon | matches | s44, s90 |
| Plain sun works for outdoor comedy | The first 32 shots are plain-sun comedy | matches | s1 to s32 |

## Scripts

### The middle script

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Length: middle 132 s. 28 of 65 run 140 to 180 s | 166.6 s | Matches (the long group) | 4,999 frames at 30 a second. Same length as Gneef's middle (166 s) |
| Words: middle 510 (10M+ group 529) | 569 | Matches | `words.json`, 569 timed words |
| Speed: middle 256 words a minute over the whole runtime. Half sit between 233 and 273. Slowest narrated hit 160 | 205 | Short of it | 569 words / 166.6 s. The vault's own rule is about 205 (`workflow/decisions.md`). The same words at 256 would run about 133 s |
| Voice: first person, past tense (56 of 65) | First person, a child, past tense. The last 8 s switch to present tense | Matches | "In our house, I wear it." 14.6 s. "Today it's Wren's" 158 s on |
| Speaking voices: middle 3 (people with a spoken or quoted line) | 2 named people (the brother, Wren) plus the school's "baa". 14 quoted lines, 10 speech tags. One voice reads them all | Matches (just) | First quote 38.7 s, last 165.2 s |
| Where the turn lands: 69% of the way in (74% on the 10M+ ones). Half of the long ones fall between 57% and 76% | The fix: "And then I got it." at 131.3 s = 79%. Wren laughs at 141.0 s = 85%. An earlier reveal (the name on the tag) lands at 65.1 to 69.5 s = 39% to 42% | Short of it (a little late) | Two turns, as the note says several stories have. The reader counted the one that reverses the narrator's situation, so 79% is the fair match |
| Gap after the last word: 0.8 s (57 of 65 within 1.5 s) | 0.32 s | Matches | Last word ends 166.28 s, file ends 166.6 s |
| Spoken ask: none in 49 of 65 | None | Matches | No like, follow or comment line anywhere in the script |
| Words per sentence: 8.5 | About 6.5 (88 sentences, middle 6, longest 21) | Beyond it (shorter) | Counted from the script's own full stops. The report counted auto-captions, so its figure is rough |
| Reading level: about US grade 2 to 3 (middle 2.6) | Below grade 1 | Beyond it (simpler) | 1.14 syllables a word. Only five words have 9 letters or more. No stacked adverbs |
| First-person words: middle 7% of all words (first 36 scripts) | 11% | Beyond it | 64 of 570 |
| Speech tags: middle 3 a script, under one per 100 words | 10 tags, 1.75 per 100 words | Beyond it (more talk) | "I said", "she said", "Wren screamed", "she yells" |

### The order things happen in

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| 0 to 6 s: the rule, in the first sentence | The rule is the whole first sentence. It ends at 5.06 s | Matches | "In this town, if you get too scared, you freeze, and only laughing thaws you out." |
| About 21 s: where the narrator stands in the rule (half between 15 and 30 s) | 14.6 to 16.1 s | Matches (a touch early) | "In our house, I wear it." |
| The narrator's own stake | He has nothing to lose until late. He is the safest person in town at 14.6 s. His first cost is at 57.6 to 61 s (he sends his sister away). The danger to her is plain at 83.7 to 89.6 s (empty bed, the train) | Short of it | See "The opening" below |
| About 45 s: the trouble (half between 31 and 58 s) | 48.2 s = 29% | Matches | "Then my friends dared me to walk the train bridge" |
| About 99 s (74%): the turn | 131.3 s (79%) | Short of it (a little late) | As above. In seconds it is later because the video is longer |
| Last word, then cut within about a second | 0.32 s | Matches | |
| December hooks: rule and the narrator's own deadline in the first two sentences (11 uploads) | Rule in sentence 1. The narrator comes in sentence 7, with a privilege, not a deadline | Short of it | Sentences 2 to 6 are Mr. Pell and the capes, 5.4 to 14.6 s |
| 46 of 65 open with a stock opener | Opens "In this town" | Matches | The report also says the fastest new starters do not use it |
| "You see" starts the second sentence in 20 of 65 | Not used | Cannot compare | A habit of a few channels, not a benchmark |
| Very short sentences. The narrator places himself in about four words | Six words | Matches | "In our house, I wear it." |
| First word within half a second of frame 0 (all 64) | 0.30 s | Matches | `words.json`, first word |
| Sound words written into the script (14 of the first 36) | "baa" four times, used as a refrain | Matches | 46.9, 56.2, 81.4, 149.1 s |
| The 20 to 45 s stretch: three or four one-line examples, each naming a person and a prop, each a sight gag | Five one-line habits of one named person, each with a thing: mittens in July (23.3 s), doors with her teeth (26.4 s), stamped feet for clapping (29.3 s), a headbutt "like a goat" (33.6 s), following and shaking (35.5 s). Then two lines of talk (38.7 to 41 s) | Matches | All five are about Wren, not about five townspeople |
| The turn is said in plain words (14 of 65) | Yes, twice | Matches | "And I remembered." 69.8 s. "And then I got it." 131.3 s |

### What the hits share in story build

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| The fix is hidden in the rule's own wording (11 of 18 rule stories at 10M+) | Yes. "Only laughing thaws you out" is in the first sentence (3.4 to 5.1 s). The fix is making her laugh (141.0 s) | Matches | The way he does it (the goat hug) is planted apart from the rule, at 33.6 s and 81.4 s |
| The hero's flaw is the tool that wins. The mocked thing, planted in the first 30 s, solves it | The mocked thing is the tool: the goat headbutt. But it is the sister's, and the one who mocked her uses it | Matches (with a swap) | Planted 33.6 s. Mocked 43.8 to 47 s. Used 138.2 to 140.3 s |
| Nothing new is introduced at the turn | Nothing new. "When your arms are frozen, you hug with your head" re-reads the mittens (23.3 s), "won't hug me" (32.5 s) and the headbutt (33.6 s) | Matches | The chicken joke at 118.3 s is new but is there to fail |
| One prop comes back: planted, reminded, paid off | Several do. Cape: 7 mentions (12.7, 62.0, 75.4, 113.7, 115.3, 128.6, 159.2 s). Mittens: 4 (23.6, 91.8, 102.3, 143.7 s). Bag: 4 (51.9, 86.9, 107.5, 153.0 s). Mr. Pell: 5.7 and 156.5 s. The bus roof: 20.9 and 161.6 s | Beyond it | Six things return, not one. That is a lot to hold in 167 s |
| The last line reuses something from earlier (at least 24 of 65) | Yes. The two lines from 38.7 to 41 s come back as the last two, with the speakers swapped | Matches | "What are you so scared of?" / "You." at 163.0 and 165.2 s |
| No Short over 1M ends on a cliffhanger or a "Part 2" | Ends closed | Matches | |
| Long hits keep 8 to 20 s after the danger ends (7% to 16%), then cut on the last word | 12.2 s after "It didn't get us" (154.4 s), or 20.2 s after "she ran" (146.4 s). 7% to 12% | Matches | The coda fixes Mr. Pell and turns the roles round |
| Low-then-high is the common shape (36 of 65) | High, low, high. It opens bright and cocky, drops at 57.6 s, and ends warm | Matches (at the end only) | The start is not low. The one who is mocked is the sister, not the narrator |
| Dark endings at 10M+ all hand out justice | The ending is warm, so this does not apply. Still, the narrator pays: the bag is lost (152.3 s) and he ends up the one in mittens | Cannot compare | |

## Characters and character movement

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Almost everyone is the plain six-block body. A special body only for the standout | Every person is the six-block body. The animals are models | matches | all |
| One or two people in most shots | About 93 of 107 shots, by eye. About 14 crowd shots | matches | crowds at s8, s21, s29, s31, s81 |
| Told apart by hair, one clothing idea, one colour | Brother: messy dark hair, yellow stripes, red cape. Wren: pigtails, teal jumper, cream mittens. Mr Pell: straw hat, braces, moustache | matches | s11, s17, s5 |
| Faces are flat pictures that get swapped. The Old Souls hero has at least six, several inside one shot | The brother shows at least 12 different faces in the mid-shot frames. Three faces inside one 1.9 s shot, and again inside s93 | beyond it | s11, s30, s43, s48, s60, s66, s79, s85b, s86; s24 |
| GBloxzs: a moving mouth, and tears that grow over a second | Mouths change about every 0.3 s on the spoken shots. Tears are four fixed blue beads. They do not grow | short of it (against the best one only) | s27, s79, s105; s38, s48 |
| Age shown with hair, glasses, clothes | Old lady: grey bun. Mr Pell: moustache. The children's younger selves use the same body | matches | s10, s5, s51 |
| Crowds are cheap: dark backs, or many people in one colour and shape | Our crowds are full colour, face the lens, and each has a face. About 12 at the party, 25 in the yard, 16 in the two walls. More work than the hits spend | beyond it | s21, s29, s31 |
| Custom cartoon faces and chunkier bodies are spreading | Custom drawn faces, standard body | matches (faces) | |
| The new bare style: pale blank figures, square picture, no captions | Not our style | cannot compare | |
| A walk leans about 30 degrees, a sprint about 45 | The sprint lean is set to 13 degrees in the code (`acting.luau`). It reads as 15 to 20 by eye | short of it | s62, s66, s94 |
| Runs go straight at the lens | Most do. One run goes away from the lens | matches | s62, s66, s94 to s96; s61 |
| A contest is two leaning bodies and a moving line | No contest in this story | cannot compare | |

## Animation

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| One big pose per shot. The cut does the changing | One big pose in most of the 20 shots studied in strips. Two or three in the action shots | matches | s44, s93, s102; s24, s53, s75 |
| Shots with someone doing something: Old Souls about 40 of 48 (83%), Sorry 30 of 36 (83%), Xenost 18 of 24 (75%), GBloxzs 14 of 24 (58%) | 81 of 104 shots that have people (78%), by eye, on every shot. The 23 that do not are mostly close-ups of a face and standing waits | matches (5 points is inside counting noise) | not doing: s17, s28, s33, s40, s57, s64, s73, s87 |
| Hand animators are still hired for this | Ours is moved by code. Not a picture measure | cannot compare | |
| Pose to pose: each pose held 0.2 to 0.5 s, then a jump to a very different one, with a new face each time | Ours moves on smooth curves of 0.3 to 0.6 s, then holds the pose for 0.7 to 2.2 s. Faces do change during the hold. Fewer poses, longer holds, no snap | short of it | s24 (0.7 s hold), s93 (1.2 s), s44 (2.0 s), s105 (2.2 s) |
| Talking is one arm moving on each word, with the mouth picture changing each time | The mouth changes each time. The arm beat is there in one of three spoken shots checked. In the other two one arm pose is held | short of it (in part) | s79 yes; s27, s105 no |
| Big feeling tips the whole trunk, about 30 degrees | Whole-body moves: falls to his knees, head thrown back, a 45 degree lean into the bump | matches | s82, s92, s24 |
| A strike is wind-up, cut, reaction. The hit is on the cut. A white smear for one or two frames. No contact frame | Our headbutt is one shot: lean in 0.5 s, a contact frame, he sits down in the same shot. No smear. It is a soft bump by design, so this is a different job | beyond it (we show the contact the hits hide) | s24 (34.1 s), s88, s90, s100 |
| A hug: slide together in about 0.25 s, bodies overlap, small hearts cover the join | Her mitten arrives in 0.5 s, the bodies overlap, and the big mittens cover the join. The forehead hug is held side on with a sparkle at the join | matches | s93, s88, s90 |
| A crowd is a moving texture: several hundred tiny people from high up | One high shot of about 25. Same idea, a tenth of the size | short of it (in scale) | s29 |
| The weak example: one pose carried through a whole shot reads as stiff | Our runs move arms and legs. But three or four long shots hold one body pose for 2 s or more, with only the face changing | short of it (in those shots) | s105 (2.25 s), s44, s45, s102 |

## SFX and VFX

### Sound

The report has almost no sound benchmarks. Nobody heard any of the videos it studied.

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| 80 of 83 YouTube videos credit only "Original Sound" | The credit on our page was not read | Cannot compare | The song is the owner's own file, not one from YouTube's picker |
| Sonic Rants lists its music tracks in the description | Not listed | Cannot compare | One channel's habit, not a benchmark |
| 8 of 31 written descriptions name tools or credits. ElevenLabs is among them | No tools or credits named | Cannot compare | |
| The usual narrator is said to be an ElevenLabs AI voice (unchecked claim) | An ElevenLabs stock voice ("Adam"), one take, pitched up 3.5 semitones, a delivery tag on every line. The same voice as the six videos before it | Matches (same tool) | `notes.md`, voice take 1 |
| First word within 0.5 s of frame 0 | 0.30 s | Matches | |
| Sound words written into the script | "baa" four times | Matches | |
| Music choice, mix, loudness, effects per minute: all unknown | One song from start to end. Its level changes six times: full at 0 s, down at 61.3 s, lower at 84.9 s, lowest at 123.7 s, up at 138.2 s, full again on her laugh at 141.1 s | Cannot compare | `make_sounds.py`, the BED line |
| (no benchmark) Effects | 181 effect cues. 169 one-shots (65 of them footsteps) and 12 background layers (wind, waves, engine, clock, wasp) that cover about 79 s. 51 different sounds. About 61 one-shots a minute, 37 without footsteps. Busiest from 90 to 150 s. 15 laugh or cheer cues. No birdsong, at the owner's word | Cannot compare | `make_sounds.py`. Every cue is tied to something seen on its shot card |
| (no benchmark) Who heard it | Nobody heard the mix before it was sent. It was measured only | Cannot compare | `state.md`: "measured, never heard by a person before the final was sent" |
| Viewers praise story first, then acting. No top comment complains about an AI voice | Our comments were not read | Cannot compare | |

### Captions (the words on screen)

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Gneef family: one small lowercase word at a time | One word at a time, lowercase. Capitals only on names and "I" | Matches | `make_captions.py`, style "oldsouls" |
| No emoji in the captions of the strong channels | None | Matches | |
| Where the caption sits | Picture part | Cannot compare here | It is raised on three shots so it does not cover a face or the tag |

### Visual effects

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| In the 3D scene: wind lines, glow, tears, one particle colour per person | Frost (blue skin, ice blocks, icicles), ice chips bursting, bead tears, lamp glow and halo, a claw shadow, confetti, flying papers, grit behind running shoes, white dust. No wind lines | matches | s3, s85b, s92, s38, s90, s49, s98 |
| One cut that acts like an effect | None | short of it (not used) | |
| Flat overlays added in the edit: anger marks, a magnifier, a stopwatch, a comic word | None | cannot compare (not used; the Gneef family does not lean on them either) | |
| No video is busy. An effect shows up when the story needs the viewer to notice one thing | The frost and the ice are tied to the rule every time. The white dust is not: it floats in nearly every shot, whatever the story is doing | matches (the dust is the one effect with no story job) | frost at s3, s50, s63, s64, s85b, s92; dust in all sheets |

## Camera, captions and editing

### Cut rhythm

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| 49 to 65 shots a minute on six of seven videos. PurpleHat 28 | 38.5 (107 shots in 166.6 s). The teardown's own scan reads 112 shots, 40.4 a minute. About a fifth fewer cuts than Gneef's 49 to 50 | short of it (a real gap, measured on every frame; still inside the full range of 28 to 65) | whole video |
| Middle shot 0.8 to 1.2 s. PurpleHat 1.8 s | 1.54 s (1.5 by the teardown's scan). 10 shots are under 1 s | short of it | |
| Longest shot 1.8 to 3.6 s. PurpleHat 6.0 s | 2.68 s. Five shots run over 2.4 s | matches | s51; s25, s74, s79, s95 |
| The camera is almost never still: 0 to 1% of samples 0.2 s apart unchanged. PurpleHat 12% | 0.6% by the teardown's measure. 0% with the caption band masked | matches | |
| Old Souls: 12 shots, 12 angles in the first 16 s | 11 and 11 | matches | see "The opening" |
| Straight-down views, foreground layers and scale shots are the standout angles | One straight-down, one high crowd view, low angles, through-a-frame shots, scale shots | matches | s99, s29, s39, s57, s34 |
| Shot sizes (from the note): Old Souls about 8 wides and 5 close-ups in 48 frames | By the plan: 28 wide (26%), 32 full, 35 waist, 8 close (7%), 4 inserts | matches | `shots.md` |
| First frames: 14 of 33 show the rule, 9 of 33 start in blur | Shows the odd thing, no blur | matches | see "The opening" |

### Captions

| Benchmark, and its number in the report | What our video does, measured | Verdict | Evidence |
|---|---|---|---|
| Gneef family: one small lowercase white word, about 66% down. A word spans about 12% to 25% of the width | One lowercase white word with a dark outline. Centre 68% down. A word spans 15% to 28% of the width. Small letters are 2.6% of the frame height. Names keep their capital | matches (a touch larger; within noise) | 0.9 s, 2.2 s, 3.0 s, 55.9 s |
| Xenost: one ALL CAPS word near the top, about 14% down | Ours moves to the top (10.5% down) in three shots, to clear a face or the tag. Still lowercase | matches (used as the exception) | s95, s96, s102 |
| Phrase captions with one coloured word | Not used. A different family | cannot compare | |
| No emoji in the captions of the strong channels | None | matches | |
| Many videos build text into the world | At least 12 worded props | matches | see Props |

## Likes, views, comments, shares and saves

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Likes per 1,000 views: 16.8 on the 35 videos at 10M+, 20.8 under 100K. The numbers note gives 15.9 for hits and 19.1 for ordinary uploads, and 10 to 25 as the usual band. Single videos run from about 7 to 68 | A first-day reading only: above the report's typical rates, inside the range between channels | Cannot compare yet | The public view count lagged the like count on day one, and the counts were still moving. No finding is built on this |
| Comments per 1,000 views: 0.08 at 10M+, 0.26 under 100K | Unknown on day one | Cannot compare | |
| Hits have lower rates than ordinary uploads. The rate falls as a video spreads | A young video on a small channel is expected to read high | Matches what the report expects | "A high rate does not mark a hit; it mostly marks a small or fresh video seen by fans" (numbers note) |
| A low like rate does not mean a weak or fake video | Noted | Cannot compare | |
| Top comments: on 6 of 10 hits the top comment argues with the rule. On 4 of 10 they quote a line | Our comments were not read. The script gives people things to argue with: why a headbutt thaws a stranger when "every joke" failed, why nobody tickles, why she never told him | Cannot compare | The refrain "baa" is an easy line to quote |
| Xenost pins its own question. One got 666 replies | Not known whether anything is pinned | Cannot compare | |
| No top comment complains about AI or the animation | Not read | Cannot compare | |
| Shares and saves | YouTube shows neither | Cannot compare | |
| TikTok rates (likes 123 to 143, shares 7 to 9, saves 12 to 16 per 1,000) | Not posted on TikTok as far as this check knows | Cannot compare | |
| TikTok by kind: sad twists and jokes get shared, romance gets saved | This is a sad twist that ends on a joke, the most shared kinds there | Cannot compare | A fit in kind only. No numbers |

## Descriptions, tags and hashtags

The report says plainly: inside one channel, hits and misses wear the same kind of title, and none of the page text explains a hit. These rows show only whether the page carries the marks of big channels or of small ones.

### Titles

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Length: 5 words and 24 characters at 10M+. 8 words and 41 characters under 100K | 5 words, 34 characters, plus one emoji | Matches on words. Between the two on characters | "Never Call Your Sister Scaredy-Cat" |
| Has an emoji: 71% at 10M+, 49% under 100K | One emoji | Matches | |
| Has a hashtag: 11% at 10M+, 24% under 100K | None | Matches | |
| Starts "In this town" or "In this world": 6% at 10M+, 22% under 100K | Does not | Matches | The spoken script does open that way |
| Says "Roblox story" or "Roblox animation": 0% at 10M+, 14% under 100K | Does not | Matches | |
| Says "Part 2": 2% at 10M+, 9% under 100K | Does not | Matches | |
| Title kinds on 15 channels: "Never / Everyone / If" rule titles have 29 at 10M+ in Popular lists but a Latest middle of 54K. Short names have a Latest middle of 723K | A "Never ..." rule title | Cannot compare | The report calls this mostly a gap between channels, not a lever |

### Descriptions

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| 32 of 83 are empty. 20 are hashtags only | Hashtags only | Matches | `#viral #shorts #entertainment #roblox` |
| Gneef, Blocko, Baseplate and SeerMaster use one fixed line: `#shorts #roblox #entertainment #viral #relatable` | Four of those same five tags, in another order | Matches | Whether our line is the same on every video was not checked |
| Of 31 with real text: 9 ask a question, 5 ask for a subscribe, 2 carry a link, 8 name tools or credits | None of these | Matches the plain group | |

### Hidden tags

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| 30 of 45 channels use none. Blocko 10 to 12, Spok 8 to 9, Gneef the same 54 on every video | Four: roblox stories, free in this town, roblox, roblox video | Short of it (not needed) | "free in this town" is not a phrase the report found anywhere. It ties the page to the "In this town" label, which the report calls the packaging of small channels |

### Other page marks

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| 45 of 83 videos are marked "Auto-dubbed". Small channels mostly do not have it | Not found | Short of it | It may not be open to the channel yet, and the page was only hours old |
| "Made with AI" label on 2 of 83 | Not found | Matches | |
| Categories are split with no pattern | Film & Animation (9 of the 69 read. Spok and Kip use it) | Cannot compare | |
| TikTok captions, five hashtags, hashtag sizes | Not on TikTok | Cannot compare | |

## Story types and the biggest hits

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Story type, by "the engine that resolves the story" | **Rule, plus a loved one in danger.** A sibling is frozen on a train bridge and is saved through the rule. It also borrows from two other types: the gag list of "one family member with one strange thing" (22 to 38 s) and the swap of "the mocked thing wins" from the underdog type | Cannot compare (one reader's call) | Many stories fit two boxes, the note says |
| That type: 4 videos, middle 350K, biggest 3.1M. The lowest row in the table | Our type by label | Short of it (on paper) | The note warns against reading much into it: four videos, two from channels with a middle near 30K. It lists "a loved one taken or in danger, fixed through the rule" among the biggest kinds, on four channels |
| Bond at stake: sibling. 15 videos, middle 3.7M, the lowest of the bond rows | A sister | Short of it (on paper) | Same small-sample caution |
| Rule world or not: 46 with a rule (middle 5.5M), 19 without (10.5M) | A rule world | Cannot compare | |
| Comedy has a middle of 16.4M | Comic for the first 48 s and the last 12 s | Cannot compare | Not a comedy by type |
| The very biggest Roblox Shorts are not narrated stories | Narrated, 569 words | Short of it | A different kind of video |
| Rose in December 2026: parent as the villain, hidden-power underdog against a tyrant, bully stories with no magic, a monster tied to a parent's love, grief in a rule world, 31-second horror | None of these | Not on the rising list | |
| Falling: second helpings of the same idea, numbered Parts on small channels, the stock "everyone has a power except me", "never open the door", a mother's sacrifice with no twist | None of these. It is a new idea for the channel, it is closed, and the sacrifice (she gave him her cape) comes with a twist | Not on the falling list | |
| Search sweep: rule world. 955 found, 72 over 1M, 41 fresh hits. 610 new uploads in 3 days, 71% of them under 10K. "Most crowded. Still pays the few who break through" | This video is in that kind | Short of it (crowded) | The report: these are not odds |
| Search sweep: family member, strange trait. 324 found, 46 over 1M. "Crowded, rising" | Partly in this kind too | Cannot compare | Sister stories were among the sweep's fresh hits in late December |
| Open kinds: karma, true story, grandpa, pet | Not one of them | Short of it | |
| The new starters that hit fastest do not use the "In this town" opener | The script uses it. The title does not | Short of it (spoken words only) | Two of the channel's last seven scripts open that way |
| Silent sad mini-films are the newest pocket | Not silent | Cannot compare | |

## How long the channels have been up

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| Most channels are months old. The wave broke in October and November 2026 | Channel facts are kept out of this public file | Cannot compare | |
| First Short over 1M came a middle of 3 days after the first visible Short (winners only) | Not written here | Cannot compare | |
| Two lengths work: 75 s or less (25 channels) or 2 minutes and over (46 channels) | 167 s, in the long group | Matches | Gneef 166 s, Baseplate 163 s, Kip 167 s, GBloxzs 165 s |
| Among hits under four months old, 34% run 2 minutes or more | A long one | Matches | The six videos before it were short (scripts of 119 to 239 words), so the channel has now made both lengths |
| Uploads a day: quality channels 0.7 to 4.1, factory-like ones 5.8 to 9.7 | Upload dates were not read. The project log shows about one finished video a day over the last week | Cannot compare (looks like the low end) | `state.md` of the last seven projects |
| How each channel says it is made | Our channel's About page was not read | Cannot compare | |
| Spanish channels are as big or bigger. Big channels let YouTube dub | No auto-dub found | Short of it | See "Other page marks" |
| December 2026 brought near-copies | Not a copy of anything in the report | Matches | |

## How they are made

| Benchmark (report) | This video, measured | Verdict | Evidence |
|---|---|---|---|
| By hand: hired Moon Animator 2 or Blender animators | Built in Roblox Studio from code: sets, acting and cameras are scripts, written by an AI agent and steered by the owner, who approved the script, the rough cut, the first clip, the draft and the final | Cannot compare (a different route) | `gates.json` holds five approvals in the owner's words. The report's "Where the researchers disagree" names this route (an agent working inside Studio) |
| Time by hand: 3 to 6 hours for a simple 60 to 100 s video (one seller's estimate) | About 37 hours by the clock for 167 s, against a budget of about 6 | Short of it (slower) | `notes.md` |
| Time with AI: a claimed 20 minutes up to most of a day | About 37 hours | Short of it (slower) | Most of it was rework after the owner's notes |
| Recording in Studio: hide the interface and record the screen. Staff settings 3840x2160, 60 frames a second | Frames are saved by `record.py` at 30 a second. The final is 1080p | Cannot compare | Picture part |
| Faces: a decal whose texture is swapped | Face module in the project. Mouths move on 12 listed shots | Matches (by the files) | `studio/Faces.luau`, `shots.md` |
| Course sellers: Claude plus Blender plus ElevenLabs | ElevenLabs voice. Studio, not Blender, for the scenes | Cannot compare | |

## AI slop versus quality

Careful and factual. The report says only "says so itself" is firm, and that YouTube judges a whole channel, not one video.

### What tells them apart, strongest first

| Sign (report) | This video and channel | Verdict | Evidence |
|---|---|---|---|
| 1. The channel says so | Nothing on this video's page says how it was made. The channel's About page was not read | Cannot compare | |
| 2. YouTube's label | No "Made with AI" label found | Matches the 81 of 83 | |
| 3. Characters that are not Roblox bodies | Roblox bodies | Matches quality | |
| 4. A copied channel name | Not a copy of a name in the report | Matches quality | |
| 5. One title template on every video | Not one template, but two stems cover five of the last seven titles: "Never ..." three times, "My Dad ..." twice | Short of it (partly templated) | Both stems are common among hits, the report's title count shows. Repeated stems are still what a template check reads |
| 6. Upload speed | About one a day by the project log. Far under the 5.8 to 9.7 of the channels called factory-like | Matches quality (roughly) | Upload dates not read |
| 7. Glitches in the picture (weak) | Picture part | Cannot compare here | Known faults are listed in `notes.md` |
| 8. The script (weak): grade 8.4, 188 words a minute, long formal words, stacked adverbs, no object or habit of the narrator's own, a lesson said outright, a plain subscribe line | Below grade 1, plain words, many objects and habits of its own, no lesson said outright, no subscribe line. Only the pace (205) sits nearer the weak example than the middle | Matches quality | |
| 9. Like rate | Not useful, the report says | Cannot compare | |
| 10. An AI voice | Not a sign, the report says. This video uses one | Matches | |

### The rest of the section

| Benchmark (report) | This video and channel | Verdict | Evidence |
|---|---|---|---|
| The four tiers | By how it is made, the closest tier is "AI-assisted". That tier is only firm when a channel says so itself, and ours was not checked | Cannot compare | The owner's aim, in his words: "show that we have an actual person behind these and not just a robot trying to push out content" |
| Middle views: quality 4.0M to 4.8M, AI-assisted 455K to 694K, AI-drawn 19 to 6.5K | Our counts are not written here | Cannot compare | |
| Viewers praise story first, then acting, then proof a human made it | Story: strong by the build rows above. Acting: picture part. Proof of a human: none visible on this page | Short of it (on proof) | |
| YouTube allows an AI voice | Uses one | Matches | |
| The risk is YouTube's "generic or repetitive" test on a whole channel: template-made videos, the same situation and outcome again and again, templated storylines | What repeats: two title stems, one hashtag line, the same tags, the same voice. What does not: the stories. The last seven scripts have seven different ideas and lengths from 119 to 569 words. Two open "In this town", four open on something the narrator did, one on a fact about his dad | Mostly matches quality | The policy allows a series where each video has its own storyline |
| Hand-made channels have been hit too | Noted | Cannot compare | |
| From 1 February 2027, Shorts ad sharing needs 10M qualified Shorts views in 90 days | Our counts are not written here | Cannot compare | |

## The 25 leads from the teardown, marked for this video

| # | Lead | This video | Note |
|---|---|---|---|
| 1 | Leave the page plain | Partly | Title, emoji and hashtag line fit. The four hidden tags are not needed |
| 2 | No spoken ask | Done | |
| 3 | Pin one question, and write rules people can argue with | Partly / cannot tell | The rule has loopholes to argue over. Whether a question is pinned was not read |
| 4 | Check the idea against the falling list | Done in effect | The idea is not on the list. The report came after the script |
| 5 | Rule and the narrator's own deadline in the first two sentences | Not done | Narrator in sentence 7, at 14.6 s, with no deadline |
| 6 | One prop written in three times | Done | The cape seven times. Mittens, bag, Mr. Pell and the bus roof also return |
| 7 | Hide the fix inside the rule's wording | Done | "Only laughing thaws you out" |
| 8 | If the ending is dark, someone gets what they earned | Does not apply | Warm ending. The narrator still pays |
| 9 | Make the rule something worn, with a word or number on it | Partly | The cape is worn, but its word is readable for 3 s of 167 s and is a name, not the rule. The rule's own mark, blue skin, is on bodies from the first frame |
| 10 | Make that prop change at the turn | Done | Skin thaws inside the shot at the big moment (s92). The cape changes owner at 113.1 s and 158 s |
| 11 | Story prop 1.5 to 2 times true size, in the one strong colour | Partly | The mittens are about 1.6 to 2.6 times true size and grow through the video. The cape is true size. One red only: the cape |
| 12 | A big bright grab point on every worked object | Picture researcher | |
| 13 | Stage holds, not handovers | Picture researcher | |
| 14 | One thing that moves by itself in each set | Picture researcher | |
| 15 | Band, repeated shape, glow, an opening in the far wall | Picture researcher | |
| 16 | Four layers of depth, one object near the lens | Picture researcher | |
| 17 | Measure brightness and white share | Picture researcher | |
| 18 | Show the light source, change the colour at the turn | Picture researcher | |
| 19 | Count the shots where someone is doing something | Picture researcher | |
| 20 | One big pose per shot, six or more faces for the hero | Picture researcher | |
| 21 | Check the cut rate | Short of it | 38.5 shots a minute (40.4 by the teardown's own scan), middle shot 1.54 s, longest 2.68 s. The usual is 49 to 65 and 0.8 to 1.2 s |
| 22 | A sad or warm family story told mostly in pictures | Partly | Warm family story, yes. Told in 569 words, not mostly in pictures |
| 23 | A karma, true-story, grandparent or pet story | Not done | It is a rule world, the most crowded kind |
| 24 | One video under 75 s | Not this video | The six before it were short |
| 25 | Show proof of a human | Cannot tell | Nothing on this page. The stories do not repeat a template. The title stems do repeat |

## Where this video already does what the hits do

### The picture

1. **The lighting numbers sit in the best band.** Brightness 41, dark 21%, white 3.4%, colour 52, plain 44%. All five are inside the range of the nine built-and-lit videos.
2. **The prop changes at the beat, and it returns.** Skin thaws inside the shot at the big moment (s92). The cape, the mittens, the bag and Mr Pell each come back three times or more.
3. **Faces.** At least 12 on the brother, against six on the Old Souls hero, with swaps inside one shot (s24, s93).
4. **Sets and depth.** About 24 corners in 167 s, a middle count of 4 depth layers, openings in the far wall, the same framing used twice (s15 and s104), one place under two lights.
5. **People are doing things, and the picture never stands still.** 78% of shots show an action (Old Souls 83%). 0% of samples are unchanged. Pick-ups are never shown: the prop is in the hand when the shot starts (s44, s94, s102).

Also in line: one-word lowercase captions at 68% down, 11 set-ups in the first 16 s, grab points, words on props.

### Words, story, sound and page

1. **The fix is inside the rule's first sentence.** "Only laughing thaws you out" is said at 3.4 s and pays off at 141 s. The report calls this the clearest shared move of the 10M+ rule stories.
2. **The mocked thing is the tool, and nothing new arrives at the turn.** The goat headbutt is planted at 33.6 s, mocked at 43.8 s and used at 138.2 s.
3. **Things come back.** The cape is written in seven times, and the last two lines are the lines from 38.7 s with the speakers swapped.
4. **The ending has the hits' shape.** 12 to 20 s of story after the danger, a cut 0.3 s after the last word, no ask, no cliffhanger.
5. **Plain words and a plain page.** Below grade 1, first word at 0.3 s, a 5-word title with one emoji, no "Roblox story", no "Part", one hashtag line.

## Biggest gaps, largest first

### The picture

1. **Cut rate.** 38.5 shots a minute and a middle shot of 1.54 s, against 49 to 65 and 0.8 to 1.2 s. Shows in any shot over 2 s: s51, s74, s79, s95, s44 to s45. *Cheapest fix next time:* on the shot card, give every shot over 1.8 s a second set-up of the same pose (a cut-in or a reverse). No new animation is needed. Caveat from the report itself: PurpleHat cuts 28 times a minute and is a hit, so this is a lead, not a rule.
2. **Pose rhythm inside the shot.** Ours eases into a pose and holds it 0.7 to 2.2 s. The hits jump to a new pose every 0.2 to 0.5 s. Shows at s105, s44, s102, s27. *Cheapest fix:* in any shot over 1.5 s add one more key pose per second, jumped without easing, each with its own face. In spoken shots, one arm beat per word (s79 already does it).
3. **The rule cannot be read off the worn prop.** The cape's word is on screen for 3 s of 167 s. *Cheapest fix:* in the next story, put the rule's word or number large on the thing that is worn, where every waist shot shows it, and let it change at the turn.
4. **Day shots are the weak light.** No light source in frame, a bright sky or cream wall behind the head, no fall into dark, no blur. The ending is the palest part (brightness 55, colour 35). Shows at s11, s23, s28, s100 to s106. *Cheapest fix:* for each day acting spot, put one darker surface behind the head and one light shape in the frame, then measure that part by itself before recording.
5. **Run lean.** 13 degrees in the code, against about 30 for a walk and 45 for a sprint. Shows at s62, s66, s94. *Cheapest fix:* one number in the sprint function. Test one run at 35 to 45 before it is copied into shots.
6. **Handovers are shown.** The cape changes owner inside one shot at s53 and s76, with a tie held in view for about 0.8 s. The hits cut and swap. *Cheapest fix:* giver holds it out alone, cut, receiver already wears it.
7. **Nothing near the lens in waist shots.** About 3 of 35 waist shots have an edge object, against most wides. Shows at s11, s30, s46. *Cheapest fix:* park one thing (post, rail, shoulder, the story prop) within a few studs of the lens at each acting spot.
8. **Memory and the turn are not marked by colour.** Day flashbacks (s63 to s65, s87 to s89) look like the day scenes, and the frame stays navy at the turn (s90 to s92). *Cheapest fix:* one "memory" grade applied in the edit, and a colour change on the frame where the turn lands.

Smaller, and within noise or taste: tears do not grow, the crowd is 25 not hundreds, the dust floats in every shot with no story job, no effect-cut.

### Words, story, sound and page

Each comes with the cheapest fix for the next video. None of these is proven to cause a hit or a miss.

1. **Nobody the viewer knows is in danger for the first 22 s, and the narrator has nothing to lose until 57.6 s.** The December hooks put the rule and the narrator's own deadline in the first two sentences. Three of the swipe study's five jobs are not met in words. *Fix:* in the next script, make sentence 2 the narrator's or the loved one's clock, and move the world examples behind an action. Script change only.
2. **It sits in the most crowded kind.** Rule worlds had 610 new uploads in three days, 71% of them under 10K. By the table's label our type has the lowest middle, though that row is four videos. *Fix:* pick the next idea from the open kinds (karma, true story, grandparent, pet) and tell it in this studio's look. The report says these ratios are not odds.
3. **The page carries a few template marks and no proof of a human.** Two title stems cover five of the last seven titles. The tags include "free in this town". Nothing says how the videos are made. *Fix:* a different title stem next time, no hidden tags, and one line on the channel page about how the videos are made. All free.
4. **The pace is about 20% under the middle.** 205 words a minute against 256. The same words at the middle pace would run about 133 s. *Fix:* try one video at 230 to 250, or cut words and keep the pace. The report says pace does not separate hits, and 205 is the vault's own rule, so this is a test, not a correction.
5. **No pinned question is known.** Six of ten hits have a top comment that argues with the rule, and one pinned question drew 666 replies. *Fix:* pin one question on each new video. It can still be done on this one.
6. **No auto-dub.** 45 of 83 videos in the sample have it. *Fix:* turn it on if the channel is offered it. Small channels mostly are not.
7. **The rule comes with a second device inside 13 s.** Freeze, the laugh cure, then the cape. The hits state one rule and go to examples. *Fix:* one rule in the first sentence, and let a second device arrive through what the narrator does. The evidence for this is thin: one low video in the sample stacks three rules.

The turn is a little later than the middle (79% against 74%). That is inside normal spread and is not listed as a gap.

## What could not be compared and why

### The picture

- **The master file.** Not on this PC. The uploaded copy was measured instead. YouTube's re-encode can shift brightness a little.
- **The exact lighting script.** Not left in scratch. My rebuild matches the report on Old Souls for plain and white share, but reads about 5 points brighter and less dark on a different set of Old Souls frames. Treat brightness, dark and colour as good to about 5 points.
- **Sample size on the report's side.** Its lighting numbers are 14 frames a video. Its action counts and depth counts are by eye on frames 112 to 340 pixels wide. Ours were counted on every shot at 260 pixels. So small gaps (doing share, caption size, one shot in the first 16 s) are noise.
- **`cut_scan.py` and `shot_mix.py`.** They need Studio frame dumps that are not on this PC. Shot sizes come from the plan, not from a measure of the picture.
- **Blur and depth of field.** Judged by eye only. No number.
- **Finger-level grip, and how props are attached** (weld, joint, swap). Not readable from a picture.
- **Benchmarks with nothing to match in this story:** poles and handles, magic objects, a contest, a crowd of hundreds, the bare pale style, phrase captions.
- **The "1.5 to 2 times" prop size.** It is the note's advice, not a measure. Our ratio is by eye.
- **Pose holds.** Timed by eye on strips 0.15 to 0.3 s apart, on 20 of 107 shots.
- **Sound.** Left out here on purpose.

### Words, story, sound and page

- **Sound.** The report has no sound benchmarks because nobody heard its videos. Ours was measured and not heard by a person before it was sent. The effect counts come from `make_sounds.py`, because `sounds.json` is not on disk. Two of its sound names (five cues) have no file in `sfx/` on this PC today, so those cannot be confirmed from disk.
- **Engagement.** The like rate is a first-day reading taken while the counts were moving. The comment rate is unknown on day one. YouTube shows no shares or saves.
- **Comments.** Top comments, what viewers praise and whether anything is pinned were not read.
- **Retention.** Nobody has another channel's curve, and ours is not due until about 72 hours after upload.
- **The channel page.** The About text, the sound credit and the upload dates were not in the page facts, so "proof of a human", "Original Sound" and uploads a day are open.
- **Channel numbers.** Age, subscribers, views and the February 2027 threshold are left out because the repo is public.
- **TikTok.** The video is not known to be there.
- **Judgement calls.** Story type, turn time and emotional shape are one reader's call in the report and one reader's call here. Sentence length in the report comes from auto-captions, ours from the script.
- **Anything about the picture.** Props, sets, light, acting, cut rate and caption position are in the other part.
