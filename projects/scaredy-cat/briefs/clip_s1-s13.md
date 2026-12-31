# Brief: scaredy-cat, clip, s1-s13

This page is everything. Do not go by memory of another chat. Read it to the end, open the pictures, then start.

**Make:** STOP 3, the first clip: shots 1 to 13 moving, recorded raw at low quality with voice and sounds, about 19 seconds. zaiyh let us go on although Old Souls still has better shots and cameras, and said stills are hard to judge. So the cameras have to win in motion.
**Finished means:** One recorded clip of s1-s13 with voice and sounds. record.py passes on these frames, flicker included, with no waiver. look_check has been run and its real result reported. A side-by-side with an Old Souls opening of the same length was watched in motion and each of our 13 shots has a verdict. Work committed and pushed, place saved.
**Load these skills first:** camera. **Stage file:** `workflow/stages/06-shots.md`

**Facts for this job:** ORDER OF WORK. 1) Flicker first: STREET 34 pairs, SEA 13, ZOO 8, and the garden (zfight_fix.py, then the check); compare a still before and after so no wall or window disappears. 2) CAMERAS, the main job. Play an Old Souls opening (reference videos/, about the same length) and ours as low-quality motion previews, and compare shot by shot what the lens does: height, side, what passes close to the lens, depth behind the person, how far and how fast it moves, how the next shot differs. Write one line per shot in projects/scaredy-cat/first_clip.md: what theirs does better, what ours changes. Copy the quality, never his shots, story or sets. Change only shots that lose; a changed shot must win side by side or the old one stays. s1 to s13 as stills are in out/scaredy-cat/rough_stills. 3) MOTION: things must happen, not hold. Frost climbs in s3, ice bursts in s4, the wasp lands in s5, the neighbours sag in s8, families come out in s9, the shark leaps in s12, the lion breathes in s13. Open eight frames in a row for each of those. 4) LIGHT: look_check failed on 12-30 because the recorder's picture came out darker than Studio's stills; find the cause before recording, not after. s11 is in the shade of the house: lift it. s13 was too slow when checked alone. 5) KEEP: the contact fixes (Wr.touch, Wr.bonk, Wr.under), the new animals, the backgrounds zaiyh likes, the two angles in s2 and s11 fixed today. Notes in projects/scaredy-cat/ROUGH.md. 6) Record once, after everything passes; then only the shots that fail. Mix: scripts/mix_audio.py audio/scaredy-cat/narration.wav out/scaredy-cat/v1/words_clip.json out/scaredy-cat/v1/clip.wav --sounds projects/scaredy-cat/sounds.json. Final assembly at two thirds size: npx remotion render src/index.ts BlenderFinal, props projects/scaredy-cat/blender_final.json, scale 0.6666666666666666, crf 22. The Moon window left open in Studio breaks record.py: close it first. Use no waiver, edit no check script or hook, write no check result by hand, send nothing to zaiyh. After 2 hours stop, report what is finished and what is left. In the report: weakest shot first, what was watched in motion, what was not checked.

## What zaiyh said, word for word
# Scaredy-Cat: what zaiyh said about it (exact words, newest first)

Add every new sentence here the moment it is said. Never shorten or improve it.

## Rough cut version 2 (2026-12-31, 16:12)
- "I can't really tell from the shots and camera angles, but it still looks like Old Souls has better, but I think we should just go on with it."
  (Go on to the first clip. The cameras are not approved: still behind Old Souls, and hard to judge from stills. So the first clip is where the cameras have to prove themselves, in motion, beside Old Souls.)

## The clipping before and after pictures (2026-12-31, answering "Which numbers don't you like?")
- "It was good. Continue."
  (A yes to the 18 clipping pairs as stills. 92, 93 and 100 were named to zaiyh as weak and as being redone. Not a yes to the rough cut.)

## Angles, wides, props and backgrounds (2026-12-31, after the animals and train pictures)
- "Okay, now I want you to test those against old souls and their cutouts. Make sure the wides are right. Make sure we talk about props and stuff like that. There's props and scenes that fill the void. The backgrounds are nice. I like where we're going with this. However, like I said, every video we want to improve. So let's make sure the backgrounds are nice, the wides are nice. The shots aren't all straight on shots, and the shots can be held from different angles, because that's a big thing we went over in another video, that every shot should not be the same angle. It can be, but we kind of want to have some shots at different angles to show off more of our world and show that we have an actual person behind these and not just a robot trying to push out content."
- "Remember, we're not trying to match exactly what old source has. At the end of the day, it's a different story with a different scenario, but I'm just trying to use it as something to help bring us up and get us better. Not a copy, but a copy of quality, not a copy of work entirely."
  (Answers the open question on the rough cut: the angles are to change. The order was not mentioned. "old source" is read as Old Souls.)

## The rough cut (2026-12-31, after watching it)
- "Alright, so there's a few things we do have to work on detail-wise. The textures do look fine, but some stuff like the line and the shark could be a bit more detailed, and scenes like that. I recommend before you're detailing anything, you have to plan it. So there has to be a plan per shot. And obviously, if it's not for the better, don't do it. But so you can take Old Souls as a reference of what detail really needs to look like. Also, some of the shots I've seen, like the train track shot, the train could be a bit more detailed, along with the train tracks. It just kind of stops. You can detail that a little bit more, not too crazy, but just a little more. The train track stops and it's just grass. If the train's coming, where's the train gonna go? On the grass, you know what I'm saying? So you can fix that a bit more. Some scenes I can see the sister clipping and stuff, and if she's meant to hit like a bull or something, to make it look like she actually hits it, not just inside of it. Stuff like that. So just focus on that. The animal models do need a bit of help also."
  (No yes and no no to the order, sizes and angles yet. "the line" is read as the lion; "hit like a bull" as the headbutts.)

## The opening clip (2026-12-30, 31)
- "it looks like this whole video is straight close-ups from what I'm looking at, and that's not good if it's like that."
- "a lot of the times you forget to do the wides, and you forget to do some certain zoom, or you do no zooms and stuff like that."
- "We had a lot of still shots in My Dad is the Monster. I say you should settle it and figure it out right now."
- "exactly what I was talking about. [...] So how can we get it to where stuff is done the correct way, that you have every single piece of information?"

## Models and props (2026-12-30)
- "The model on those mittens look completely terrible."
- "And then we also make sure we're following the prop setup I set up in the last video."
- "How come you missed the part of my setup?"

## How to work (2026-12-30, 31)
- "Every time you're starting you finish a task, you're going on to the next step, review it, do a quick review over it with a master prompt to make sure you completed everything."
- "Make sure when you add anything to this, you add it in the most efficient way that works for you. Don't just add it randomly and then get messed up on it."

## The order (2026-12-30)
- "Nope go with 24 and get it started make sure you check the vault read thru the lessons and apply them correctly and remember we have references I will not accept poorly work get it done in a timely manor without dropping quality one bit"

## The story (2026-12-30)
- "it has to be 2 family members. No dad"; "let's go back to putting the first thing, the rule in the line"; "we're still keeping the quality of the old souls."

## The rules
1. **zaiyh decides.** Newest words win. Answer every part of what they ask. Only zaiyh says a look is good; my opinion and a script's PASS never count as a yes.
2. **Five stops:** script, rough cut, first clip, draft, final. Between stops keep working. Ask only for money, a story change, or a change to something approved.
3. **Step change = quick review.** Finish a step, open `MASTER.md` and the stage file, tick each line done or missed, fix the misses, then start the next step.
4. **Files, not memory.** After a summary or in a new chat, read the video's `state.md`, `zaiyh.md` and the shot cards before touching anything.
5. **Fresh chat per stage, and per scene while filming**, each from ONE brief made by `scripts/brief.py`. No brief by hand. zaiyh talks only to the main chat.
6. **A shot starts from its card:** what must be seen, size, camera move, props, light, reference picture. Open the picture first.
7. **Camera:** wides are really wide (person 20-35% of the height), every shot moves, zooms in and pull-backs as the card says. One page: the `camera` skill.
8. **Models:** look at `rejected-models.md` before choosing or building one. Story things are real models made from a picture, never stacked parts.
9. **Props:** a reason for each object, the middle free, one prop acting in each wide (`set-building` step 0).
10. **Record only with `scripts/roblox/record.py`.** It checks size, camera, people, rigs and flicker first. A fail is fixed, never worked around.
11. **Big acting moments: Moon Animator** (on trial). Camera and simple movement: code.
12. **Hardest shot first.** Two failed fixes means change the approach. Progress is low quality, only the final is 1080p.
13. **Before a send:** `send.md`. Name the biggest fault first, and what nobody checked. Never send a known fault unnamed.
14. **A no from zaiyh** goes at the top of `rejections.md` at once, before the fix; a disliked model also goes in `rejected-models.md`.
15. **Every change** is committed by path, pushed and saved in Graphify. The repo is public: no keys, private details, channel numbers or reference frames.

## Shot cards
### s1: "In this town,"
- before: none
- after: s2 (F, slide R past the gate post): a postman face to face with a barking dog
- **s:** 1.28
- **size:** W
- **set:** GARDEN
- **must be seen:** a frost-blue man stuck mid-swat in a sunny street
- **who does what (notice, act, react):** frame 0 rolled 12 degrees, level by frame 6; he never moves
- **also moving:** wasp circling his nose, washing, a cyclist
- **light and colour:** high sun, blue on him only
- **sound:** wasp, birds
- **hard?:** HARD frost
- **camera:** push 10% + slide L, high over the street
- **props:** cape hooks, washing, tipped can, wasp
- **reference:** R01
### s2: "if you get too scared,"
- before: s1 (W, push 10% + slide L, high over the street): a frost-blue man stuck mid-swat in a sunny street
- after: s3 (M, push 15% + rise, boots to eyes): frost racing up him, eyes wide
- **s:** 1.29
- **size:** F
- **set:** STREET
- **must be seen:** a postman face to face with a barking dog
- **who does what (notice, act, react):** reaches for the gate, dog leaps up, he jumps back
- **also moving:** letters flying
- **light and colour:** sun
- **sound:** one bark
- **hard?:** dog
- **camera:** slide R past the gate post
- **props:** gate, letters, dog
- **reference:** R27
### s3: "you freeze,"
- before: s2 (F, slide R past the gate post): a postman face to face with a barking dog
- after: s4 (F, arc R 16, pull 10% on the burst): the ice bursting off him as he laughs
- **s:** 0.81
- **size:** M
- **set:** STREET
- **must be seen:** frost racing up him, eyes wide
- **who does what (notice, act, react):** arms lock mid-throw, ice climbs chest to cheeks
- **also moving:** letters still falling
- **light and colour:** blue takes over the warm
- **sound:** ice crackle
- **hard?:** HARD frost
- **camera:** push 15% + rise, boots to eyes
- **props:** letters, frost
- **reference:** R19
### s4: "and only laughing thaws you out."
- before: s3 (M, push 15% + rise, boots to eyes): frost racing up him, eyes wide
- after: s5 (M, push 12% + arc L): a wasp landing on a happy man's nose
- **s:** 1.99
- **size:** F
- **set:** STREET
- **must be seen:** the ice bursting off him as he laughs
- **who does what (notice, act, react):** a girl puts his own hat on the dog; he shakes, laughs, ice pops
- **also moving:** ice chips, dog's tail
- **light and colour:** warm comes back
- **sound:** ice pop, laugh
- **hard?:** HARD thaw
- **camera:** arc R 16, pull 10% on the burst
- **props:** his hat, dog, letters, ice
- **reference:** R33
### s5: "Mr. Pell met a wasp in June."
- before: s4 (F, arc R 16, pull 10% on the burst): the ice bursting off him as he laughs
- after: s6 (W, pull 35% + rise, from his boots to the whole garden): the garden grown wild round a stuck blue man
- **s:** 2.09
- **size:** M
- **set:** GARDEN
- **must be seen:** a wasp landing on a happy man's nose
- **who does what (notice, act, react):** waters flowers humming, sees it, eyes cross, arm goes up
- **also moving:** wasp, water
- **light and colour:** sun
- **sound:** wasp stops
- **camera:** push 12% + arc L
- **props:** watering can, flowers, wasp
- **reference:** R30
### s6: "He's still in his garden,"
- before: s5 (M, push 12% + arc L): a wasp landing on a happy man's nose
- after: s7 (M, slide R along the arm): his blue face and the arm with a bird sitting on it
- **s:** 0.89
- **size:** W
- **set:** GARDEN
- **must be seen:** the garden grown wild round a stuck blue man
- **who does what (notice, act, react):** nobody has moved him; the can still lies tipped; pull-back from his boots
- **also moving:** sprinkler passing over him, tall flowers
- **light and colour:** sun, blue
- **sound:** sprinkler
- **camera:** pull 35% + rise, from his boots to the whole garden
- **props:** tall flowers, tipped can, sprinkler
- **reference:** R01
### s7: "mid-swat."
- before: s6 (W, pull 35% + rise, from his boots to the whole garden): the garden grown wild round a stuck blue man
- after: s8 (F, arc L 14 round the queue): neighbours queueing to be silly at him
- **s:** 1.27
- **size:** M
- **set:** GARDEN
- **must be seen:** his blue face and the arm with a bird sitting on it
- **who does what (notice, act, react):** bird hops, looks at him, sings
- **also moving:** bird, wasp back again
- **light and colour:** sun on ice
- **sound:** bird
- **camera:** slide R along the arm
- **props:** bird, wasp
- **reference:** R30
### s8: "We've tried every joke we know."
- before: s7 (M, slide R along the arm): his blue face and the arm with a bird sitting on it
- after: s9 (W, slide R along the doors): a row of doors, one cape on a hook by each, all different colours
- **s:** 1.74
- **size:** F
- **set:** GARDEN
- **must be seen:** neighbours queueing to be silly at him
- **who does what (notice, act, react):** one in a clown nose, one with a fish on his head, a boy with a joke book; all sag together
- **also moving:** fish slides off
- **light and colour:** sun
- **sound:** fish slap
- **hard?:** crowd
- **camera:** arc L 14 round the queue
- **props:** clown nose, fish, joke book
- **reference:** R05
### s9: "So every family gets one cape."
- before: s8 (F, arc L 14 round the queue): neighbours queueing to be silly at him
- after: s10 (F, push 12% + drop to the dog): a tiny old lady in a yellow cape patting the huge barking dog
- **s:** 1.94
- **size:** W
- **set:** STREET
- **must be seen:** a row of doors, one cape on a hook by each, all different colours
- **who does what (notice, act, react):** families come out, one person each takes the cape
- **also moving:** capes blowing
- **light and colour:** sun, candy colours
- **sound:** cloth
- **hard?:** cape
- **camera:** slide R along the doors
- **props:** a cape per door, doormats
- **reference:** R21
### s10: "Nothing scares you in it."
- before: s9 (W, slide R along the doors): a row of doors, one cape on a hook by each, all different colours
- after: s11 (M, rise + arc R, boots to chin): the brother in the red cape, very pleased
- **s:** 1.33
- **size:** F
- **set:** STREET
- **must be seen:** a tiny old lady in a yellow cape patting the huge barking dog
- **who does what (notice, act, react):** dog lunges, she pats it, it sits
- **also moving:** dog, cape
- **light and colour:** sun
- **sound:** bark turns to whine
- **camera:** push 12% + drop to the dog
- **props:** yellow cape, dog, lead
- **reference:** R16
### s11: "In our house, I wear it."
- before: s10 (F, push 12% + drop to the dog): a tiny old lady in a yellow cape patting the huge barking dog
- after: s12 (W, follow the shark, side on): a boy in a red cape riding a leaping shark
- **s:** 1.74
- **size:** M
- **set:** STREET
- **must be seen:** the brother in the red cape, very pleased
- **who does what (notice, act, react):** hands on hips, chin up; Wren soft behind him in mittens
- **also moving:** cape
- **light and colour:** red against cream
- **sound:** cloth snap
- **hard?:** cape
- **camera:** rise + arc R, boots to chin
- **props:** red cape, mittens behind
- **reference:** R16
### s12: "I've ridden a shark."
- before: s11 (M, rise + arc R, boots to chin): the brother in the red cape, very pleased
- after: s13 (W, pull 20% + drift slide L): a boy asleep on a lion's back
- **s:** 1.12
- **size:** W
- **set:** SEA
- **must be seen:** a boy in a red cape riding a leaping shark
- **who does what (notice, act, react):** arm up like a cowboy; tiny Wren on the sand, hands to her mouth
- **also moving:** shark, spray
- **light and colour:** teal, white, red
- **sound:** splash
- **hard?:** HARD shark
- **camera:** follow the shark, side on
- **props:** shark, wave, sand
- **reference:** own: no sea or leaping animal in the index
### s13: "I've taken a nap on a lion."
- before: s12 (W, follow the shark, side on): a boy in a red cape riding a leaping shark
- after: s14 (F, rise up the bus ladder): a bold laughing girl on the bus ladder
- **s:** 1.72
- **size:** W
- **set:** ZOO
- **must be seen:** a boy asleep on a lion's back
- **who does what (notice, act, react):** rises and falls with its breathing; tiny Wren stiff behind the fence
- **also moving:** tail, breathing
- **light and colour:** gold
- **sound:** snore, purr
- **hard?:** HARD lion
- **camera:** pull 20% + drift slide L
- **props:** lion, rock, fence
- **reference:** R25

## Reference pictures
PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R01.jpg`
### R01 Runner, giant maze, red threat
place: exterior maze; time: night; mood: fear, scale; shot: low wide to aerial; action: run, reveal; stage: opening; verdict: reference
`ghost @ 0:00.0-0:03.0`
**Eye goes to** 0.0 tilted dark ivy wall with one blue edge line; 0.2 level, small runner lower right with white scared eyes, lit gate far behind; 1.0-1.4 lens climbs back and up; 1.4-2.6 endless blue-edged maze with a warm town in the centre; 2.8 dissolve down; 3.0 same spot, now red, monster in the wall, boy recoils.
**Why it works** Person, then size of the problem, then threat, in 3 s. The one warm patch says "safe" without words.
**Do this in Studio** Lens at 2 studs behind the runner, roll 20 degrees on frame 0 and level by 0:00.2; pull up to a high aerial; neon edge strips on dark walls; one warm cluster. Return to the start spot and change only the light colour.
**Prevents** A pretty but calm first shot where nothing is at stake.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R27.jpg`
### R27 Profile argument
place: exterior forest; time: day; mood: tense; shot: two-shot profile; action: conversation; stage: middle; verdict: reference
`hexed @ 1:18.5-1:19.6`
**Eye goes to** Two profiles facing each other, arms crossed, one green and one purple.
**Why it works** Colour and posture say "opposites" with the sound off.
**Do this in Studio** Lens at 3.5 studs, side-on, both waist-up; clothing hues opposite; crossed arms need no hand contact.
**Prevents** Talking heads cut one by one with no space between them.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R19.jpg`
### R19 Smiling while crying
place: exterior alley; time: night; mood: trapped, brave; shot: chest-up push; action: cry; stage: middle; verdict: reference
`skins @ 0:14.1-0:15.7`
**Eye goes to** Smile stays, tears fall; neon shapes far behind.
**Why it works** Mouth and tears disagree, so the viewer works out the feeling.
**Do this in Studio** Keep the smile decal, add tear beads only; deep background 40 or more studs away with small coloured lights.
**Prevents** One-note faces.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R33.jpg`
### R33 White, empty cloth, father
place: exterior maze; time: night; mood: shock, joy; shot: hide then reveal; action: reveal, magic, reaction; stage: climax; verdict: reference
`ghost @ 2:30.45-2:35.6`
**Eye goes to** White rays; 2:32.0-2:34.0 an empty flattened sheet with a stunned friend behind; 2:34.1-2:35.6 father rises into frame from below.
**Why it works** Hide, show what is left, then show who. The gap makes us ask.
**Do this in Studio** Full white 6-10 frames; cut to the aftermath object low in frame; hold about 2 s; raise the person into a waiting composition.
**Prevents** Reveals that pop on in one cut.

# Magic, change, atmosphere

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R30.jpg`
### R30 Coin on the arm
place: interior ice cave; time: day; mood: wonder; shot: object to face; action: object; stage: middle; verdict: reference
`ghost @ 1:42.35-1:44.4`
**Eye goes to** Coin lying flat on top of the arm end near the lens, then up to a plain face. Coloured light changes on the hair.
**Why it works** No grip attempted: the arm is a shelf. Pale background makes dark hair and coat a clean shape.
**Do this in Studio** Arm raised about 60 degrees toward the lens and turned so its top face shows; weld the object on that face, 0.02 studs clear; tilt up to the face and hold.
**Prevents** Objects poking out of block hands like loose bars (compare R40, R54).

# Crowd and reveal

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R05.jpg`
### R05 Two half-people on a split floor
place: exterior plaza; time: night; mood: strange; shot: symmetrical pull-back; action: reveal, crowd; stage: opening; verdict: reference
`stitched @ 0:00.0-0:03.0`
**Eye goes to** 0.0 rolled plaza; 0.2 red half-person left, green half-person right, round window centred behind; 0.4-1.6 pull back shows a red and green floor with a white line; held to 2.8; 3.0 cut to one half-person, angry.
**Why it works** An image never seen before, laid out so simply that it reads at once.
**Do this in Studio** Mirror two figures around the centre line, use the floor colour as the diagram, pull back slowly, then cut to one face.
**Prevents** A strange idea lost in a busy frame.

# Endings

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R21.jpg`
### R21 Side tracking walk, arm on shoulder
place: exterior street; time: day; mood: warm; shot: side tracking, full figures; action: walk, touch, conversation; stage: middle; verdict: reference
`old-souls @ 0:57.4-0:59.4`
**Eye goes to** Two figures held mid-frame, big leg swings (about 45 degrees), background sliding by.
**Why it works** Relationship shown by one arm laid across a shoulder.
**Do this in Studio** Lens moves at walking speed at 3 studs; feet in frame; rest the taller arm on top of the smaller shoulder so the end is hidden behind the neck.
**Prevents** Gliding feet and walks cropped at the waist.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R16.jpg`
### R16 The janitor in front of the great door
place: interior vault; time: day; mood: small person, big secret; shot: full figure, centred; action: work, object; stage: introduction; verdict: reference
`skins @ 0:39.65-0:41.2`
**Eye goes to** Orange hair against grey. He fills about 30%, yet the round door behind him acts as a halo. Mop swings about every 0.3 s; yellow bucket beside him.
**Why it works** Job, place and status in one frame. Only he, the gold trim and the bucket have colour.
**Do this in Studio** Stand him on the centre line, 10 or more studs in front of a round or rectangular shape twice his height. Lens 3 studs, slow push. Mop shaft passes the arm end; no grip shown.
**Prevents** Introducing a character as a floating head, or lost among furniture.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R25.jpg`
### R25 Alone at the long table
place: interior hall; time: night; mood: lonely; shot: held wide; action: sit; stage: middle; verdict: reference
`hexed @ 1:24.4-1:25.9`
**Eye goes to** Girl alone at a table, stern portrait above; a ghostly granny drifts past without looking.
**Why it works** Being ignored is the action.
**Do this in Studio** Held lens, cold window light, empty chairs, one thing moving behind the sitter.
**Prevents** Seated shots with no event.

## Camera

**Job:** each picture shows its line in half a second, and the next one gives the eye a reason to stay.

## What it must look like (the one place for camera rules; every number here is checked by a script)
| | Rule | Checked by |
|---|---|---|
| **Wides** | first wide is shot 1, 2 or 3; at least 20% of the shots; person 20-35% of the height, a place with depth behind; never 9 shots in a row without one | `plan_count.py`, `record.py` |
| **Full bodies** | at least 20%; person 45-65% | same |
| **Close-ups** | at most 15%, never three in a row; for peak lines only | same |
| **Size on the card is binding** | a shot may come out wider, never closer | `record.py` |
| **Every shot moves** | none under 3% of the frame a second; middle of the clip at least 8, aim 12-15 (Gneef 14.7; "still shots" in My Dad Is The Monster 5.1) | `record.py` |
| **Zooms in** (push) | at least 25% of the shots: 8-17% closer, 25% on a hit, 15-45% on a sign or clock | `cards.py`, `record.py` |
| **Pull-backs** (pull) | at least 10%: 15-35% wider. On a reveal, a joke's result, someone left alone, the end of a scene | same |
| **Sideways** (slide, arc, follow) | at least half the shots; an arc is 8-24 degrees round the person and ends on the face | same |
| **Rise or drop** | along anything tall, or down to a small thing | same |
| **Variety** | another direction than the shot before; never the same move three times running; lens turned 30 degrees or more on a cut inside one place | `cards.py`, `cam_dir.luau` |

Pushes combine: "push 12% + arc R". Even speed from the first frame to the last: no soft start, no stop before the cut.
**Which move:** talking = push + small arc. Sign, clock, note = plain push. Place or crowd = slide with something near passing the lens. Tall = rise or drop. Walking or running = follow. A turn in the story = pull, or a swing from the face to the thing.
zaiyh: "I got to have great close-ups and great wides"; "The camera pullbacks were not enough"; "a lot of the times you forget to do the wides [...] or you do no zooms".
A wide, full or close-up number may be broken when the story needs it: `BREAK <key>: <reason>` in `shots.md`, two at most, told to zaiyh with the rough cut.

## Principles
1. **Must-see first.** Each shot has one thing that must be seen. The camera exists to show that.
2. Staging and camera are one decision. A blocked view is a staging fault more often than a camera fault.
3. The first clear angle is not the best one. Compare several.
4. Three layers: something dark and near, the person, a bright end.
5. A cut changes size, side or place clearly. Two similar pictures in a row are a mistake.

## Method
1. From the plan row take: must-see, action, who looks where, size, light side.
2. Stage the action first and play it. Mark the frame where the idea is clearest.
3. **Look for candidates** with `ShotFinder` (`library/camera/ShotFinder.lua`). Give it the must-see things, the face and its direction, the size, the
   halo and the previous shot. It tries many positions, throws out any with a hidden or tiny must-see, a back of a head on a face line, or a lens near a wall,
   and scores the rest on size, separation, layers and difference from the last shot. It returns the best three.
4. **Look at all three as stills.** Choose with your eyes and write why in one line. The score never chooses.
5. No good candidate: move the actor, turn them, open the set or change the action. Do not accept the least bad.
6. Set the move: start and end both pass. Then look at first, middle and last frame.
7. Blind look: write what a stranger sees. Compare with must-see.
8. Lay the scene's stills in order. Check eye position across each cut, repeats and size changes.

**Starting points** (R6 is 5 studs tall, eyes about 4.5):
| Shot | Fills | Lens height | Use |
|---|---|---|---|
| wide | 20-35% of frame height | 2-3, or high for a map | where, how small, how many |
| full | 45-65% | 2.5-3 | action |
| waist | figure cropped at the waist | 3-3.5 | talk, reaction |
| insert | object 50-90% | whatever shows it | clue, contact |
| over shoulder | listener a dark edge, a quarter at most | 3.5 | power, geography |
| close | eyes to chin, whole head | eye level or just under | peak lines only |
A low lens looks up at people. Long lenses flatten: keep the head from looking bigger than the body. Vertical frame at a full shot is about 3.5 studs wide, so two
people go in depth or overlap, not shoulder to shoulder.

**Order inside a scene:** place, person, thing, reaction, consequence. Same place within a sentence. Cut on a word start or on an action.
**Opening:** frame 0 on the odd thing, rolled 10-20 degrees, level by frame 6. One sentence, one place.
Turn slowly enough to follow. Blend directions as yaw and pitch. How Gneef moves, shot by shot: `lab/reports/gneef-camera.md`.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R14 | push through a ring: let in on a secret |
| Works | R23 | hunter's dark back, tiny lit runner: size and distance together |
| Works | R28 | geography first, power second |
| Works, ours | R40's framed wide | a private place made by the pillars |
| Works, ours | R42 | one-point hall, heroes on the centre line |
| Weak even there | R38 | subject leaves the frame for 1.5 s |
| Failed | R51 | a wide that shows ceiling and floor; he is 13% |
| Failed | R55 | lens inside a post on a spoken word |
| Failed | R58 | the key word arrives after the viewer gave up |

## Limits
ShotFinder is new and unproven until a real scene passes. It knows geometry, not beauty. `library/camera/OSCam.lua` stays only for playing old videos.
Hand placing is allowed when the three candidates are worse, with the reason written in the plan.

## When it goes wrong
"Doesn't show it": restage. "Boring": change size or height, not zoom. "Repeats": swap the side or the order. "Too close": the plan size is
binding; make the face read with light.

## Done when
Every shot passes the blind look on its first, middle and last frame; three candidates were seen for each hard shot; no neighbour repeats; every
set has a real wide.
**Tools:** `ShotFinder.lua`, `scripts/plan_count.py` (paper), `scripts/roblox/record.py --check-only` (the real cameras), `cut_scan.py`.

## Models and looks zaiyh rejected

Read before choosing, building or buying a model, prop, face, hair or set. The one list: other files link here. Add a line the moment something is disliked, with the exact words.

| What | zaiyh's words | Do this instead |
|---|---|---|
| Mittens from stacked Studio parts (Scaredy-Cat) | "look completely terrible" | sculpted in Blender from photos: one skin, ribbed cuff, stitches (`library/props/mitten`) |
| Lion, shark and the other animals, first versions (Scaredy-Cat) | "could be a bit more detailed"; "The animal models do need a bit of help also" | compare with a detailed picture at shot size; add form first (muzzle, muscle, fins, claws), then surface |
| Train and track, first version (Scaredy-Cat) | "the train could be a bit more detailed, along with the train tracks. It just kind of stops" | rods, pipes, rivets, lamp; the track runs on past the bridge to somewhere |
| Pie slice, store model 883564043, and our first flat one (Pie) | "that cherry pie looks horrible"; "super undetailed" | `pie_slice`, `pie_whole`, built from zaiyh's two pictures |
| Pie with fat strips and loose cherry balls (Pie) | "That's not how pie should look" | food is copied from a picture, never from memory |
| Plain store dog as Biscuit (Pie) | "a highly detailed dog model instead of using the Roblox one" | `library/props/biscuit_fur`: fur, joints, a tail that moves |
| Sets of plain SmoothPlastic, everything from Blender in flat colour (Pie) | "a bunch of untextured, undetailed mess" | store models and catalog clothes with wood, brick, stone and cloth grain |
| Bare block people, no hair, printed faces (Three Words) | "it doesn't look good at all" | catalog hair, shirt, trousers and drawn faces from the first test on |
| Blank clothes, flat-box town hall, plain hero suit (Monster Dad) | "the clothing on some of the characters is all just blank"; "not detailed enough" | catalog clothes on everyone; frames, stone and trim on buildings |
| Round puppet monster with huge shiny eyes (Monster Dad) | "too goofy and the model is like super undetailed" | a detailed design picture zaiyh picks first, then the model beside it |
| Clock of bars on a white disc (Monster Dad) | "The clock model's kind of trash" | a modelled face, hands, rim and slate roof (`town_kit.py`) |
| Trees as balls on a stick (Monster Dad) | "Those trees aren't going to cut it" | `library/nature/real_*`, grown leaves |
| Shoes with no detail, a prop that does not read as a shoe (Back Row) | "the shoes and other models have 0 detail to them" | a close still at shot distance beside a real picture, before the scene |
| Bland cup, car, photos (One More Second) | "some models in this video were very, very bland" | second material, bevelled rim, one readable detail |
| Fire and smoke as balls (Shield Summon) | "the one with the smoke and the fire that looks horrible" | ParticleEmitters (`vfx` skill) |
| Houses as small as people, shrunk to fit (Three Words, Candles) | "the houses [...] are the same size as the characters. That makes no sense" | door 1.2-1.3 people, two storeys 7-9 people; move it back, never shrink it |
| Tight streets, a city that ends in grass (Streetlight, Monster Dad) | "way too close to each other"; "a plain grass field that makes no sense" | 16 studs between fronts, built past the frame to a skyline |
| The same person twice in a crowd (Monster Dad) | "two of the same exact people in front of each other" | everyone different |
| Props with no reason to be there (acting test) | "you just place random props, well, in a random area" | the reasons table, `set-building` step 0 |
| Blankets that do not fit the bed (Three Words) | "the blankets aren't the same as the bed" | measure the real top and turn of a store model before dressing it |
| Hair in two colours; the acting-test boy's hair; hair floating over the head | "why is her hair multicolored?"; "I don't like his hair" | one colour, catalog hair as Studio wears it, seen from front, back, side and above |
| Heads too big (Back Row) | "What's wrong with the characters heads they are so big" | the approved body |
| Scared faces with pupils and dark rings; mouths too small (acting test, Candles) | "Those don't look good"; "their mouths are so small you can't even see them" | `library/faces/Strong.luau`, judged at the size of the shot |
| Boring, still faces (Back Row) | "the faces are boring" | a feeling per shot, thick mouth and brows |
| Arms out like wings, waddling walk (Class Photo) | "why does he look like he's flying when he's moving his arms?" | `library/actions/Moves.lua`; the body faces what the hand touches |
| Two people standing in an eye (Monster Dad) | "What is that? Doesn't make any sense" | the watching face, then a cut to what it sees |

## Places and props of this video
### Scaredy-Cat: the places, and why each thing is in them

Same setup as `library/actions/acting-test/PLACES.md` (zaiyh, 2026-12-30: "do some real thinking on why for everything you place"; asked for again on this video the same evening).
No reason, no object. Things sit at the edges where their user needs them; the middle stays free. One thing repeats in a row. **Full red is only the cape.** Frost blue is only fear.

**Story props, in the order they change**
| Prop | First | Changed | Paid off |
|---|---|---|---|
| The cape | the brother wears it, very pleased (s11) | the tag says WREN (s47); he ties it on her (s76) | she wears it on the bus roof, both names on the tag (s102, s104) |
| The mittens | cream, among people in shorts (s17) | each pair bigger, hiding more blue (s69) | in the bin, then on him (s103, s106) |
| The school bag | on the lamp hook over the drop (s35) | the strap in her teeth (s73) | bursts along the train (s98) |

**Where models come from, in order:** `library/`, our own Blender build, Studio's mesh tool for background things, the catalog. Meshy costs credits: ask first. A story prop is never made of stacked parts.

### The train bridge
**Theme:** a railway bridge that was never meant for children. **Big shape:** the round front of the engine filling the iron frame.
| Object | Who put it there, and why | What it does |
|---|---|---|
| Iron frame, the same bay repeated | the railway, to carry trains over a gorge | shrinks the children; its lines lead to them |
| Sleepers with gaps, river far below | bridges have no floor | she sees the drop between her feet: why she cannot step on |
| Plank walk on one side | the railwayman walks it to check the lamps | how the brother gets out to the middle |
| Lamp arm at the middle | the railwayman hangs his lamp there | the bag's hook, over the drop |
| Hut, sand bucket, signal, at the town end only | he shelters there; sand for icy rails; the arm says a train is due | the signal arm drops before the train comes; they jump past the hut |
| Pines and long grass on both banks | nobody mows a cutting | the soft landing |

### The kids' street, with Mr. Pell's garden
**Theme:** a street where everybody has somebody who makes them laugh. **Big shape:** the yellow bus.
| Object | Who put it there, and why | What it does |
|---|---|---|
| One cape on a hook by every front door, each its own colour | one brave person per family wears it | says the rule without words; none is red |
| Yellow bus, ladder up the back | school run; the ladder is for the roof rack | young Wren climbs it; she rides it at the end |
| Mr. Pell's flower beds in rows, bird bath, tipped can | he gardens every day and was watering when the wasp came | the garden goes wild round him; the bird uses his arm |
| Lamp posts and the bin in one row on the pavement | the council | what Wren hides behind while he struts on the wall; the bin takes the mittens |
| High brick wall | the end of somebody's yard | he struts along it; later she runs under it to catch him |
| Bus stop and bench | children wait there | one of the headbutt places |
| The iron bridge at the far end | the railway | it is always waiting at the end of the street |

**Taken out:** flags across the road, awnings, all red paint.

### School gate
**Theme:** two hundred children and nowhere to hide. **Big shape:** the gate arch with the school behind.
| Object | Who put it there, and why | What it does |
|---|---|---|
| Two long railings with bikes along them | children park there | become the two walls of bleating children |
| Painted hopscotch down the middle | the youngest play it | an empty lane she has to walk alone |
| Bags in a heap by the gate | dropped to play | where he takes hers from |

### Home: hall, front room, bedroom
**Theme:** a warm house where one person is always cold. **Big shape:** the round birthday table; in the bedrooms, the bed. Her room is across the hall from his (script: "I ran to her room").
| Object | Who put it there, and why | What it does |
|---|---|---|
| His bed and lamp | he sleeps here | the cape and the tag are read by this one lamp |
| Her bed under the window, across the hall | she sleeps here | empty bed, open window, curtain blowing |
| His shelf: shark tooth, zoo ticket | trophies of what he did | the jokes of the first part come back as proof |
| Her drawer of mittens, small to huge | she keeps needing bigger ones | the reveal of how much she hid |
| Sofa facing the birthday table, paper hats | the family party | everybody else can laugh; she cannot |
| The old bedroom, the same room years before, one tiny bed, a coat on the door | the coat's shadow is the claw | what he was afraid of when she gave him the cape |

### Sea and zoo rock
Small joke sets, about 1.5 s each. The shark, the lion, the sand and the fence are the whole set, plus one row of striped huts on the beach (families keep their chairs there; it says seaside at a glance): Wren stands where a parent would stand, and it is her we look back at later.

## Look of this video
### Scaredy-Cat: the look (stage 2)

**Look statement:** a bright, warm small town where fear is the only cold thing in it: frost blue on skin, and one red cape.

**Accent rule:** full red belongs to the cape and nothing else. No red doors, flowers, bus lights or bridge paint. Frost blue belongs to fear.

### Colour strip
| Beat | Main | Support | Accent |
|---|---|---|---|
| Mr. Pell, the town | sunny green, cream | sky blue | frost blue on him |
| The cape, shark, lion | sea teal, then gold | white foam, sand | red cape |
| Wren is weird | warm wood, peach | teal jumper | cream mittens |
| School goes "baa" | pale brick, yellow bus | grey path | one teal girl alone |
| The dare, the bridge | late gold sun | blue-green iron | red cape over the drop |
| The tag, night | deep blue room | one amber lamp | red cape, crayon name |
| He was four | one amber hue only | brown shadow | red cape, brighter |
| The run, the bridge | navy, near black | white train light | frost blue on Wren, red cape |
| After | clean morning yellow | sky blue | red cape, on her |

### Three signature images
1. **Frame 0:** a frost-blue man stuck mid-swat in a sunny garden, the wasp still going round his nose.
2. **The turn:** two children forehead to forehead on a black bridge, the train's light white behind them, her in the red cape.
3. **The ending:** Wren standing on the yellow bus roof, arms wide, cape flying, her brother tiny below with his hands on his head.

### Sets
| Set | Who, and what they left | Light | Landmark | Have it? |
|---|---|---|---|---|
| Mr. Pell's garden on the kids' street | he gardens: tipped watering can, half-planted bed, neighbours' joke books at his feet | high sun | Mr. Pell; the bus parked at the far end | look first at `maple_row`, `suburb` |
| School gate | 200 kids a day: bikes, bags, painted hopscotch | midday | the gate | look first at `school`, `classroom` |
| Train bridge over a deep river | railwaymen: lamp hut, sand bucket, worn plank walk | gold, then the train | the long iron span | new, HARDEST, first sample |
| The children's rooms | he: shark tooth, zoo ticket. She: a drawer of mittens, each pair bigger | one lamp | the two beds, same wall | new |
| Birthday table | family: cake, paper hats | window | the cake | look first at `living_room` |
| Sea, and the zoo rock | gags of about 1.5 s each | sun | shark; lion | new, small |

### Cast
- **The brother (narrator):** the smallest shape, always under the red cape. The recurring main character's look, unless zaiyh says otherwise.
- **Wren:** a head taller, teal jumper with long sleeves, dark hair. Odd feature: cream mittens that are bigger in each part of the story.
- **Mr. Pell:** round, straw hat, braces, one arm up. Frost blue until the end.
- **Frozen looks like:** pale blue skin, frost at the edges, completely still while everything round it moves.

### Story prop
The cape. First seen on him, on the shark. Changes when the crayon name shows. Pays off when she wears it on the bridge and on the bus.
Second thread: the mittens grow. Never explained until "She just got bigger mittens."

### Hard list, hardest first
| Shot | Staging that shows it | Reference |
|---|---|---|
| Headbutt that is a hug | side on, level lens, both faces seen, the light in the gap between them | R18, R21, R47 |
| Cape that moves | modelled cloth in several shapes, tested on a run before any scene | none: make a sample |
| Wren carries him, running | three-quarter front, train light behind, him over her shoulder facing us | R23, R24 |
| Bag in her teeth | medium, strap across the mouth plate, eyes moving | R19 |
| Mitten on his back | from behind him, over the cape-less shirt, the hand arrives from the edge | R06, R18 |
| Opening a door with her teeth | side on, handle at mouth height, mittens hanging | R16 |
| Asleep on a lion | wide, lion breathing, him rising and falling with it | none: make a sample |
| The crayon name | close, one lamp, his thumb moves off the name | R08 |

### Lessons carried in
First wide by shot 3 and wides 20% or more (Pie). Doors and houses measured beside the children (Three Words). A reason for every object, written before it is placed (acting test). Plain calm background behind every head. No child walks with flying arms: Roblox's own walk.

## Commands
- Check only: `.venv\Scripts\python.exe scripts/roblox/record.py projects/scaredy-cat/studio/Shots.lua out/scaredy-cat/<name> --from A --to B --check-only`
- Record: the same without `--check-only`. No other command records a clip.
- Studio: set STUDIO_ID and REC_STUDIO to the open place's id (list_roblox_studios) and REC_POLISH=0. One chat uses Studio at a time.

## Report back to the main chat
What is made (file paths), what was looked at full size, every check's result with numbers, what is wrong or unchecked, what was changed from a card and why. Send nothing to zaiyh: the main chat does. Commit only your own files, by path.
