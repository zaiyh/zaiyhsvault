# How Roblox story Shorts are built (craft teardown, 2027-01-01)

zaiyh asked for a full breakdown of what Roblox short story videos do, props first, so new videos can start from it.
**Status: findings, not rules.** Nothing in `workflow/` was changed. Our own channel numbers are left out because this repo is public.
Every number below is another channel's public count, read on 1 January 2027.

What this is built from, so you know how far to trust it:

| Part | How much was looked at | How |
|---|---|---|
| Sets, lighting, props | 26 videos, 22 channels, about 290 frames | Still frames only, with measured brightness and colour |
| Characters, motion, camera, effects | 33 videos, 29 channels, plus one more (BloxStories) in the follow-up | 11 videos (9 channels) frame by frame: 5 at first, then 6 in a follow-up after playback came back. The rest from stills |
| Scripts and story types | 65 Shorts, 38 channels | Read from YouTube's auto-captions |
| Numbers, titles, descriptions, tags | 83 YouTube videos, 1,899 Short titles, 15 + 56 TikTok videos | Public page counts |
| Channels | 114 channels read, 77 of them narrated story channels | About pages, upload lists |
| Wide search | 227 searches, 6,480 different videos | YouTube search pages |
| AI or not | 45 channels in 4 tiers | Channel pages, YouTube labels, outside write-ups |

**Nobody heard any audio.** Read "What nobody could check" at the end before acting on anything here.

Two earlier reports cover ground this one does not repeat: which story ideas the fast channels used
(`lab/reports/fast-channels-study-2026-12-30.md`) and where viewers leave in the first 30 seconds
(`lab/reports/shorts-swipe-study-2026-12-24.md`). The Gneef camera is measured in `lab/reports/gneef-camera.md`.

One thing to clear up once: **"Old Souls" is a video, not a channel.** It is a 172-second Short by the channel Gneef
([Old Souls](https://www.youtube.com/watch?v=c6WMDv-vQ2c), 19.2M views, posted 8 December 2026). The vault uses it as the quality bar.

## The short version

- **The story prop is worn on the body and has a word or number on it.** Seven videos from six channels do this. The viewer can read the rule without being told.
- **The prop changes at the story's big moment.** A counter runs down, a tag changes its word, a dial changes colour. The change is the beat.
- **One prop comes back.** It is planted early, shown again, and pays off at the end. That means at least three shots of it.
- **Hands almost never grip or pass things.** In 26 videos there was one clear handover, and none in six more studied in motion. Shots start with the prop already in the hand. Props are raised, hugged, on a lap, on a flat hand, or floating over the fist.
- **Good shots have 3 to 10 props, at the edges.** The middle stays free for the person. Two videos look finished with 3 props.
- **Plain walls are normal.** 38% to 66% of the picture is plain surface in 25 of 26 videos, the best ones included. The good ones add one band, one repeated shape, one glow and 4 to 5 layers of depth.
- **Good lighting is dark-ish and never burnt white.** The nine best-lit videos sit at brightness 23 to 46 with 0% to 5% white. Bright and pale reads as stock.
- **Most cut about once a second, but pace alone does not decide views.** 49 to 65 shots a minute on six of the seven videos scanned in full. The seventh, PurpleHat, cuts 28 times a minute and has the same 16.7M views as R6Rants at 63.
- **One big pose per shot.** The cut does the changing. In Old Souls about 40 of 48 sampled shots show someone doing something.
- **The script numbers do not separate hits from flops.** A 100K video and a 41.9M video from one channel have the same build. The idea carries it.
- **Titles, descriptions and tags are nearly empty on the biggest channels.** None of them explains a hit.
- **An AI voice is not what viewers call slop.** They praise story first, then acting, then proof a human made it. The real risk is YouTube's "generic or repetitive" test on a whole channel.

## Props

Notes: [[lab/research/Roblox story videos craft teardown/sets_lighting_props|sets, lighting and props]], [[lab/research/Roblox story videos craft teardown/tiktok_and_production_methods|TikTok and how they are made]], [[lab/research/Roblox story videos craft teardown/scripts_and_story_types|scripts and story types]].

The examples below show a technique. They are not objects to copy.

### How many, and where they go

- **3 to 10 props in a good shot.** They sit at the edges and the top of the frame. The middle is left for the person. Seen in Gneef's [Old Souls](https://www.youtube.com/watch?v=c6WMDv-vQ2c) (frames at 1 s and 22 s) and in FinnVerse and TeamDeam.
- **Three props can be enough.** [Sonic Rants](https://www.youtube.com/watch?v=A6D40dM1Tdw) and [Blocky Tears](https://www.youtube.com/watch?v=uDalX89vEDw) look finished with three.
- **Story props are built larger than life.** A cake a third of the table. A stamp as big as a chest. Gloves as big as a head. Props that only dress the room stay true to size. The note's own advice, not a measurement, is 1.5 to 2 times true size.
- **One strong-colour prop in a dull frame.** A red phone in a grey office. A red valve on grey metal. The eye goes there first.
- **Simple parts can still read.** A phone made of blocks and a disc works in [Blocky Tears](https://www.youtube.com/watch?v=uDalX89vEDw), and a cake made of two cylinders and sticks works in [In This Town](https://www.youtube.com/watch?v=3eL4UWdLGd8). What they have is a clear outline and a close-up.
- **Close-up inserts of one prop** are common. The prop gets its own shot.

### The story prop: worn, readable, and it changes

- **Worn on the body, with a word or number.** Seven videos (the note says seven channels, but two of the seven are Gneef videos, so six channels): a chest counter ([Gneef](https://www.youtube.com/watch?v=gHBRuoHok6s)), a belt dial ([Blocko](https://www.youtube.com/watch?v=iFfrPSpYHaY)), a number plate ([PurpleHat](https://www.youtube.com/watch?v=i_owIamTSEc)), a rank badge ([GBloxzs](https://www.youtube.com/watch?v=vYmRHtYpob4)), initials ([TeamDeam](https://www.youtube.com/watch?v=cJKQBPLPg4M)), an apron tag ([dex animations](https://www.youtube.com/watch?v=dr3M9PE7J20)) and a name tag (Gneef's Old Souls).
- **The scripts agree.** In about 21 of 46 rule stories the rule is worn or plainly visible on the person.
- **Readable words on props everywhere in the good videos.** Signs, banners, plans, labels, posters, a chalkboard, a coupon, a test sheet. The narrator often reads them out.
- **A prop changing state is a story beat.** A tag's word changes between two shots five seconds apart (dex animations, 32 s to 37 s). A timer runs to zero ([Tyler](https://www.youtube.com/watch?v=gPImLgszB1A)). A chest number falls from six digits to two (Gneef). A dial goes green, yellow, red, then broken (Blocko). An egg starts to glow ([Spok Stories](https://www.youtube.com/watch?v=_eCcfd01_64)).
- **One prop returns.** In [Arms & Legs](https://www.youtube.com/watch?v=fJe4GZR7vIU) the same doll is seen at 49.6 s, 58 s and 145.7 s. Other videos return to a pram, a stamp, a clock, a striped door. The script note found the same thing in words: planted early, paid off at the end.

### How hands deal with props

| What the viewer sees | Examples in the note | Example |
|---|---|---|
| Raised above the head on a pole or handle | 4 | A sign, a bat, a stamp, a sword |
| Hugged to the chest | 3 | A ball, an egg, a bouquet and basket |
| Resting on the lap | 1 | A box (Old Souls, 22 s) |
| Pushed flat toward the lens | 3 | A coupon, a list, a gift box |
| Worn on the hands | 1 | Gloves, fitted at 32.7 s in Sonic Rants |
| Held at chest height, below the face | 2 | A lighter, a device. Keeps the face clear |
| Passed from one person to another | **One clear case in 26 videos** | A plate on a flat hand, Blocky Tears, 53.8 s |
| Fingers gripping | Rare (the note gives no count) | Blocky hands do not close |

- **Things a hand works have a big bright grab point.** A red wheel on a valve (Gneef's Old Souls, 154 s). A lever with a red ball ([OddlyBlox](https://www.youtube.com/watch?v=HwSX4fLgFJQ)). A brass knob ([R6Rants](https://www.youtube.com/watch?v=afV4GJC0Nig)). A phone receiver.
- **People are put in or on things.** A ring frame, a chair, a pram, skates, a door frame. This gives contact without a grip.

### Props in motion: what six more videos showed

The tables above come from stills. After YouTube playback came back, six more videos were studied in motion, with frames 0.1 to 0.3 s apart: [R6Rants, The Granter](https://www.youtube.com/watch?v=afV4GJC0Nig), [PurpleHat, Everything's Fine](https://www.youtube.com/watch?v=46LD8Cl9rZU), [Blocko, Brown](https://www.youtube.com/watch?v=aoPCsSYiQh8), [Ryo, Golden Rain](https://www.youtube.com/watch?v=hLRVYGq16o8), [a Tyler sword fight](https://www.youtube.com/watch?v=gPImLgszB1A) and [a BloxStories tag chase](https://www.youtube.com/watch?v=nxjHpJQg91I). The last is a one-day-old video from a small channel, kept as the weak example. Frames were only 112 to 170 pixels wide, so small hand detail is at the edge of what could be read.

| What happens | How it is staged | Seen at |
|---|---|---|
| Picking a prop up | Not shown. The shot starts with the prop already in the hand. The one pick-up caught: arm up, the prop jumps to the hand in about 0.25 s, arm down | Ryo, 36.1 to 36.6 s |
| Handing a prop over | Never in one shot, in any of the six. The giver holds it out alone in the frame and the story moves on | Tyler, 1.7 to 2.3 s. BloxStories, 65.2 to 65.7 s |
| Holding without fingers | Fixed on the end of a straight arm. Or resting on two straight arms. Or floating just above the fist with a glow | Blocko cup 70.7 s and bucket 135.7 s. R6Rants box 126.1 s. Ryo raindrop 97.9 s |
| Magic objects | They float around the hands and drift. Nothing is held | R6Rants, 86.8 to 87.4 s |
| A hard hand action | The shot is very short, or the hands are hidden: a 0.3 s drink, a 0.6 s carry, pouring seen from straight above, a handshake seen from behind | Blocko 70.7 s and 50.0 s. R6Rants 126.1 s. PurpleHat 60.0 s |
| Putting a prop down, throwing | Not seen in any of the six | |

- **Props act by themselves.** A raindrop drifts (Ryo, 51.5 s). The same drop grows to about one and a half times its size in 0.3 s at the climax (Ryo, 117.4 s). A box turns a few degrees and the camera snaps in, and that sells a "shake" (R6Rants, 132.1 s). A water jet sweeps as one pale arc (Blocko, 124.0 s). A wall timer changes one digit, 02:00 to 01:59 (Tyler, 10.9 s). A sign tilts a little so it is not frozen (Ryo, 97.9 s).
- **Hand props are big, one flat colour, and a different colour from the shirt behind them.** A yellow cup on a red coat, a grey bucket on a white shirt (Blocko, all shots).
- **Damage stays.** A burnt ring is left on the grass after the fire and is seen again in later shots (Blocko, 78.9 s and 123.9 s).
- **Flat information props get their own short shot and never move.** A calendar of red crosses, a sign board, a wall list of names (PurpleHat, 87.9 s, 64.4 s, 123.3 s).
- **A status prop is fixed to a person.** A red "IT" sign on a spring stands over one man's head in every shot, so he is found at once even when tiny (BloxStories).

### Props that move by themselves

Caught in stills: paper, banknotes, leaves, dust, sparks, smoke, petals, rain on glass, bubbles, a light beam, cubes flying, door flaps.
These are small and cheap, and they make a plain room feel alive.

**Broken bits mark what just happened.** About 15 planks on the floor after a break (Arms & Legs). About 10 bits on the floor ([Lurk Story](https://www.youtube.com/watch?v=5fMDXGDrLwY), 49 s). About 25 scraps of paper (PurpleHat, 102 s). The mess tells the viewer without a line of narration.

### How it is done in Studio

No story channel explains its prop method in public. These methods come from Roblox's developer forum, so they are what animators say works, not what any one channel uses.

| Method | Use it when | Trap | Source |
|---|---|---|---|
| Weld the prop to the hand (Easy Weld). It has no track of its own | The prop never leaves the hand | A welded prop can go missing on playback | [forum](https://devforum.roblox.com/t/how-do-i-animate-a-dummy-holding-an-object/940979), [trap](https://devforum.roblox.com/t/welding-an-item-into-an-animation/481619) |
| Loose prop with its own position track. Delete the welds | The prop moves on its own | Hand and prop must be matched by eye | [same thread](https://devforum.roblox.com/t/how-do-i-animate-a-dummy-holding-an-object/940979) |
| Motor6D joint to the hand | The prop moves inside the hand (opens, tilts, spins) | Every part of the prop must be unanchored | [forum](https://devforum.roblox.com/t/how-to-animate-tool-parts-guns-knifes-etc/359484/1) |
| Un-weld in the middle of a shot | The prop is let go | No clean answer found | [forum](https://devforum.roblox.com/t/moon-animator-welding-mid-animation/1471393) |
| CDP plugin for Moon Animator 2 | Changing what a prop is attached to | Posted March 2026. No price found | [forum](https://devforum.roblox.com/t/cdp-curves-dynamic-parenting-a-moon-animator-2-plugin/4541141) |

The research note's own guess, flagged as a guess: never leaves the hand, weld. Moves in the hand, Motor6D. Changes owner or gets put down, use two copies and swap them on the cut. That fits what the stills show: almost no handovers on screen.

The AI kits ship "50+ props" and place them by code. Their own fix lists say hands are the weak spot.

## Backgrounds

Notes: [[lab/research/Roblox story videos craft teardown/sets_lighting_props|sets, lighting and props]], [[lab/research/Roblox story videos craft teardown/discovery_sweep_youtube|YouTube search sweep]].

### Plain is normal. Here is what makes plain look detailed

Plain surface takes up 38% to 66% of the picture in 25 of the 26 videos. Old Souls measures 54%. A stock classroom (Tyler) measures 55%. **So the amount of plain wall is not what separates good from weak.** Only the one bare room (Roblox Untold, 75%) is outside that range.

What the good ones add to a plain wall:

- **One band at waist height.** A rail, a stripe, a skirting line. Seen in Jimmy Stories, Lurk Story, GBloxzs, Blocky Tears.
- **Posts** that break the wall into parts (Arms & Legs).
- **One small shape, repeated.** Sailboats on wallpaper (OddlyBlox). Stripes. A grid of windows.
- **A grid on the ceiling or floor.** Tiles or beams.
- **Rugs with a border**, so an empty floor has a reason to be empty.
- **A window onto somewhere else.** Old Souls at 112 s looks out on a city made of small yellow squares. In OddlyBlox the window panes fill about 60% of one frame.
- **Blur** on the far wall (FinnVerse, PurpleHat).
- **A fall into dark** at the edges (Sonic Rants, Gneef's Old Souls).

And what they add in depth:

- **4 to 5 layers** from lens to far wall. Weak sets have 2.
- **An object at the edge, close to the lens.**
- **Shooting through a frame**: window bars, an open window, a curtain gap, blind slats.

The note's reading of this, marked as its own: each wall gets one band, one repeated shape and one glow. The floor gets a reason to be empty. Build four layers. Put an opening in the far wall.

### Two ways to plan the sets

| Plan | What it is | Who |
|---|---|---|
| Many small corners | At least 17 places in 172 s. Most are corners, not whole rooms | Gneef's Old Souls |
| One world, many angles | One town or room shot from many sides | Gneef's 1,000,000 Steps, Blocko, OddlyBlox, Sonic Rants, Lurk Story. Tyler gets 10 angles from one room in 22 s |

Other tricks seen:

- **The same framing used twice**, so the viewer sees what changed (Blocky Tears, OddlyBlox).
- **One place under different light** (Tyler's forest, Jimmy Stories).
- **One big landmark shape** that names the world.
- **Scale as the set**: a tiny person against one huge thing.

### Surfaces

- No outlines on parts.
- **2 to 4 colour families** in a set.
- One surface per job. Floors look like floors, walls like walls.
- Large clean texture.
- **One texture on everything reads cheap** ([Baseplate](https://www.youtube.com/watch?v=-ykNs0x1Wos) does this on purpose, as a joke).

### The trend's own look is the cheap look

Sellers who teach the "In This Town" format describe its look as box houses, flat light and no blur ([Atlas Cloud](https://www.atlascloud.ai/blog/tips/huss-huss-huss)). One seller guide gives a 60/30/10 colour split. These are sellers' pages, not neutral reports.

The search sweep says the same from the other side: the rising kinds are bright, simple, low-detail 3D. Shorts that label themselves "cinematic story" were all under 2K views in that search. So a dark, filmic look has few visible rivals, and also no proof yet that it travels.

## Lighting

Notes: [[lab/research/Roblox story videos craft teardown/sets_lighting_props|sets, lighting and props]].

### The measured numbers

Fourteen frames were measured per video.

| Group | Brightness (0-100) | Share of picture that is dark | Share that is burnt white | Colour strength |
|---|---|---|---|---|
| Nine built-and-lit videos | 23 to 46 | 15% to 52% | 0% to 5% | 42 to 59 |
| Old Souls (Gneef) | 37 (shots range 13 to 64) | 34% | 3% | 47 |
| Stock-looking classroom (Tyler) | 71 | 9% | 30% | 18 |

- **Bright and pale reads as stock.** The three brightest videos with the most burnt white are Tyler's classroom, dex animations and Michael Roblox (brightness over 55, white 12% or more). The three least coloured are Tyler's classroom, Baseplate and the older Xenost video (colour under 30).
- **The numbers are a gate, not a goal.** A bare room (Roblox Untold) and a ready-made forest (Tyler) also land in the best band. Passing the numbers does not make a shot good. Failing them is a warning.

### What good lighting looks like in the frame

- **You can see where the light comes from.** A lamp, a screen, a candle is in the shot.
- **Windows glow as shapes.**
- **Warm and cool in the same frame.**
- **One colour wash per place**, so each place is known at a glance.
- **Memory shown by drained colour.** Blocky Tears does the reverse and makes the memory the coloured part.
- **The story's turn changes the whole colour.** Lurk Story at 43 s, dex animations, Baseplate, Jimmy Stories.
- **A bright patch on the ground with dark edges.**
- **Old Souls puts a darker wall behind the person** instead of a rim light. The face stands out because the background drops.
- **Haze and glow** around lights.
- **Plain sun works for outdoor comedy** (Blocko, Gneef's 1,000,000 Steps). Not every good video is dark.

## Scripts

Notes: [[lab/research/Roblox story videos craft teardown/scripts_and_story_types|scripts and story types]]. For the first 30 seconds, see `lab/reports/shorts-swipe-study-2026-12-24.md`.

### The middle script

| Measure | Middle value across 65 Shorts |
|---|---|
| Length | 132 s |
| Words | 510 |
| Speed | 256 words a minute |
| Voice | First person, past tense (56 of 65) |
| Speaking voices | 3 |
| Where the turn lands | 69% of the way in (74% on the 10M+ ones) |
| Gap after the last word | 0.8 s (57 of 65 end within 1.5 s) |
| Spoken ask (like, follow) | None in 49 of 65 |
| Words per sentence | 8.5. Reading level is about US grade 2 to 3 (middle 2.6) |

**None of these separates a 10M+ Short from one under 1M.** Blocko's Own Goal ([100K](https://www.youtube.com/watch?v=aU5JInSsEgU)) and Slowpoke ([41.9M](https://www.youtube.com/watch?v=iFfrPSpYHaY)) have the same build. These numbers describe the format. They do not explain a hit.

### The order things happen in

| When | What |
|---|---|
| 0 to 6 s | The rule, in the first sentence |
| About 21 s | Where the narrator stands in that rule |
| About 45 s | The trouble |
| About 99 s (74%) | The turn |
| Last word | Cut within about a second |

The middle three times come from 23 first-person rule stories of 100 s or more, not from all 65.

- **December hooks put the rule and the narrator's own deadline in the first two sentences.** Seen on 11 uploads.
- **46 of 65 open with a stock opener.** The phrase *You see* starts the second sentence in 20 of 65.
- **Sentences are very short.** The narrator of Slowpoke places himself in the rule in four words: "Me? I'm a one." (Blocko, Slowpoke).
- **The first word is spoken within half a second of the first frame** in all 64 Shorts that have speech from the start.
- **Sound words are written into the script** in 14 of the first 36 scripts read.

### What the hits share in story build

- **The fix is hidden in the rule's own wording.** 11 of the 18 rule stories at 10M+ do this.
- **The hero's flaw is the tool that wins**, in the underdog stories.
- **The last line reuses something from earlier.** At least 24 of 65.
- **No Short over 1M ends on a cliffhanger or a "Part 2".**
- **Long hits keep 8 to 20 s after the danger ends**, then still cut on the last word. See "Where the researchers disagree".

## Characters and character movement

Notes: [[lab/research/Roblox story videos craft teardown/characters_animation_camera_fx|characters, animation, camera and effects]].

- **Almost everyone is the plain six-block body.** A special body is saved for the one standout character, such as a giant or a monster.
- **One or two people in most shots.**
- **People are told apart by three things:** hair, one clothing idea, one colour.
- **Faces are flat pictures that get swapped.** The Old Souls hero has at least six, and several swap inside one shot (102.3 s to 103.3 s). In Studio this is a decal whose texture is changed.
- **GBloxzs has the most detailed faces of the videos studied in motion:** a moving mouth, and tears that grow over about a second ([Three Words Left](https://www.youtube.com/watch?v=yoCvUnHrFWs), 124.3 s to 125.5 s).
- **Age is shown with hair, glasses and clothes.** The body stays the same.
- **Crowds are cheap.** Dark backs to camera, or many people in one colour and one shape.
- **Custom cartoon faces and chunkier bodies** are spreading. The search sweep saw them on five channels, GreenBroRants among them.
- **A new bare style is hitting:** pale blank figures, a square picture inside the tall frame, no caption track, sometimes small speech labels over heads ([Lurkanim](https://www.youtube.com/@lurkanim/about), Lurk Story, Blocky Tears).

How they move:

- **A walk leans forward about 30 degrees. A sprint leans about 45.** The lean sells the speed.
- **Runs go straight at the lens** ([Sorry](https://www.youtube.com/watch?v=EuOvHh3rUIw), 60.2 s to 60.7 s).
- **A contest is two leaning bodies and a moving line between them** ([Xenost](https://www.youtube.com/watch?v=myIa-MkEKDU)).

## Animation

Notes: [[lab/research/Roblox story videos craft teardown/characters_animation_camera_fx|characters, animation, camera and effects]].

Motion was studied frame by frame on 11 videos from 9 channels: five at first, then six more in a follow-up. Pace for four of the follow-up videos comes from a 30 s window only. Treat this section as a small sample.

- **One big pose per shot.** The cut does the changing, not a long move inside the shot.
- **How many shots show someone doing something:**

| Video | Shots with a clear action, of those sampled |
|---|---|
| Old Souls (Gneef) | about 40 of 48 |
| Sorry (Gneef) | about 30 of 36 |
| Xenost, paper cut | about 18 of 24 |
| GBloxzs | about 14 of 24 |

- Counted by eye on sampled frames, a person doing something other than standing.
- The two Gneef videos have the most doing. GBloxzs has the best faces and the least doing: more talking heads, but with moving mouths.
- Hand animators are still being hired for this work. See "How they are made".

From the six follow-up videos:

- **Pose to pose.** Each pose is held 0.2 to 0.5 s, then jumps to a very different one with little in between. A new face picture comes with each new pose (R6Rants, 23.9 to 24.3 s and 107.0 to 107.6 s. Blocko, 50.0 to 50.5 s).
- **Talking is one arm moving on each word**, from the shoulder only, with the mouth picture changing each time (R6Rants, 107.0 to 107.6 s).
- **Big feeling tips the whole trunk**, about 30 degrees, with both arms swinging (R6Rants, 143.3 s).
- **A strike is wind-up, cut, reaction.** The wind-up is held about 0.5 s. The hit happens on the cut. A white smear lasts one or two frames. Then the victim turns and the face changes. No contact frame exists (Tyler, 11.3 to 13.5 s).
- **A hug:** the two slide together in about 0.25 s, the bodies overlap, and small hearts cover the join (BloxStories, 71.9 to 72.4 s).
- **A crowd is a moving texture.** Several hundred tiny people shuffle a little, seen from high up. Nobody in it needs real acting. Later the crowd sits small and grey-blue behind two large, sharp leads (PurpleHat, 9.0 s, 25.1 s).
- **The weak example:** a runner with both arms locked in a V for the whole shot, only the legs moving (BloxStories, 12.1 to 12.6 s). One pose carried through a shot reads as stiff.

## SFX and VFX

Notes: [[lab/research/Roblox story videos craft teardown/characters_animation_camera_fx|characters, animation, camera and effects]], [[lab/research/Roblox story videos craft teardown/metadata_and_engagement|numbers and page text]].

### Sound: almost nothing is known

**Nobody heard a single video.** What is known comes from page credits and scripts:

- 80 of 83 YouTube videos and 70 of 71 TikTok videos credit only "Original Sound". So the music cannot be named from the page.
- Sonic Rants lists its music tracks in the description.
- 8 of 31 written descriptions name tools or credits. ElevenLabs is among the tools named.
- A TikTok page claims the usual narrator in these stories is an ElevenLabs AI voice ([page](https://www.tiktok.com/discover/what-voice-is-used-to-narrate-the-in-this-town)). It is an auto-made page of creators' captions, not a checked fact.
- The first word comes within 0.5 s of frame 0 in all 64 Shorts that have speech from the start.
- Sound words are written into 14 of the first 36 scripts.

Music choice, mix, how loud the effects are, how many effects per minute: all unknown.

### Visual effects: few, and each tied to a story point

- **In the 3D scene:** wind lines, glow, tears, one particle colour per person.
- **One cut that acts like an effect:** a TV-switching-off cut in Xenost's DOMAIN ([video](https://www.youtube.com/watch?v=myIa-MkEKDU), 31.0 s to 31.5 s).
- **Flat overlays added in the edit:** anger marks, a magnifier, a stopwatch, a comic-book word.
- No video studied is busy with effects. An effect shows up when the story needs the viewer to notice one thing.

## Camera, captions and editing

Notes: [[lab/research/Roblox story videos craft teardown/characters_animation_camera_fx|characters, animation, camera and effects]]. The Gneef camera is measured in `lab/reports/gneef-camera.md`.

### Cut rhythm

| Video | Shots | Length | Shots a minute | Middle shot | Longest shot |
|---|---|---|---|---|---|
| [Old Souls](https://www.youtube.com/watch?v=c6WMDv-vQ2c) (Gneef) | 140 | 172 s | 49 | 1.2 s | 2.4 s |
| [Sorry](https://www.youtube.com/watch?v=EuOvHh3rUIw) (Gneef) | 129 | 157 s | 50 | 1.2 s | 3.6 s |
| [Xenost, paper cut](https://www.youtube.com/watch?v=taUtFnMVxgo) | 35 | 39 s | 56 | 1.0 s | 1.8 s |
| [Xenost, DOMAIN](https://www.youtube.com/watch?v=myIa-MkEKDU) | 43 | 41 s | 65 | 0.8 s | 1.8 s |
| [GBloxzs](https://www.youtube.com/watch?v=yoCvUnHrFWs) | 118 | 126 s | 56 | 1.0 s | 3.0 s |
| [R6Rants, The Granter](https://www.youtube.com/watch?v=afV4GJC0Nig) (follow-up) | 158 | 150 s | 63 | 0.8 s | 2.2 s |
| [PurpleHat, Everything's Fine](https://www.youtube.com/watch?v=46LD8Cl9rZU) (follow-up) | 67 | 142 s | 28 | 1.8 s | 6.0 s |

Four more follow-up videos were timed on a 30 s window only, so these are rougher: Blocko's Brown about 44 shots a minute, Ryo's Golden Rain about 60, the Tyler sword fight about 28, the BloxStories tag chase about 24.

- **A cut about every second is the usual, not a rule.** Six of the seven full scans sit at 49 to 65 shots a minute, with no shot longer than 3.6 s. PurpleHat cuts 28 times a minute, holds one shot for 6.0 s, and has the same 16.7M views as R6Rants. It gets its force from a huge crowd, one giant prop and one strong colour.
- **The camera is almost never still.** In the first five, no two samples 0.2 s apart showed the same picture. The R6Rants scan found no still shots. In PurpleHat 12% of samples were unchanged.
- **Old Souls shows 12 shots from 12 different angles in its first 16 seconds.**
- **Straight-down views**, foreground layers and scale shots are the standout angles.
- **First frames, across 33 videos:** about 14 show the rule at once. About 9 start in a blur of motion.

### Captions

| Family | Look | Where |
|---|---|---|
| Gneef | One small lowercase white word | About 66% down |
| Xenost | One ALL CAPS word | Near the top, about 14% down |
| Phrase captions (PurpleHat, Spok, In This Town, Gelo, Tyler) | A short phrase with one coloured word, most often yellow | Not given in the characters note. The search sweep says low on the screen |

- No emoji in the captions of the strong channels.
- Many videos also build text into the world: signs, labels, screens.

## Likes, views, comments, shares and saves

Notes: [[lab/research/Roblox story videos craft teardown/metadata_and_engagement|numbers and page text]], [[lab/research/Roblox story videos craft teardown/tiktok_and_production_methods|TikTok and how they are made]].

**YouTube shows views, likes and comments. It does not show shares or saves.** TikTok shows all five.

### YouTube

- **Hits have lower like and comment rates than ordinary uploads.**

| Group | Likes per 1,000 views | Comments per 1,000 views |
|---|---|---|
| 35 videos at 10M+ | 16.8 | 0.08 |
| Videos under 100K | 20.8 | 0.26 |

- In 15 of 20 channels the ordinary video has the higher like rate. The rate falls as a video spreads to people who do not follow the channel.
- **Like rate on each channel's hit:** GBloxzs 46.9, Baseplate 26.5, Gneef 23.8, Blocko 14.1, Xenost 10.2, Tyler 10.1 per 1,000 views.
- **So a low like rate does not mean a weak or fake video.** This matters for the AI section below.
- Most comments seen on one video: Xenost's weakest-dad Short has 40.6M views and 130,807 comments ([video](https://www.youtube.com/watch?v=vdtc97lbbNI)).

### What the top comments are

Across ten hits:

- **On 6 of 10 the top or second comment argues with the rule** or points out a loophole.
- On 4 of 10 the top comments quote a line or keep a running joke going.
- Xenost pins its own question to viewers. One got 666 replies.
- No top comment complains about AI or about the animation.

### TikTok

| Sample | Likes /1K | Comments /1K | Shares /1K | Saves /1K |
|---|---|---|---|---|
| 15 videos (numbers note) | 122.8 | 0.71 | 7.2 | 11.5 |
| 56 videos (TikTok note) | 143.4 | 1.24 | 9.2 | 16.4 |

By kind of story, from the 56:

| Kind | Shares /1K | Saves /1K |
|---|---|---|
| Sad story with a twist | 23.8 | 21.4 |
| Joke rule ("huss") | 23.3 | 10.6 |
| Romance | 8.4 | 29.6 |
| "A million of us" spectacle | 5.6 | 6.2 |
| Suspense told in parts | 3.5 | 7.4 |

- **Sad twists and jokes get shared. Romance gets saved.** Suspense in parts gets neither.
- Saves run highest on open "Part 1" videos in the 15-video sample. People save to find the next part.
- The biggest TikTok video found has 123.8M plays, 4.0M shares and 2.6M saves (larpniverse, 13 November 2026).

## Descriptions, tags and hashtags

Notes: [[lab/research/Roblox story videos craft teardown/metadata_and_engagement|numbers and page text]].

### Titles (1,899 Shorts)

| | 10M+ Shorts | Under 100K |
|---|---|---|
| Middle length | 5 words, 24 characters | 8 words, 41 characters |
| Has an emoji | 71% | 49% |
| Has a hashtag | 11% | 24% |
| Starts "In this town" or "In this world" | 6% | 22% |
| Says "Roblox story" or "Roblox animation" | 0% | 14% |
| Says "Part 2" | 2% | 9% |

- **Inside one channel, hits and misses wear the same kind of title.** The title marks are mostly a gap between channels, not a lever.
- In the Latest lists of 15 channels (scripts note), "In this town" titles have a middle of 33K views, against 723K for short-name titles. Again mostly a channel gap.
- In the search sweep, new uploads titled "Part 2" or "Ep 1" did worst: 262 new, 89% under 10K.

### Descriptions (83 videos)

- **32 are empty. 20 are hashtags only.**
- Gneef, Blocko, Baseplate and SeerMaster use one fixed line on every video: `#shorts #roblox #entertainment #viral #relatable`.
- Xenost, TeamDeam, PurpleHat, Ryo, Tyler and SensBlox leave it empty.
- Of the 31 that have real text: 9 ask the viewer a question, 5 ask for a subscribe, 2 carry a link, 8 name tools or credits.

### Hidden tags (45 channels)

- **30 of 45 channels use none.**
- Gneef pastes the same 54 generic tags on every video. Blocko uses 10 to 12. Spok uses 8 to 9.

### Other page marks

- 45 of 83 videos are marked "Auto-dubbed". The big channels let YouTube dub them into other languages.
- **YouTube's "Made with AI" label is on 2 of 83.**
- Categories are split with no pattern.

### TikTok

- 14 of 15 captions open with "In this town" or "In this world".
- Five hashtags is the norm.
- Hashtag sizes: #robloxstory 55.18B views on 1.86M videos. #robloxanimation 16.4B. #inthistown 10.34B on 842K videos. #moonanimator 984M.

## Story types and the biggest hits

Notes: [[lab/research/Roblox story videos craft teardown/scripts_and_story_types|scripts and story types]], [[lab/research/Roblox story videos craft teardown/discovery_sweep_youtube|YouTube search sweep]]. For which ideas to pick, see `lab/reports/fast-channels-study-2026-12-30.md`.

### By type, from the 65 scripts read

| Story type | Videos | Middle views | Biggest seen |
|---|---|---|---|
| One family member with one strange thing | 4 | 35.1M | All four are Xenost. [45.4M](https://www.youtube.com/watch?v=OZva-6vx4jk) |
| Rule, plus a wish or a moral | 2 | 26.1M | [Everyone sees your lies, 36.0M](https://www.youtube.com/shorts/tCxbrBltKHI) |
| Rule, plus a loved one taken | 5 | 23.1M | [String, 33.3M](https://www.youtube.com/watch?v=NY5Ma2qKmzM) |
| Power with a twist | 1 | 21.3M | [Phase through anything, 21.3M](https://www.youtube.com/shorts/8WEm8GKMT4w) |
| Entitled stranger gets karma | 2 | 16.4M | [Hit And Run, 28.8M](https://www.youtube.com/shorts/_T5LhbrR-yo) |
| True-life story | 3 | 10.9M | [Saved his school, 13.2M](https://www.youtube.com/shorts/waOHuCjKnYo) |
| Bully gets karma | 3 | 10.5M | [Dad taught my bully, 12.8M](https://www.youtube.com/shorts/A6D40dM1Tdw) |
| Rule, plus an underdog | 14 | 8.1M | [Slowpoke, 41.9M](https://www.youtube.com/watch?v=iFfrPSpYHaY) |
| Rule, plus a monster | 5 | 6.7M | [Eating is deadly, 13.1M](https://www.youtube.com/shorts/xddz7TmqTnw) |
| Rule, plus a dark twist | 10 | 4.4M | [Sorry, 21.7M](https://www.youtube.com/watch?v=EuOvHh3rUIw) |
| Romance | 2 | 4.1M | [Crush hugged me 12 times, 4.7M](https://www.youtube.com/shorts/HvsoHhsuf7o) |
| Rule played for laughs | 4 | 1.2M | [Paint to own, 11.2M](https://www.youtube.com/shorts/dhlhN9yYEGk) |
| Rule, plus a loved one in danger | 4 | 350K | [Remembr World, 3.1M](https://www.youtube.com/shorts/dVg5oehzhMk) |

Small groups. Types were sorted by one reader. Six more types with one video each are in the note and not shown here.

- **Low-then-high is the common shape:** 36 of 65, and 15 of the 28 at 10M+.
- **Comedy has a middle of 16.4M** (8 Shorts).
- **Dark endings at 10M+ all hand out justice.** Nobody bad walks free.
- **The very biggest Roblox Shorts are not narrated stories.** A wordless family skit has 126.4M ([Mashles](https://www.youtube.com/shorts/B3wd7FJctX8)). Game-world animations reach 70M to 111M.

### What rose in December 2026

- Rule stories where the parent is the villain.
- A hidden-power underdog against a tyrant.
- Bully stories with no magic.
- A giant or monster tied to a parent's love.
- Grief inside a rule world.
- 31-second horror with an ask at the end.

### What is falling

- **Second helpings of the same idea.** OddlyBlox's giant stories went from 11.5M to eight later ones between 183K and 6.7M, five of them under 350K. Blocko's dial went 41.9M, then 24.5M, then 11.9M.
- Numbered "Parts" on small channels.
- The stock "everyone has a power except me" ([24K](https://www.youtube.com/watch?v=1Ubud7AlAJc)) and "never open the door" ([31K](https://www.youtube.com/watch?v=yINQ8ar-mdY)).
- A mother's sacrifice with no twist.

Two things did not fall: one channel's run of "deadly" stories grew as the videos got longer, and the same idea made on two channels scored 19.3M and 15.4M. The note lists a third: a Xenost two-parter posted on one day, 22.4M for the first part and 26.4M for "PT 2".

### Crowded and open, from the search sweep

Counts are Shorts under a year old that the 227 searches returned. "Fresh hits" are over 1M and under 31 days old.

| Kind | Found | Over 1M | Fresh hits | New uploads (3 days) | Reading |
|---|---|---|---|---|---|
| Rule world | 955 | 72 | 41 | 610, 71% under 10K | Most crowded. Still pays the few who break through |
| Family member, strange trait | 324 | 46 | 21 | 204, 73% under 10K | Crowded, rising |
| Crush and love | 229 | 47 | 23 | 112, middle 3K | Rising |
| Horror | 351 | 44 | 13 | 162, 79% under 10K | Crowded |
| Rich vs poor | 216 | 26 | 7 | 113, 85% under 10K | Crowded and old |
| Karma and revenge | 94 | 26 | 6 | 33 | Open: more than one in four found is a hit |
| True story | 66 | 17 | 2 | 18 | Open: few makers |
| Grandpa and old man | 99 | 14 | 7 | 68 | Rising, few regular makers |
| Dog and pet | 104 | 9 | 3 | 71 | One reached 19.9M in 8 days |
| Soldier and war | 63 | 7 | 0 | 37 | Big old hits, nothing new |
| "Part 2 / Ep 1" titles | 405 | 24 | 4 | 262, 89% under 10K | Worst for new uploads |
| Text to speech | 31 | 2 | 0 | 5 | Finished |

- **Silent sad mini-films are the newest pocket.** Four makers found, all hitting within days. Lurkanim opened on 4 December 2026 and has 48M views.
- **The new starters that hit fastest do not use the "In this town" opener.**
- **These are not odds.** Search shows winners first. The real chance for a new upload is lower than any ratio here.
- The first big upload of the format is dated to 30 September 2026 by one seller's write-up ([Atlas Cloud](https://www.atlascloud.ai/blog/tips/huss-huss-huss)). A trend tracker has a page on it ([Virlo](https://virlo.ai/trends/in-this-town-roblox-stories)).

## How long the channels have been up

Notes: [[lab/research/Roblox story videos craft teardown/channel_landscape|channel landscape]], [[lab/research/Roblox story videos craft teardown/discovery_sweep_youtube|YouTube search sweep]].

**Most are months old, not years.** The wave broke in October and November 2026. On 68 of 77 story channels the first Short over 1M came a middle of 3 days after the first Short still visible. Read that with care: channels delete old uploads, and these channels were found because they won.

| Channel | Started | Subs | Total views | Length (middle of a sample) | Uploads a day | How it says it is made | Tier (see next section) |
|---|---|---|---|---|---|---|---|
| [Xenost](https://www.youtube.com/@Xenost-j3i) | Joined 7 Jul 2026 | 2.68M | 4.23B | 41 s (channel note). The AI note says 75 s | 9.7 | A team | Factory (likely, looks like it) |
| [Gneef](https://www.youtube.com/@Gneef) | Account Sep 2017. First visible Short 11 Jul 2026 | 2.56M | 2.60B | 166 s | 4.1 | A team. Hires Moon Animator or Blender animators | Quality (team-made: likely) |
| [GreenBroRants](https://www.youtube.com/@GreenBroRants/about) | Account Oct 2025. First visible Short May 2026 | 1.83M | 2.00B | 144 s | 5.8 | Roblox Studio, Blender, CapCut | Quality (likely) |
| [Baseplate](https://www.youtube.com/@ItsBaseplate/about) | 15 Feb 2026 | 1.59M | 2.09B | 163 s | 3.2 | Solo | Quality (clear). Solo with no AI: unsure |
| TeamDeam | Account Nov 2024. First visible Short Aug 2026 | 1.09M | 314M | 174 s | 5.8 | Nothing stated | Template (clear). AI: unsure |
| [PurpleHat](https://www.youtube.com/@PurpleHatRoblox/about) | 26 Jun 2026 | 919K | 812M | 64 s | 7.2 | Nothing stated | Factory (likely, looks like it) |
| RyoRants | Account Jul 2025. First visible Short Nov 2025 | 844K | 525M | 168 s | 2.9 | Says "me and my team", no tools named | Factory (likely, looks like it) |
| [Gelo Stories](https://www.youtube.com/@GeloStories98/about) | Account Nov 2024. First visible Short Oct 2026 | 791K | 264M | 95 s | 7.2 | Says a team of animators, in Blender | In decline (likely). Middle video about 10K |
| GBloxzs | Account 22 May 2026. First visible Short Oct 2026 | 496K | 27.7M | 165 s | 1.3 | Sells a Claude and ChatGPT group | AI-assisted (likely, from its own sales link). Middle video 55K |
| [Tyler](https://www.youtube.com/@tylerrstories/about) | Account 2015. Stories since Aug 2026 | 369K | 800M | 36 s (channel note). The AI note says 39 s | 3.2 | A team, Roblox Studio | Quality (likely) |
| [Sonic Rants](https://www.youtube.com/@sonicrantsreal/about) | Account Aug 2020. First visible Short May 2026 | 361K | 133M | 72 s in the sample. The one video studied is 148 s | 0.1 (28 videos in all) | Every video made from scratch | Quality (likely) |
| R6Rants | Account Aug 2017. First visible Short Nov 2025 | 358K | 203M | 154 s | 0.7 | Hiring form, worded like Xenost's | Quality (likely) |
| Blocko | Account Aug 2025. First Short 5 Nov 2026 | 354K | 388M | 146 s | 0.9 (59 videos) | In-house | Quality (likely) |
| Spok Stories | Account Dec 2025. Stories since Oct 2026 | 297K | 72.5M | 150 s | 1.0 | Says one person makes it | Quality (likely) |
| [Kip Stories](https://www.youtube.com/@Kipstoriess/about) | Account Mar 2024. First visible Short Nov 2026 | 182K | 124M | 167 s | 2.6 | Says it animates each frame itself. Also sells an AI kit and course | AI-assisted (likely, from its own sales page) |
| [Lurkanim](https://www.youtube.com/@lurkanim/about) | 4 Dec 2026 | 114K | 48M | 29 s | 1.7 (63 videos) | Nothing stated | Not tiered |
| goopie | Account Oct 2026. First visible Short Nov 2026 | 73.1K | 25.4M | 126 s | 1.2 | Says AI on its own page. Sells an AI course | Not tiered in the AI note. AI-built by its own words (channel note) |
| Zaylento | 28 Oct 2026 | 45.3K | 21.1M | 144 s | 0.8 | Says AI | AI-assisted (clear, says so itself) |
| OddlyBlox | Account Apr 2023. First visible Short 27 Nov 2026 | 33.4K | 30.8M | 149 s | 0.8 | Says AI-assisted Blender and a computer voice. Sells a course | AI-assisted (clear, says so itself) |

Figures are from the channel note unless marked. Length is the middle of up to nine sampled Shorts. Uploads a day is counted over the newest 30 Shorts, so a burst week reads high.

- **Join date is not start date.** Gneef (2017), Tyler (2015), Sonic Rants (2020) are old accounts that started or restarted stories in 2026.
- **The biggest name near this space is not built scene by scene.** [His Story](https://www.youtube.com/@HisYTStory) has 7.85M subs and 13.19B views, with stories told over gameplay or simple animation. Same viewers, different way of making. It is left out of the table for that reason.
- **Two lengths work:** 75 s or less (25 channels) or 2 minutes and over (46 channels). Among hits under four months old, 34% run 2 minutes or more. Among older hits, 2%.
- **Spanish channels are as big or bigger:** SoyGelo 6.07M subs and 4.16B views, Custerk Blox 3.45M and 3.18B, Custki 1.76M, HolaDupper 1.75M and 1.47B (opened 6 November 2026), Baam 1.41M.
- **Views in the last 28 days, as estimated by vidIQ:** Custerk 1.29B, HolaDupper 1.28B, SoyGelo 1.27B, Xenost 966M, Baseplate 702M, Baam 650M, GreenBroRants 575M, Gneef 520M. These are a tool's estimates, not YouTube's own figures.
- **December 2026 brought near-copies.** Four accounts made that month post near-identical 55-second dad-and-son sad stories.
- Small channels worth a look, from the search sweep: [Oofhearted](https://www.youtube.com/@Oofhearted/about) (7 videos, two multi-million hits in a week), [ElseBlox](https://www.youtube.com/@ElseBlox/about) (opened 17 December 2026, love stories near 3 minutes), [Atsu Stories](https://www.youtube.com/@AtsuStories/about) (the only period setting found), [cannonanimates](https://www.youtube.com/@cannonanimates/about) (one animator, 202M views on 81 videos). None of these was watched.

## How they are made

Notes: [[lab/research/Roblox story videos craft teardown/tiktok_and_production_methods|TikTok and how they are made]], [[lab/research/Roblox story videos craft teardown/channel_landscape|channel landscape]].

- **By hand:** hiring posts ask for Moon Animator 2 or Blender animators. One offers $300 to $600 for about 30 s and says "No AI". Others offer $500 a month, or $50 a Short. Xenost's and R6Rants' hiring forms are alike word for word. The channel note guesses shared owners or copied forms, and says nothing public settles which.
- **Time by hand:** 3 to 6 hours for a simple 60 to 100 s video. That is one tool seller's estimate, not an animator's own account.
- **With AI:** from a claimed 20 minutes up to most of a day.
- **Recording in Studio:** there is no render button. People hide the interface and record the screen. Roblox staff have given recording settings of 3840x2160, 60 frames a second, 20,000 kbps.
- **Faces:** a decal whose texture is swapped.
- **Course sellers** run sites that teach the format. Their pages say Claude plus Blender plus ElevenLabs. One of them (larpniverse) says its newest videos are made in its own newer setup in Roblox Studio.
- Tool sellers now market the format too ([Kapwing](https://www.kapwing.com/resources/how-to-make-viral-in-this-town-ai-videos-with-claude-free-skill/), [Anijam](https://www.anijam.ai/tools/roblox-story-video-maker/), [Fliki](https://fliki.ai/blog/how-to-make-roblox-story-videos)). These are sales pages.

## AI slop versus quality

Notes: [[lab/research/Roblox story videos craft teardown/ai_slop_vs_quality|AI slop versus quality]].

**Calling a channel "AI slop" is a judgement.** Each line below keeps the research note's own confidence: clear, likely or unsure. "Says so itself" means the channel, its course page or a YouTube label says it. "Looks like it" means a person judged it from pages or stills.

### The four tiers

| Tier | Channels | Basis | Confidence |
|---|---|---|---|
| **1. Quality, hand-made** | Baseplate | Own page says he makes it all himself. No YouTube AI label on 7 Shorts | Quality: clear. Fully solo with no AI: unsure |
| | Gneef | Hiring form, team | Team-made: likely |
| | GreenBroRants, studby, Blocko, Brixy, Spok, Tyler, Laftty, R6Rants, Sonic Rants | Looks like it, plus own words where given | Likely |
| | Unlucky Guy, PebbleRBLX, ItsBeans | Looks like it | Unsure |
| | LordHell | **Says so itself**: hand animation with an AI voice and AI script ([video](https://www.youtube.com/watch?v=H6EJjOhstRA)) | Clear |
| **2. Factory** (real animation, template output) | Xenost, Peter, PurpleHat, playit, RyoRants, Mark Tales, Kilgo | Looks like it: speed and sameness | Likely |
| | TeamDeam | Title template | Template: clear. AI: unsure |
| | Gelo Stories | Falling views | Decline: likely |
| **3. AI-assisted** | OddlyBlox | **Says so itself**. YouTube AI label on 1 of 7 | Clear |
| | Zaylento | **Says so itself** | Clear |
| | Pinky, Kip Stories, GBloxzs, HUSS HERO, The Town Says | Own header link sells or points to an AI course, kit, group or tool. None has a YouTube AI label. Kip's page also says it animates each frame itself | Likely |
| | Zelva | Own page says it is now adapting to AI | Likely |
| | pengubop | Looks like it. AI label on 2 of 7 | Likely |
| | larpniverse | Sells the course | It started the TikTok wave: clear. How it works now: unsure |
| **4. AI-drawn pictures, or copycats** | ENNMStudiosRblx | YouTube AI label on 7 of 7 | Clear |
| | Roblox AI Stories | **Says so itself**. Label on 7 of 7 | Clear |
| | Robostoryai000 | Label on 4 of 7 | Clear |
| | Gneeef Stories (three e's) | Copied name and page text | Copycat: clear. AI: unsure |
| | "In This Town" clone channels | Looks like it | Clone: likely. AI: unsure |

Judged only by eye from a few stills, so weaker than anything above: KenjiAnimated, Roblox. nova and lifeisluca "look machine-generated" (four stills each, uncertain). The still pictures in Zoomie Rants' video look machine-made. Pixel Drama and History In Minutes look AI-drawn (two stills each). All of these only look like it, none is recorded as saying so itself, and the confidence is unsure. None of this is proof.

### What actually tells them apart, strongest first

1. The channel says so.
2. YouTube's label.
3. Characters that are not Roblox bodies.
4. A copied channel name.
5. One title template on every video.
6. Upload speed.
7. Glitches in the picture (weak).
8. The script (weak).
9. **Like rate: not useful.** See "Where the researchers disagree".
10. **An AI voice: not a sign.** Hand-made channels use one too.

### What it costs them in views

| Kind | Middle views per video |
|---|---|
| Tier 1, quality (Blocko likely, Baseplate clear. Baseplate solo with no AI: unsure) | Blocko 4.8M, Baseplate 4.0M |
| AI-assisted (all three likely) | pengubop 694K, Kip 650K, HUSS HERO 455K |
| AI-drawn (both clear, YouTube label on 7 of 7) | ENNM 6.5K, Roblox AI Stories 19 |

### What viewers and YouTube say

- **Viewers praise story first, then acting, then proof a human made it.** An AI voice alone is not called slop. A school paper ([SFHS Spirit](https://www.thesfhsspirit.org/post/in-this-town-everything-is-ai-generated)) and two write-ups ([Growthcurve](https://growthcurve.co/huss-huss-huss-in-this-town-meme), [oVideo](https://ovideo.io/resources/are-in-this-town-videos-ai)) describe the viewer mood.
- **YouTube allows an AI voice.** The risk is its test for "generic or repetitive" content, which is applied to a whole channel ([YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en)).
- **Hand-made channels have been hit too.** [Simple Paint](https://www.youtube.com/watch?v=9KzDRbFHDSA) says it is hand-drawn by a team of more than 30, and still lost its ads. The main channel came back. Onca reported the same. The Onca facts are its own account as repeated by trade sites.
- **From 1 February 2027, Shorts ad sharing needs 10M qualified Shorts views in 90 days**, per the YouTube Blog as cited in the note.

## What to try in the next videos

Cheapest first. Each is a lead for zaiyh to weigh, not a rule. Use the technique, never another channel's plot or object.

**Costs nothing**

1. **Leave the page plain.** Short title, about 5 words. No "Part", no "Roblox story". Empty description or one fixed hashtag line. No hidden tags needed. *Evidence:* 10M+ titles have a middle of 5 words, 0% say "Roblox story", 30 of 45 channels use no tags. *Caveat:* inside a channel, hits and misses wear the same title, so this will not cause a hit. It only avoids the marks of small channels.
2. **No spoken ask.** *Evidence:* 49 of 65 have none.
3. **Pin one question to viewers, and write rules people can argue with.** *Evidence:* on 6 of 10 hits the top comment argues with the rule. Xenost's pinned question drew 666 replies.
4. **Check each new idea against the falling list** before the script. *Evidence:* second helpings fell on OddlyBlox and Blocko. The stock power and door ideas sit at 24K and 31K.

**Script changes only**

5. **Put the rule and the narrator's own deadline in the first two sentences.** *Evidence:* 11 December uploads. Fits the swipe study's 0 to 30 s jobs.
6. **Write one prop into the script three times:** planted, reminded, paid off. *Evidence:* the doll in Arms & Legs, and last lines reusing an earlier thing in at least 24 of 65.
7. **Hide the fix inside the rule's wording.** *Evidence:* 11 of 18 rule stories at 10M+.
8. **If the ending is dark, someone gets what they earned.** *Evidence:* every dark ending at 10M+.

**Small build changes**

9. **Make the rule something worn, with a word or number on it.** *Evidence:* seven videos from six channels. About 21 of 46 rule stories.
10. **Make that prop change at the turn.** A number, a word, a colour. *Evidence:* Gneef, Blocko, dex animations, Tyler, Spok.
11. **Build the story prop 1.5 to 2 times true size, in the one strong colour of the frame.** *Evidence:* the sets note saw story props larger than life in six videos. The 1.5 to 2 times figure is that note's advice, not a measurement.
12. **Give every worked object a big bright grab point.** *Evidence:* valve, lever, knob, receiver.
13. **Stage holds, not handovers.** Raised, hugged, on the lap, on a flat hand, flat to the lens. When a prop changes owner, cut and swap. Start the shot with the prop already in the hand, and keep a hard hand action under about 0.6 s or hide the hands. *Evidence:* one handover in 26 videos from stills, none in six more studied in motion, and no slow pick-up in any of those six. The forum has no clean way to un-weld mid-shot.
14. **Add one thing that moves by itself to each set,** and leave broken bits after a break. *Evidence:* paper, dust, leaves, sparks. Planks and scraps as aftermath.

**Set and light work**

15. **For each plain wall: one band at waist height, one repeated small shape, one glow. Put an opening in the far wall.** *Evidence:* plain share is the same in the best and the stock videos. These are what differ.
16. **Build four layers of depth and put one object at the edge near the lens.** *Evidence:* 4 to 5 layers in good sets, 2 in weak ones.
17. **Measure brightness and white share on stills before anyone looks.** The band is brightness 23 to 46 and white at 5% or less. *Evidence:* nine built-and-lit videos. *Caveat:* a bare room passes too. It is a gate, not a goal.
18. **Show the light source in the frame, and change the whole colour at the story's turn.** *Evidence:* Lurk Story, dex animations, Jimmy Stories.

**Acting and shots**

19. **Count the shots where someone is doing something.** Old Souls manages about 40 of 48. *Evidence:* the two Gneef videos lead on this. It fits what zaiyh has already asked for: feeling shown by what people do.
20. **One big pose per shot, six or more faces for the hero.** *Evidence:* Old Souls swaps faces inside a single shot.
21. **Check the cut rate:** about one a second is the usual, with nothing over about 3.6 s. *Evidence:* six of the seven videos scanned in full. *Caveat:* PurpleHat cuts half as often (28 a minute, one 6.0 s shot) and has the same 16.7M views as R6Rants, so pace alone does not decide it.

**Bigger bets**

22. **A sad or warm family story told mostly in pictures.** *Evidence:* four makers, all hitting within days. Sad twists get the most shares on TikTok (23.8 per 1,000). *Caveat:* none of those channels was watched, and it is one month of data.
23. **A karma, true-story, grandparent or pet story in the studio's own look.** *Evidence:* few makers and a high share of hits in the search sweep. *Caveat:* those ratios are not odds.
24. **One video under 75 s.** *Evidence:* 57% of hits under four months old run a minute or less. Xenost's sampled middle length is 41 s (channel note).
25. **Show proof of a human.** A line on the channel saying how the videos are made, and stories that do not repeat a template. *Evidence:* viewers praise it, Sonic Rants states it, and YouTube's test is "generic or repetitive".

## Where the researchers disagree

1. **How the AI-built videos are made.** The TikTok note and the channel note say Claude writing Blender code, plus ElevenLabs for the voice. That comes from the course sellers' own pages. The AI note says it is most often an AI agent working inside Roblox Studio through [Roblox's Studio MCP](https://create.roblox.com/docs/studio/mcp). That comes from a school paper, creator commentary videos ([one](https://www.youtube.com/watch?v=__dIX8DJ3dY), [two](https://www.youtube.com/watch?v=n1wU-PsRygY), [three](https://www.youtube.com/watch?v=Ew5I0v3ztiI)) and their commenters. **Both exist.** oVideo names three routes, the third being AI video tools that draw Roblox-like footage. larpniverse itself moved from a Blender kit to Studio. The routes cannot be told apart by eye.
2. **Does the format live on TikTok?** The channel note says it lives on YouTube and only one big YouTube name (His Story, 6.5M TikTok followers) is also big on TikTok. The TikTok note finds about 31 story accounts there with 9K to 1.2M followers, most opened between October and December 2026. **Both hold:** the big YouTube channels are absent from TikTok, and TikTok has its own new accounts, many of them course sellers.
3. **Like rate as a slop sign.** It was put forward and did not hold. Tyler (0.95%) and Blocko (1.3%) are real teams with low rates. Zelva (4.7%) and GBloxzs (4.0%) are AI-assisted (both likely, from their own pages and links) with high ones. The numbers note explains why: the rate falls as a video spreads.
4. **GBloxzs.** The craft note found its faces the most detailed of the videos studied in motion. The AI note puts it in the AI-assisted tier (likely) and it sells an AI group. Good faces and AI help are not opposites.
5. **OddlyBlox.** The sets note rates its set "built and lit", the top group. The channel itself says its videos are AI-assisted. So an AI-assisted video can pass a stills check.
6. **Who started it.** One seller write-up names BloxyRiddles and Gneef. Another names Gelo Stories. The TikTok note dates the TikTok wave to larpniverse on 13 November 2026. Commenters credit Baseplate "in March". Not settled.
7. **Is the wave over?** The AI note says the TikTok joke wave fell about 99% in four weeks. The TikTok table fits that: one account went from 123.8M plays in November to between 47K and 133K in late December. A trend tracker still calls the format at its peak on 1 January 2027. The joke version fell. The sad-story version is still growing.
8. **"Part" videos.** Weak on YouTube in two notes. On TikTok, open "Part 1" videos get the most saves. And one YouTube "PT2" reached 24M (playit). It depends on the platform and the channel.
9. **End on the last word, or leave a tail?** Long hits keep 8 to 20 s of story after the danger ends. They still cut within about a second of the last word. The script note sees no clash: the tail is story, not silence.
10. **Gneef's upload speed.** This study counts about 4 a day (30 Shorts from 25 December to 1 January). The 30 December study is said to count about 2.4 (not found in the notes). Different days and different counting windows.
11. **Small mismatches in counts** between notes, from being read hours apart or rounded: OddlyBlox's giant 11.4M and 11.5M, PurpleHat's Red String 23.1M and 23.2M, one "In This Town" Short 3.6M and 3.9M, PurpleHat 7.2 and 7.3 uploads a day, Gelo Stories 7.2 and 7.3 uploads a day, Ryo's join date 18 and 19 July 2025. Two length figures differ more, because the samples differ: Xenost 41 s (channel note) and 75 s (AI note), Tyler 36 s and 39 s.
12. **PurpleHat's kind.** The search sweep calls it funny skits. The sets note studied one of its videos as horror-sad. It makes both.

## What nobody could check

- **Sound.** No researcher heard any video. Music, voice tone, effects, loudness and silence are all unknown. Sound is known only from page credits and from words in scripts.
- **Motion.** Frame-by-frame study covers 11 videos from 9 channels (two Gneef, two Xenost, one GBloxzs, then R6Rants, PurpleHat, Blocko, Ryo, Tyler and BloxStories after playback came back). YouTube refused playback for a time, so the rest were judged from stills. Four of the follow-up videos were timed on a 30 s window only. No horror chase, no throw and no put-down was seen in motion. Every claim about animation rests on that small group.
- **Sets and props.** Judged from still frames taken every 5 to 17 seconds. A prop that moves between two samples was missed. "One handover in 26 videos" means one was caught.
- **Shares and saves on YouTube.** YouTube does not show them. The share and save numbers here are TikTok only.
- **The numbers are winners' numbers.** Public counts on one day, from channels found because they did well. Channels that tried and failed are mostly not here. Deleted uploads are invisible.
- **Retention.** Nobody has another channel's watch-time curve. Nothing here says when viewers leave.
- **How any one channel builds a prop or a set.** No story channel explains it. The Studio methods are from forum posts.
- **AI use.** It cannot be proven from stills or pages. Only "says so itself" is firm.
- **vidIQ figures** are a tool's estimates.
- **Story types and turn times** are one reader's call, from auto-captions that can mishear.
- **TikTok videos were not watched.** Only their numbers and captions were read.
- **The small channels picked out by the search sweep were not watched.**
- **Sellers wrote several sources.** Course and tool pages have a reason to say the format is easy and growing.
- **No Reddit** was read (it was blocked), and only one X post.
- **Our own channel was not looked at.** Nothing here says how our videos compare.
