# Brief: scaredy-cat, rough, s41-s62

This page is everything. Do not go by memory of another chat. Read it to the end, open the pictures, then start.

**Make:** one simple still for each of s41-s62, at the size, angle and moment on its card, for the rough cut
**Finished means:** stills s41.jpg to s62.jpg are in out/scaredy-cat/rough_stills/ with a sheet; record.py --check-only on their frames passes shot_mix, camera_move and overlap_check
**Load these skills first:** camera. **Stage file:** `workflow/stages/03-preproduction.md`

**Facts for this job:** Read projects/scaredy-cat/ROUGH.md first: how s1-s40 were made, the traps, and what to redo after a restart. New shots go in projects/scaredy-cat/studio/rough.luau. Night and bridge shots must stay readable: faces and the red cape clearly lit (s34-s40 came out dark). s43-s55 are the heart of the story: the tag and the memory must be understood without sound. Rough means fast: simple poses are fine, wrong size or a blocked view is not. zfight fails on several sets are known and are fixed later, before the first clip: note them, do not fix them now. Look at all on one sheet and fix once. Do not use any waiver. When done, add new traps to ROUGH.md, save the Studio place, commit your files by path and push. Aim for about 45 minutes.

## What zaiyh said, word for word
# Scaredy-Cat: what zaiyh said about it (exact words, newest first)

Add every new sentence here the moment it is said. Never shorten or improve it.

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
### s41: "She looked at me."
- before: s40 (W, slide L along the rail): the two of them at two ends of a long rail
- after: s42 (W, pull 30% past the bag): one small girl walking away down a long track
- **s:** 0.97
- **size:** C
- **set:** BRIDGE
- **must be seen:** her face, not crying any more
- **who does what (notice, act, react):** one blink, mouth shuts
- **also moving:** hair
- **light and colour:** sun going
- **sound:** wind drops
- **camera:** push 10%, very even
- **props:** none
- **reference:** R18
### s42: "Then she went home."
- before: s41 (C, push 10%, very even): her face, not crying any more
- after: s43 (M, arc L 14 over the bed): him in bed scratching his neck
- **s:** 1.06
- **size:** W
- **set:** BRIDGE
- **must be seen:** one small girl walking away down a long track
- **who does what (notice, act, react):** mittens at her sides; the bag still swings, near; pull-back past it
- **also moving:** bag
- **light and colour:** gold to grey
- **sound:** steps
- **camera:** pull 30% past the bag
- **props:** bag, track
- **reference:** R12
### s43: "That night, my cape was itching,"
- before: s42 (W, pull 30% past the bag): one small girl walking away down a long track
- after: s44 (F, push 12% + slide R): him at the lamp with cape and scissors
- **s:** 1.73
- **size:** M
- **set:** BEDROOM
- **must be seen:** him in bed scratching his neck
- **who does what (notice, act, react):** twists, claws at the collar
- **also moving:** lamp shade, curtain
- **light and colour:** blue room, amber lamp
- **sound:** scratch
- **camera:** arc L 14 over the bed
- **props:** blanket, cape, lamp
- **reference:** R08
### s44: "so I got the scissors to cut off the tag."
- before: s43 (M, arc L 14 over the bed): him in bed scratching his neck
- after: s45 (I, push 18%): a cloth tag with crayon under his thumb
- **s:** 2.15
- **size:** F
- **set:** BEDROOM
- **must be seen:** him at the lamp with cape and scissors
- **who does what (notice, act, react):** sits on the bed edge, turns the collar over, brings the scissors in
- **also moving:** moth at the lamp
- **light and colour:** amber on red
- **sound:** scissors
- **camera:** push 12% + slide R
- **props:** scissors, cape, lamp
- **reference:** R17
### s45: "There was a name on it, in crayon."
- before: s44 (F, push 12% + slide R): him at the lamp with cape and scissors
- after: s46 (M, arc R 10): him frowning, leaning in
- **s:** 2.02
- **size:** I
- **set:** BEDROOM
- **must be seen:** a cloth tag with crayon under his thumb
- **who does what (notice, act, react):** thumb covers it, scissors stop
- **also moving:** thumb
- **light and colour:** amber
- **sound:** none
- **hard?:** hand
- **camera:** push 18%
- **props:** tag, scissors, thumb
- **reference:** R30
### s46: "It wasn't mine."
- before: s45 (I, push 18%): a cloth tag with crayon under his thumb
- after: s47 (I, push 25%): WREN in wobbly crayon
- **s:** 1.23
- **size:** M
- **set:** BEDROOM
- **must be seen:** him frowning, leaning in
- **who does what (notice, act, react):** tilts it to the lamp
- **also moving:** moth
- **light and colour:** amber half face
- **sound:** none
- **camera:** arc R 10
- **props:** tag, lamp
- **reference:** R30
### s47: "It said "Wren.""
- before: s46 (M, arc R 10): him frowning, leaning in
- after: s48 (C, push 12% + rise): his eyes filling
- **s:** 1.43
- **size:** I
- **set:** BEDROOM
- **must be seen:** WREN in wobbly crayon
- **who does what (notice, act, react):** thumb slides off
- **also moving:** lamp flicker
- **light and colour:** amber, red
- **sound:** one soft note
- **camera:** push 25%
- **props:** tag, thumb
- **reference:** R30
### s48: "And I remembered."
- before: s47 (I, push 25%): WREN in wobbly crayon
- after: s49 (W, push 12% + drop): a tiny boy in a huge dark room
- **s:** 1.03
- **size:** C
- **set:** BEDROOM
- **must be seen:** his eyes filling
- **who does what (notice, act, react):** looks up slowly to the wall between his room and hers
- **also moving:** lamp light
- **light and colour:** amber
- **sound:** room tone out
- **camera:** push 12% + rise
- **props:** cape
- **reference:** R19
### s49: "I was four. It was dark,"
- before: s48 (C, push 12% + rise): his eyes filling
- after: s50 (F, slide R along the blanket to his toes): his blue frosted feet sticking out
- **s:** 1.8
- **size:** W
- **set:** PAST
- **must be seen:** a tiny boy in a huge dark room
- **who does what (notice, act, react):** knees up, only his eyes over the blanket
- **also moving:** curtain shadow like a claw
- **light and colour:** one amber hue
- **sound:** creak
- **camera:** push 12% + drop
- **props:** bed, blanket, claw shadow
- **reference:** R35
### s50: "and my toes had frozen solid."
- before: s49 (W, push 12% + drop): a tiny boy in a huge dark room
- after: s51 (F, rise with her): small Wren in the red cape climbing up like a hero
- **s:** 1.83
- **size:** F
- **set:** PAST
- **must be seen:** his blue frosted feet sticking out
- **who does what (notice, act, react):** tries to wiggle them; nothing
- **also moving:** frost creeping
- **light and colour:** amber, blue toes
- **sound:** crackle
- **camera:** slide R along the blanket to his toes
- **props:** blanket
- **reference:** R30
### s51: "A girl in a red cape climbed onto my bed."
- before: s50 (F, slide R along the blanket to his toes): his blue frosted feet sticking out
- after: s52 (M, arc L 12): her fearless grin in the dark
- **s:** 2.68
- **size:** F
- **set:** PAST
- **must be seen:** small Wren in the red cape climbing up like a hero
- **who does what (notice, act, react):** hauls herself up, stands, cape falls round her
- **also moving:** mattress dips
- **light and colour:** red glows
- **sound:** springs
- **camera:** rise with her
- **props:** bed, red cape
- **reference:** R16
### s52: "She wasn't scared of anything."
- before: s51 (F, rise with her): small Wren in the red cape climbing up like a hero
- after: s53 (F, arc R 24 round the two of them): the cape going from her shoulders to his
- **s:** 1.46
- **size:** M
- **set:** PAST
- **must be seen:** her fearless grin in the dark
- **who does what (notice, act, react):** sticks her tongue out at the claw shadow
- **also moving:** shadow shrinks
- **light and colour:** amber
- **sound:** none
- **camera:** arc L 12
- **props:** cape, claw shadow
- **reference:** R20
### s53: "She took it off, and put it on me."
- before: s52 (M, arc L 12): her fearless grin in the dark
- after: s54 (M, push 12% + arc L): her bleating face right up to his
- **s:** 2.06
- **size:** F
- **set:** PAST
- **must be seen:** the cape going from her shoulders to his
- **who does what (notice, act, react):** swings it round him, ties it
- **also moving:** cape in the air
- **light and colour:** red
- **sound:** cloth
- **hard?:** HARD cape
- **camera:** arc R 24 round the two of them
- **props:** cape, bed
- **reference:** R33
### s54: "And she went "baa," like a goat,"
- before: s53 (F, arc R 24 round the two of them): the cape going from her shoulders to his
- after: s55 (F, pull 15% + drop to his toes): him laughing, ice popping off his toes
- **s:** 2.04
- **size:** M
- **set:** PAST
- **must be seen:** her bleating face right up to his
- **who does what (notice, act, react):** forehead nearly on his, silly eyes
- **also moving:** hair
- **light and colour:** amber
- **sound:** none
- **hard?:** talk
- **camera:** push 12% + arc L
- **props:** blanket
- **reference:** R27
### s55: "till I laughed."
- before: s54 (M, push 12% + arc L): her bleating face right up to his
- after: s56 (F, follow him, low): him bursting down the dark hall with the cape in his fist
- **s:** 1.03
- **size:** F
- **set:** PAST
- **must be seen:** him laughing, ice popping off his toes
- **who does what (notice, act, react):** falls back giggling, feet kick; one fingertip of hers is blue
- **also moving:** ice chips
- **light and colour:** amber
- **sound:** tiny laugh, pop
- **camera:** pull 15% + drop to his toes
- **props:** blanket, ice
- **reference:** R33
### s56: "I ran to her room,"
- before: s55 (F, pull 15% + drop to his toes): him laughing, ice popping off his toes
- after: s57 (W, pull 30% out of the window): an empty bed, an open window, the curtain blowing
- **s:** 1.11
- **size:** F
- **set:** HOME
- **must be seen:** him bursting down the dark hall with the cape in his fist
- **who does what (notice, act, react):** slides on the rug, hits the door
- **also moving:** rug, door
- **light and colour:** navy, one lamp
- **sound:** bare feet
- **hard?:** run
- **camera:** follow him, low
- **props:** rug, cape, door
- **reference:** R24
### s57: "and her bed was empty."
- before: s56 (F, follow him, low): him bursting down the dark hall with the cape in his fist
- after: s58 (W, pull 25% + rise): tiny Wren alone on the moonlit bridge, the bag ahead
- **s:** 1.25
- **size:** W
- **set:** HOME
- **must be seen:** an empty bed, an open window, the curtain blowing
- **who does what (notice, act, react):** he stops in the doorway, small; pull-back out of the window
- **also moving:** curtain
- **light and colour:** moon
- **sound:** curtain
- **camera:** pull 30% out of the window
- **props:** bed, curtain, window
- **reference:** R25
### s58: "She'd gone to get my bag,"
- before: s57 (W, pull 30% out of the window): an empty bed, an open window, the curtain blowing
- after: s59 (M, arc R 14): Wren terrified and going anyway
- **s:** 1.33
- **size:** W
- **set:** BRIDGE
- **must be seen:** tiny Wren alone on the moonlit bridge, the bag ahead
- **who does what (notice, act, react):** shuffles sleeper to sleeper; pull-back
- **also moving:** river, mist
- **light and colour:** navy, moon
- **sound:** wind
- **camera:** pull 25% + rise
- **props:** bag, lamp, rails
- **reference:** R01
### s59: "so I'd never go back up there."
- before: s58 (W, pull 25% + rise): tiny Wren alone on the moonlit bridge, the bag ahead
- after: s60 (M, push 14% + slide L): him at the window, the glass shaking
- **s:** 1.65
- **size:** M
- **set:** BRIDGE
- **must be seen:** Wren terrified and going anyway
- **who does what (notice, act, react):** jaw set, eyes on the bag, frost up her neck
- **also moving:** hair, mist
- **light and colour:** moon, blue
- **sound:** crackle
- **camera:** arc R 14
- **props:** bag strap, frost
- **reference:** R19
### s60: "Then I heard the train."
- before: s59 (M, arc R 14): Wren terrified and going anyway
- after: s61 (W, slide R at his speed, high): a small boy sprinting down a long night street
- **s:** 1.17
- **size:** M
- **set:** HOME
- **must be seen:** him at the window, the glass shaking
- **who does what (notice, act, react):** head snaps round to it
- **also moving:** glass of water trembling
- **light and colour:** moon
- **sound:** far horn
- **camera:** push 14% + slide L
- **props:** window glass, curtain
- **reference:** R09
### s61: "I ran."
- before: s60 (M, push 14% + slide L): him at the window, the glass shaking
- after: s62 (M, follow him, running backwards): his face as he runs, working it out
- **s:** 0.87
- **size:** W
- **set:** STREET
- **must be seen:** a small boy sprinting down a long night street
- **who does what (notice, act, react):** cape on, straight at the bridge lights
- **also moving:** lamps passing, bins
- **light and colour:** navy, amber pools
- **sound:** feet
- **hard?:** run
- **camera:** slide R at his speed, high
- **props:** street lamps, cape
- **reference:** R24
### s62: "And I thought about the mittens."
- before: s61 (W, slide R at his speed, high): a small boy sprinting down a long night street
- after: s63 (F, push 12% + drop to her fingers): Wren on the sand, her fingers going blue
- **s:** 1.36
- **size:** M
- **set:** STREET
- **must be seen:** his face as he runs, working it out
- **who does what (notice, act, react):** runs at us, eyes far away
- **also moving:** street behind
- **light and colour:** lamp, dark, lamp
- **sound:** breath
- **hard?:** run
- **camera:** follow him, running backwards
- **props:** cape
- **reference:** R22

## Reference pictures
PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R18.jpg`
### R18 Face behind bars
place: interior cell; time: night; mood: trapped; shot: close through bars; action: cry, touch; stage: middle; verdict: reference
`skins @ 0:24.8-0:26.8`
**Eye goes to** Guard pushes him in; then face between bars with tears, block arm ends resting against the bars.
**Why it works** Bars are foreground and meaning. Arm ends pressed on a bar read as holding.
**Do this in Studio** Lens 3 studs from the bars, face in the widest gap, arm ends touching the bars at chin height, body allowed to fall dark.
**Prevents** Trying to wrap a block hand around a thin pole.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R12.jpg`
### R12 Four districts meet at one town
place: exterior maze; time: day; mood: scale; shot: aerial; action: drift; stage: establishing; verdict: reference
`ghost @ 0:05.95-0:07.6`
**Eye goes to** Sand, ice, purple crystal and green wedges meeting at a warm centre.
**Why it works** Each area is one flat colour, so later shots are placed by colour alone.
**Do this in Studio** Give every location one ground colour and one light colour; show them together once, early.
**Prevents** Viewers not knowing where a scene is.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R08.jpg`
### R08 Cold cell to warm bed
place: interior cell, interior bedroom; time: night; mood: justice, peace; shot: close then top-down; action: sleep, object, transition; stage: ending; verdict: reference
`skins @ 2:43.7-2:48.6`
**Eye goes to** Villain close, white scared eyes turn flat black; teal wall, hard white shirt; 2:45.4 cut to a warm bed from above, glowing key at the end of a block arm; 2:47.4-2:48.6 straight-down, symmetrical, nearly still.
**Why it works** The opening's key and warmth return; the last second is stillness after a fast video.
**Do this in Studio** Cross the arms on the chest and let the key stick out past the arm end. Lens straight down, one warm light, no move for the last second.
**Prevents** Stopping on the busiest shot.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R17.jpg`
### R17 Alone on the porch
place: exterior house; time: night; mood: sad; shot: side-on full figure to close; action: sit, cry; stage: middle; verdict: reference
`ghost @ 0:44.9-0:46.9`
**Eye goes to** Boy small and low on the steps, unlit lantern beside him; closer angle at 0:46.3; blue bead tears by 0:46.9.
**Why it works** The window is lit and warm, he is outside it. Tears come only after the still.
**Do this in Studio** Lens at seated eye height, slow push 1.4 s, cut closer, then show tears as 3-4 blue beads per eye. Keep the lit window in the top corner.
**Prevents** Sadness shown only by a frown decal.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R30.jpg`
### R30 Coin on the arm
place: interior ice cave; time: day; mood: wonder; shot: object to face; action: object; stage: middle; verdict: reference
`ghost @ 1:42.35-1:44.4`
**Eye goes to** Coin lying flat on top of the arm end near the lens, then up to a plain face. Coloured light changes on the hair.
**Why it works** No grip attempted: the arm is a shelf. Pale background makes dark hair and coat a clean shape.
**Do this in Studio** Arm raised about 60 degrees toward the lens and turned so its top face shows; weld the object on that face, 0.02 studs clear; tilt up to the face and hold.
**Prevents** Objects poking out of block hands like loose bars (compare R40, R54).

# Crowd and reveal

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R19.jpg`
### R19 Smiling while crying
place: exterior alley; time: night; mood: trapped, brave; shot: chest-up push; action: cry; stage: middle; verdict: reference
`skins @ 0:14.1-0:15.7`
**Eye goes to** Smile stays, tears fall; neon shapes far behind.
**Why it works** Mouth and tears disagree, so the viewer works out the feeling.
**Do this in Studio** Keep the smile decal, add tear beads only; deep background 40 or more studs away with small coloured lights.
**Prevents** One-note faces.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R35.jpg`
### R35 Present to memory in one hue
place: exterior house; time: memory; mood: loss; shot: match on a person; action: transition; stage: middle; verdict: reference
`ghost @ 0:46.3-0:49.4`
**Eye goes to** Full colour present, then a sepia world with one pale lantern.
**Why it works** Nobody needs a caption to know it is the past.
**Do this in Studio** Per-shot grade: one hue, low saturation, one light left bright. Same grade every time the past returns.
**Prevents** Memories that look like the next scene.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R16.jpg`
### R16 The janitor in front of the great door
place: interior vault; time: day; mood: small person, big secret; shot: full figure, centred; action: work, object; stage: introduction; verdict: reference
`skins @ 0:39.65-0:41.2`
**Eye goes to** Orange hair against grey. He fills about 30%, yet the round door behind him acts as a halo. Mop swings about every 0.3 s; yellow bucket beside him.
**Why it works** Job, place and status in one frame. Only he, the gold trim and the bucket have colour.
**Do this in Studio** Stand him on the centre line, 10 or more studs in front of a round or rectangular shape twice his height. Lens 3 studs, slow push. Mop shaft passes the arm end; no grip shown.
**Prevents** Introducing a character as a floating head, or lost among furniture.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R20.jpg`
### R20 Three faces in 0.7 seconds
place: exterior maze; time: night; mood: shock; shot: waist-up; action: reaction; stage: middle; verdict: reference
`ghost @ 1:36.66-1:37.3`
**Eye goes to** White-eyed gasp, then gritted teeth, on a mild push.
**Why it works** Heavy, simple marks: two eyes and one thick mouth stay readable at phone size.
**Do this in Studio** Swap face decals on the stressed word. Mouth line thick enough to read at 100 px wide.
**Prevents** Still faces, and thin mouths that vanish on a phone.

# Walk and run

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R33.jpg`
### R33 White, empty cloth, father
place: exterior maze; time: night; mood: shock, joy; shot: hide then reveal; action: reveal, magic, reaction; stage: climax; verdict: reference
`ghost @ 2:30.45-2:35.6`
**Eye goes to** White rays; 2:32.0-2:34.0 an empty flattened sheet with a stunned friend behind; 2:34.1-2:35.6 father rises into frame from below.
**Why it works** Hide, show what is left, then show who. The gap makes us ask.
**Do this in Studio** Full white 6-10 frames; cut to the aftermath object low in frame; hold about 2 s; raise the person into a waiting composition.
**Prevents** Reveals that pop on in one cut.

# Magic, change, atmosphere

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R27.jpg`
### R27 Profile argument
place: exterior forest; time: day; mood: tense; shot: two-shot profile; action: conversation; stage: middle; verdict: reference
`hexed @ 1:18.5-1:19.6`
**Eye goes to** Two profiles facing each other, arms crossed, one green and one purple.
**Why it works** Colour and posture say "opposites" with the sound off.
**Do this in Studio** Lens at 3.5 studs, side-on, both waist-up; clothing hues opposite; crossed arms need no hand contact.
**Prevents** Talking heads cut one by one with no space between them.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R24.jpg`
### R24 Running to the bright door
place: interior lobby; time: night; mood: urgent, hope; shot: from behind; action: run; stage: climax; verdict: reference
`skins @ 2:32.35-2:33.6`
**Eye goes to** Girl centred on gold elevator doors, the brightest plane; floor lines lead there.
**Why it works** Even with his back to us we know the goal.
**Do this in Studio** Goal person stands in front of the brightest surface; runner leaves the lens along floor lines; lens 2 studs.
**Prevents** Back-of-head runs to nowhere (compare R53).

# Sit and talk

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R25.jpg`
### R25 Alone at the long table
place: interior hall; time: night; mood: lonely; shot: held wide; action: sit; stage: middle; verdict: reference
`hexed @ 1:24.4-1:25.9`
**Eye goes to** Girl alone at a table, stern portrait above; a ghostly granny drifts past without looking.
**Why it works** Being ignored is the action.
**Do this in Studio** Held lens, cold window light, empty chairs, one thing moving behind the sitter.
**Prevents** Seated shots with no event.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R01.jpg`
### R01 Runner, giant maze, red threat
place: exterior maze; time: night; mood: fear, scale; shot: low wide to aerial; action: run, reveal; stage: opening; verdict: reference
`ghost @ 0:00.0-0:03.0`
**Eye goes to** 0.0 tilted dark ivy wall with one blue edge line; 0.2 level, small runner lower right with white scared eyes, lit gate far behind; 1.0-1.4 lens climbs back and up; 1.4-2.6 endless blue-edged maze with a warm town in the centre; 2.8 dissolve down; 3.0 same spot, now red, monster in the wall, boy recoils.
**Why it works** Person, then size of the problem, then threat, in 3 s. The one warm patch says "safe" without words.
**Do this in Studio** Lens at 2 studs behind the runner, roll 20 degrees on frame 0 and level by 0:00.2; pull up to a high aerial; neon edge strips on dark walls; one warm cluster. Return to the start spot and change only the light colour.
**Prevents** A pretty but calm first shot where nothing is at stake.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R09.jpg`
### R09 The face in the round window
place: interior ship; time: night; mood: loss; shot: over the head; action: reveal, reaction; stage: ending; verdict: reference
`old-souls @ 2:45.7-2:51.7`
**Eye goes to** Crying close-up; 2:47.75-2:50.0 boy from behind in a doorway as men pass; 2:50.15 his head big at the bottom, brother smiling in a round window, turning see-through gold, held to the end.
**Why it works** Window is a frame and a barrier at once. The final change happens to the thing being looked at.
**Do this in Studio** Foreground head in the bottom third, bright circle above it holding the other person; tween Transparency and tint to gold, then hold 1 s.
**Prevents** Cutting away before the feeling lands.

PICTURE, open it first (start, middle, end): `out/scaredy-cat/briefs/refs/R22.jpg`
### R22 Walkers do the push-in
place: interior corridor; time: day; mood: nervous; shot: full figure to chest-up; action: walk; stage: middle; verdict: reference
`skins @ 1:18.1-1:19.4`
**Eye goes to** Two people coming straight at the lens, one worried and one set, door edges either side.
**Why it works** Subject grows on its own; two faces, two attitudes.
**Do this in Studio** Lens still at 3 studs inside a doorway; bodies start full height and stop at chest-up after 1.3 s.
**Prevents** Slow camera pushes on standing dolls.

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
