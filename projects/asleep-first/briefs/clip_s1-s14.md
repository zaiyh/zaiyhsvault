# Brief: asleep-first, clip, s1-s14

This page is everything. Do not go by memory of another chat. Read it to the end, open the pictures, then start.

**Make:** Fix the weak spots of shots s1 to s14 (frames 0 to 466, version c) so each one holds beside its reference, ready for version d. Do NOT record: the main chat records.
**Finished means:** Every row of the differences table is fixed or honestly named as still open; a fresh beside picture of every changed shot exists and was opened; the people, feet, hands and flicker checks on frames 0 to 467 pass in the check-only run; a short report lists per shot what changed, what still differs and what was not checked.
**Load these skills first:** scene-match, camera, characters, set-building, materials, lighting, animation. **Stage file:** `workflow/stages/06-shots.md`

**Facts for this job:** FIRST read projects/asleep-first/HANDOFF.md whole (sections 0 and 5 matter most), then state.md, then the last section of notes.md ('2027-01-02, 32 GB PC'): its table is your work list, biggest first: s10, s11, s5, s4, s8, s6, s9, s14, s12, s1/s3, s2.
METHOD per shot: open its reference (out/asleep-first/briefs/refs/Rxx.jpg, the table names it), then our current pair in out/asleep-first/beside/, change, take stills at the first, middle and last moment, run beside.py, open the pair, list what still differs, fix again. Two failed fixes of the same kind means change the approach. Hardest first. Light only against a reference lit the same way: street and hill night R01, R03 first frame, R06, R19; rooms at night R26, R15, R25, R08; breakfast day R07, R22, R16, R28.
WHERE: acting and lenses of s1-s14 live in projects/asleep-first/studio/rough6.luau (wins over rough1 and rough5). Sets: street_ref.luau, house_ref.luau, hill_ref.luau, other_ref.luau. You may edit rough6, hill_ref, other_ref, street_ref and the HALL/LIVING/STAIRS/KITCHEN parts of house_ref; leave BEDROOM alone. s10's near town and s11's window are built inside S.s10 and S.s11.
KEEP: zaiyh likes the detail of s1 and s12, so there only light and contact change, compared with the liked picture. Lens level or slightly above, never low up at a face. Calm acting, no sliding feet, nobody through furniture, hands really touch. People stay real catalog R6 bodies, hair and clothes unchanged. New props come from Blender or library/, never stacked parts for a story thing. Look at workflow/rejected-models.md first.
STATE: Studio is open with place asleep-first.rbxlx, all props pushed, all worlds and cast built today, stills of s1 s9 s12 proven equal to version c. One connection at a time. After many rebuilds save with save_place.ps1 (its path was changed today and not yet run: check that it saves). s9's light fix is already in the code; look whether it cured the near white arm. First frame of each shot: s1 0, s2 37, s3 62, s4 87, s5 122, s6 147, s7 187, s8 216, s9 258, s10 285, s11 304, s12 345, s13 387, s14 428, end 467.
LIMITS: never loosen a check or a limit; the gates, the check results, the state page and zaiyh's page belong to the main chat or the scripts. Never send anything to zaiyh, no commits (the main chat commits). Reference pictures and side by sides stay in out/, never in the repo. Do not stop programs you did not start (RobloxPlayerBeta is zaiyh's own). Keep old pictures: write new stills under a new name or folder. Do not rush, correct comes first, but run independent slow steps at the same time where Studio is not involved.

## What zaiyh said, word for word
# What zaiyh said about this video, word for word

**2027-01-01**
- "Using zaiyhs vault lets get started on a new video"
- (offered three ideas; 3 was "Never Fall Asleep First": every time you sleep you forget someone you love, the tired sister, a name badge) "Let's do 3 make sure we have a good use of props through out the story"
- Length: asked, not answered. Working to the standing 1:30.
- On the first script (asked: a yes at 1:51, or cut closer to 1:30?): "If it needs to be a bit longer, that's totally fine. Because I just uploaded a video and it is longer. However, it's performing extremely good. So as long as if the script's better, it could be longer."
  This settles the length. It does not say yes to the script itself, so `script_yes` stays empty.
- On version 2 (asked: is this script a yes?): "Let's have the test readers read it."
- On the five proposed changes: "I think we should keep the in this town. But yeah, we can make it a little sister. Or change it to an older brother or a little brother."
  Done: "In this town" stays; little brother picked by Claude from those options, because the last two videos had a sister.
- On version 3 (asked: is this script a yes?): "have the reviewers review it."
- On the edits made after the reviewers: "Now make sure the reviewers aren't making it worse now."
- **Script yes:** "Alright let's lock in the script before you build anything make sure to go over the instructions in the vault for the video"
- Asked for a song, or "go" for the shot cards: "Let's go fallen down"
- "Then go ahead and go shots"
- During the rough cut stills (2027-01-01): "Remember, when the story doesn't call for it, add some shots in a random area just for like a scenery change and to make it look nice."
- "Let me see a picture of him." (sent: rough Max, Gus, both)
- On the size of the badge and where it goes: "Okay, that's fine." Then: "Show me everything you have right now." (sent: 73 stills and the voice)
- On the 73 rough stills: "Like, obviously, you're gonna rebuild all these with the studio quality I want. No, because they're supposed to be built in Roblox Studio, not Blender. I thought we kind of went over that."
- Correcting me: "No, you can build props in Roblox Studio and models. I mean, Blender. You can do props and models in Blender. That's where they're supposed to be built. But it looks like the hair and the bodies were built in Blender, not Roblox Studio."
- "along with the background. Obviously, it looks like Blocky Studio instead of the new one. Did you use the Blocky Studio skill for this?" (no; no chat or helper loaded it)
- "And it's not about what the helper's loaded. I thought you were supposed to put the information in front of them [...] tools they need to get it done."
- Is it rough? "if we don't have to rebuild all of this, and you're just doing this to build my 15-second thing, then no, it needs to be built exactly the way I like it." Then: "Okay, if it's rough and every single thing gets rebuilt in the quality that I accept, then that's fine. But please hurry up."
- On the rough cut (asked: a yes, or what to change? I had named s84, s91, s57, s77 as weak): "FIX IT THEN  CONTTINUE"
- On the four fixed shots: "ok"
- In the s1-s18 chat, 2027-01-01 (checked in that chat's log): "So can you send me what the new pictures look like with the new Roblox Studio? Because right now it still looks like everything is like bland." Then: "Because it looks like you're just building everything in Blender. It doesn't really look like the detailed stuff I want in Roblox Studio. I thought I already pushed everything else."
  (That chat then showed three unfinished tests: cast try-on, badge, dog face. Nothing approved. Reading: detail in the places is the thing to win; "already pushed" is probably the craft teardown study of this day, a guess.)
- After the finished cast pictures: "show me the stills so far" (sent: 12 stills of the clip, new cast in the old stand-in sets)
- After those 12 stills and my list of what is wrong in them: "Okay, let's get it done." (go on; not a yes to a look)
- "show me the finished street" (sent: s1 street and s12 chalk wall, still being worked on)
- On the new street (s1) and chalk wall (s12) (asked: is this the level of detail you want for the rest of the places?): "Yeah, I like this detail. Continue."
  This sets the detail for every place. It is not the yes to the first clip.
- "Can I get ETA for the clip?" (said: about 11 PM, midnight if something is redone)
- After the 14 finished places: "And have you put these next to the reference clips?" (honest answer: only the first street before; then done for 12 of 14. Reading: do this before every send)
- After I named ways to make videos faster (reuse the town, fewer places, one video at a time): "Nope we will not ruin quality to push content faster that will not help me grow proceed as normal around 11 pm to 12am I shouldy other pc with 32 gb of ram so we can swap production to that"
  Quality before speed. The move to the 32 GB PC comes when zaiyh says it is there.
- On the first clip, Asleep First V1.mp4 (asked: a yes, or what should change? I had named s5 s6 s8 s9 s11 s12 as weak): "Fix all the weak spots." (not a yes yet; `v1_yes` stays empty)
- The other PC: "PC is here." Then, on what GitHub does not have: "make sure it's uploaded." And: "if you save the place, this computer is on the same account, so it should be able to open where you left off."
- On the handoff: "create an in-depth handoff explaining everything about the project prior. Then explain what we need to continue, explain what the quality needs to be, explain that they need to read the prompt, master prompts, the rules, lessons [...] and explain that they need to focus on references and what the quality intake needs to be."
- "I just want you to make sure he goes through the references and knows to put them together with the pictures."

**2027-01-02, on the 32 GB PC**
- While the place was being opened: "This computer has a lot of RAM, so you're able to open up extra tabs of Studio if needed to get this done quicker. Just don't rush and do everything correct."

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
- after: s2 (F, arc R 16 to his face): a dad's head dropping on a sofa between three wide-awake children
- **s:** 1.23
- **size:** W
- **set:** STREET
- **must be seen:** a whole street awake at 3 in the morning, a face in every lit window
- **who does what:** people at windows prop their eyes open, sip, slap their cheeks
- **also moving:** a blind snaps up, steam from cups
- **light and colour:** violet sky, mint-white windows
- **sound:** drums far off
- **hard?:** crowd
- **camera:** push 12% + slide L past a mailbox
- **props:** mailbox, coffee cups, deck chair
- **reference:** R01
- **lens and why:** low in the road, left 30, up 12: the lit houses tower
### s2: "the first one asleep"
- before: s1 (W, push 12% + slide L past a mailbox): a whole street awake at 3 in the morning, a face in every lit window
- after: s3 (W, rise 20% along the house fronts): one window in the lit row going dark
- **s:** 0.85
- **size:** F
- **set:** OTHER sofa
- **must be seen:** a dad's head dropping on a sofa between three wide-awake children
- **who does what:** his head sinks; three children stare at him, then lean away
- **also moving:** telly flicker
- **light and colour:** mint telly light on dark blue
- **sound:** none
- **camera:** arc R 16 to his face
- **props:** sofa, blanket, telly
- **reference:** R20
- **lens and why:** child height, right 40: he is the big one and he is losing
### s3: "in every house"
- before: s2 (F, arc R 16 to his face): a dad's head dropping on a sofa between three wide-awake children
- after: s4 (F, pull 25%): the same dad politely shaking his own daughter's hand
- **s:** 0.83
- **size:** W
- **set:** STREET
- **must be seen:** one window in the lit row going dark
- **who does what:** nobody; one light clicks off, neighbors' heads turn to it
- **also moving:** curtain falls shut
- **light and colour:** violet, one black window
- **sound:** light switch
- **camera:** rise 20% along the house fronts
- **props:** porch lights, trash cans
- **reference:** R11
- **lens and why:** from the lawn, right 25, up 15: the dark one sits in the middle
### s4: "forgets someone they love"
- before: s3 (W, rise 20% along the house fronts): one window in the lit row going dark
- after: s5 (M, push 14% + arc L): the daughter's face understanding
- **s:** 1.15
- **size:** F
- **set:** OTHER breakfast
- **must be seen:** the same dad politely shaking his own daughter's hand
- **who does what:** he offers a hand like a stranger; she takes it slowly
- **also moving:** toast pops up
- **light and colour:** first daylight, pale yellow
- **sound:** toaster
- **camera:** pull 25%
- **props:** breakfast table, toaster, cereal
- **reference:** R27
- **lens and why:** side on, table height: two profiles with a hand between
### s5: "by morning."
- before: s4 (F, pull 25%): the same dad politely shaking his own daughter's hand
- after: s6 (F, arc L 18): a big man in a bath robe sitting in a tub of ice
- **s:** 0.84
- **size:** M
- **set:** OTHER breakfast
- **must be seen:** the daughter's face understanding
- **who does what:** her smile goes out, she still holds his hand
- **also moving:** steam
- **light and colour:** pale yellow, her face lit
- **sound:** none
- **camera:** push 14% + arc L
- **props:** breakfast table
- **reference:** R19
- **lens and why:** just under her eyes, left 20
### s6: "Our neighbor sits in a bucket of ice"
- before: s5 (M, push 14% + arc L): the daughter's face understanding
- after: s7 (C, push 16%): one huge bloodshot eye and a drip frozen on his nose
- **s:** 1.32
- **size:** F
- **set:** STREET lawn
- **must be seen:** a big man in a bath robe sitting in a tub of ice
- **who does what:** he shivers in jerks, knees up, hugging himself
- **also moving:** ice slides out, breath clouds
- **light and colour:** violet, one mint porch light on him
- **sound:** ice rattle
- **hard?:** own prop
- **camera:** arc L 18
- **props:** metal tub, ice, slippers, alarm clock
- **reference:** own: no person in a tub
- **lens and why:** grass height, right 35, up 10: knees and face over the rim
### s7: "to stay awake."
- before: s6 (F, arc L 18): a big man in a bath robe sitting in a tub of ice
- after: s8 (W, pull 28%): a tiny woman in curlers behind a giant drum kit, the street shaking round her
- **s:** 0.97
- **size:** C
- **set:** STREET lawn
- **must be seen:** one huge bloodshot eye and a drip frozen on his nose
- **who does what:** the eye fights shut and springs open
- **also moving:** breath
- **light and colour:** mint edge light
- **sound:** teeth
- **camera:** push 16%
- **props:** none
- **reference:** R09
- **lens and why:** eye level, left 15
### s8: "His wife plays the drums."
- before: s7 (C, push 16%): one huge bloodshot eye and a drip frozen on his nose
- after: s9 (F, arc R 14 to her face): MOM, clear face, ponytail, blue nurse clothes, leaving
- **s:** 1.42
- **size:** W
- **set:** STREET lawn
- **must be seen:** a tiny woman in curlers behind a giant drum kit, the street shaking round her
- **who does what:** she hammers without looking; he bounces in the tub at each hit
- **also moving:** windows rattle, cups jump, a cat leaves
- **light and colour:** violet, mint windows, a lamp on the kit
- **sound:** drums
- **hard?:** own prop
- **camera:** pull 28%
- **props:** drum kit, tub, lawn lamp
- **reference:** R12
- **lens and why:** roof height of the porch, left 40, down 18: the whole lawn
### s9: "Mom works nights,"
- before: s8 (W, pull 28%): a tiny woman in curlers behind a giant drum kit, the street shaking round her
- after: s10 (M, push 12% + arc L): Max alone on a hilltop like a champion, the whole lit town far below him
- **s:** 0.9
- **size:** F
- **set:** HALL
- **must be seen:** MOM, clear face, ponytail, blue nurse clothes, leaving
- **who does what:** she kisses two heads, hooks her bag, steps back to the open door
- **also moving:** keys swing, moths at the porch light
- **light and colour:** warm hall against violet outside
- **sound:** keys
- **hard?:** MUST BE KNOWN AGAIN
- **camera:** arc R 14 to her face
- **props:** bag, keys, coat hook
- **reference:** R21
- **lens and why:** her chest height, right 20: her face full in the light
### s10: "so it's just me"
- before: s9 (F, arc R 14 to her face): MOM, clear face, ponytail, blue nurse clothes, leaving
- after: s11 (W, slide R past the lamp): two brothers in a stare-out across a rug, one half the size of the other
- **s:** 0.61
- **size:** M
- **set:** HILL night
- **must be seen:** Max alone on a hilltop like a champion, the whole lit town far below him
- **who does what:** he cracks his neck, hands on hips, grins at the town
- **also moving:** grass and his hood in the wind, tiny windows blinking
- **light and colour:** violet sky, big pale moon behind his head, mint town lights
- **sound:** none
- **camera:** push 12% + arc L
- **props:** lone tree, grass, town below
- **reference:** R03
- **lens and why:** under his chin, left 30, up 12: he thinks he is king of the town
### s11: "against my little brother Gus."
- before: s10 (M, push 12% + arc L): Max alone on a hilltop like a champion, the whole lit town far below him
- after: s12 (F, slide L along the wall): Max chalking a stroke on a black wall that runs up beside the stairs
- **s:** 1.39
- **size:** W
- **set:** LIVING
- **must be seen:** two brothers in a stare-out across a rug, one half the size of the other
- **who does what:** Max leans in; Gus smiles and blinks slowly
- **also moving:** the dog looks from one to the other, tail sweeps
- **light and colour:** white lamp in the middle, dark corners
- **sound:** dog tail
- **camera:** slide R past the lamp
- **props:** rug, lamp, dog bed, blanket fort
- **reference:** R27
- **lens and why:** floor height, side on: the size joke is the picture
### s12: "I keep score on the wall."
- before: s11 (W, slide R past the lamp): two brothers in a stare-out across a rug, one half the size of the other
- after: s13 (I, slide R, fast): MAX over a wall crowded with strokes
- **s:** 1.4
- **size:** F
- **set:** STAIRS wall
- **must be seen:** Max chalking a stroke on a black wall that runs up beside the stairs
- **who does what:** he strikes, blows the dust, steps back
- **also moving:** chalk dust
- **light and colour:** lamp from the left, dust lit
- **sound:** chalk
- **hard?:** HARD writing
- **camera:** slide L along the wall
- **props:** chalk, chalk wall
- **reference:** own: our only chalk entry is a rejected one
- **lens and why:** his shoulder height, right 50: hand, stroke and face in one line
### s13: "Max, two hundred."
- before: s12 (F, slide L along the wall): Max chalking a stroke on a black wall that runs up beside the stairs
- after: s14 (M, push 15% + arc R): Gus beaming next to a big clean zero
- **s:** 1.34
- **size:** I
- **set:** STAIRS wall
- **must be seen:** MAX over a wall crowded with strokes
- **who does what:** nobody; the strokes run on and on
- **also moving:** dust falls
- **light and colour:** white chalk on black
- **sound:** none
- **camera:** slide R, fast
- **props:** chalk wall
- **reference:** R03
- **lens and why:** close along the wall, steep right 65: no end to it
### s14: "Gus, zero."
- before: s13 (I, slide R, fast): MAX over a wall crowded with strokes
- after: s15 (M, arc R 12): Gus with both hands round a mug, milk on his lip
- **s:** 1.33
- **size:** M
- **set:** STAIRS wall
- **must be seen:** Gus beaming next to a big clean zero
- **who does what:** he pats the zero as if it were a medal
- **also moving:** his star pyjamas sleeve swings
- **light and colour:** lamp full on him
- **sound:** none
- **camera:** push 15% + arc R
- **props:** chalk wall
- **reference:** R49
- **lens and why:** his eye height, left 15

## Reference pictures
PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R01.jpg`
### R01 Runner, giant maze, red threat
place: exterior maze; time: night; mood: fear, scale; shot: low wide to aerial; action: run, reveal; stage: opening; verdict: reference
`ghost @ 0:00.0-0:03.0`
**Eye goes to** 0.0 tilted dark ivy wall with one blue edge line; 0.2 level, small runner lower right with white scared eyes, lit gate far behind; 1.0-1.4 lens climbs back and up; 1.4-2.6 endless blue-edged maze with a warm town in the centre; 2.8 dissolve down; 3.0 same spot, now red, monster in the wall, boy recoils.
**Why it works** Person, then size of the problem, then threat, in 3 s. The one warm patch says "safe" without words.
**Do this in Studio** Lens at 2 studs behind the runner, roll 20 degrees on frame 0 and level by 0:00.2; pull up to a high aerial; neon edge strips on dark walls; one warm cluster. Return to the start spot and change only the light colour.
**Prevents** A pretty but calm first shot where nothing is at stake.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R20.jpg`
### R20 Three faces in 0.7 seconds
place: exterior maze; time: night; mood: shock; shot: waist-up; action: reaction; stage: middle; verdict: reference
`ghost @ 1:36.66-1:37.3`
**Eye goes to** White-eyed gasp, then gritted teeth, on a mild push.
**Why it works** Heavy, simple marks: two eyes and one thick mouth stay readable at phone size.
**Do this in Studio** Swap face decals on the stressed word. Mouth line thick enough to read at 100 px wide.
**Prevents** Still faces, and thin mouths that vanish on a phone.

# Walk and run

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R11.jpg`
### R11 River with two kinds of town
place: exterior river; time: day; mood: divided; shot: high wide; action: drift; stage: establishing; verdict: reference
`hexed @ 0:03.4-0:05.4`
**Eye goes to** Bridge in the upper middle; black, purple-lit houses on the left bank, green cottages on the right.
**Why it works** The premise is a map: two colours either side of one line.
**Do this in Studio** Lens 60 or more studs up looking down the river; one hue of lit windows per side; slow drift, 2 s.
**Prevents** A generic town shot that says nothing about the story.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R27.jpg`
### R27 Profile argument
place: exterior forest; time: day; mood: tense; shot: two-shot profile; action: conversation; stage: middle; verdict: reference
`hexed @ 1:18.5-1:19.6`
**Eye goes to** Two profiles facing each other, arms crossed, one green and one purple.
**Why it works** Colour and posture say "opposites" with the sound off.
**Do this in Studio** Lens at 3.5 studs, side-on, both waist-up; clothing hues opposite; crossed arms need no hand contact.
**Prevents** Talking heads cut one by one with no space between them.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R19.jpg`
### R19 Smiling while crying
place: exterior alley; time: night; mood: trapped, brave; shot: chest-up push; action: cry; stage: middle; verdict: reference
`skins @ 0:14.1-0:15.7`
**Eye goes to** Smile stays, tears fall; neon shapes far behind.
**Why it works** Mouth and tears disagree, so the viewer works out the feeling.
**Do this in Studio** Keep the smile decal, add tear beads only; deep background 40 or more studs away with small coloured lights.
**Prevents** One-note faces.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R09.jpg`
### R09 The face in the round window
place: interior ship; time: night; mood: loss; shot: over the head; action: reveal, reaction; stage: ending; verdict: reference
`old-souls @ 2:45.7-2:51.7`
**Eye goes to** Crying close-up; 2:47.75-2:50.0 boy from behind in a doorway as men pass; 2:50.15 his head big at the bottom, brother smiling in a round window, turning see-through gold, held to the end.
**Why it works** Window is a frame and a barrier at once. The final change happens to the thing being looked at.
**Do this in Studio** Foreground head in the bottom third, bright circle above it holding the other person; tween Transparency and tint to gold, then hold 1 s.
**Prevents** Cutting away before the feeling lands.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R12.jpg`
### R12 Four districts meet at one town
place: exterior maze; time: day; mood: scale; shot: aerial; action: drift; stage: establishing; verdict: reference
`ghost @ 0:05.95-0:07.6`
**Eye goes to** Sand, ice, purple crystal and green wedges meeting at a warm centre.
**Why it works** Each area is one flat colour, so later shots are placed by colour alone.
**Do this in Studio** Give every location one ground colour and one light colour; show them together once, early.
**Prevents** Viewers not knowing where a scene is.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R21.jpg`
### R21 Side tracking walk, arm on shoulder
place: exterior street; time: day; mood: warm; shot: side tracking, full figures; action: walk, touch, conversation; stage: middle; verdict: reference
`old-souls @ 0:57.4-0:59.4`
**Eye goes to** Two figures held mid-frame, big leg swings (about 45 degrees), background sliding by.
**Why it works** Relationship shown by one arm laid across a shoulder.
**Do this in Studio** Lens moves at walking speed at 3 studs; feet in frame; rest the taller arm on top of the smaller shoulder so the end is hidden behind the neck.
**Prevents** Gliding feet and walks cropped at the waist.

PICTURE, open it first (start, middle, end): `out/asleep-first/briefs/refs/R03.jpg`
### R03 Gold tower over slum, then the baby
place: exterior city, interior home; time: night; mood: unfair, tender; shot: wide then push; action: reveal, object; stage: opening; verdict: reference
`skins @ 0:00.0-0:03.0`
**Eye goes to** 0.0 tilted skyline; 0.2-1.2 gold-topped tower above dark tenements, dark heads along the bottom edge; 1.4 cut to an orange room, mother front-on holding a baby; push to 3.0 onto a small glowing yellow key.
**Why it works** Rich above poor in one frame; cold wide to warm close makes the baby matter.
**Do this in Studio** Put the only lit tower in the top third, crowd heads as silhouettes in the bottom 10%. Hard cut to a one-hue warm room; push 1.6 s onto a small Neon object with a few sparks.
**Prevents** Opening on a world without a person, or a person without a world.

### R49 The boy with the star
place: exterior alley; time: night; mood: wonder; shot: full figure, insert, close; action: object, magic, reaction; stage: middle; verdict: approved
`Star Gap v3b @ 1:24.0-1:31.2`
**Eye goes to** Yellow star lighting his chest and chin; joy face by 1:31.2.
**Why it works** The object is the light source, so subject, colour and feeling are one thing. The arms do not hold it, yet it reads because it floats.
**Do this in Studio** Neon object plus a PointLight at chest height, set 30% darker; keep eyes visible under the fringe.
**Prevents** Night scenes with no reason to look anywhere.

# Ours, rejected or failed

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
| Whole city of smooth painted houses, toy castle, doll crowd (F Class, first city) | "Fix the whole entire city." | one house to reference quality first: real stone, wood and slate surfaces, deep shadows, real characters near the lens |
| People in a painting made by hand from simple shapes (F Class, parents' portrait) | "Look at the models on the wall. Come on now. You know that's not acceptable quality." | photograph the real cast figures in Studio and turn that into the painting |
| Window with a flat blue sky and ball bushes (F Class) | "out the window in the royal house needs to be fixed" | real trees, a garden with a middle and a far end, clouds, sun coming in |
| Mittens from stacked Studio parts (Scaredy-Cat) | "look completely terrible" | sculpted in Blender from photos: one skin, ribbed cuff, stitches (`library/props/mitten`) |
| Lion, shark and the other animals, first versions (Scaredy-Cat) | "could be a bit more detailed"; "The animal models do need a bit of help also" | compare with a detailed picture at shot size; add form first (muzzle, muscle, fins, claws), then surface |
| Train and track, first version (Scaredy-Cat) | "the train could be a bit more detailed, along with the train tracks. It just kind of stops" | rods, pipes, rivets, lamp; the track runs on past the bridge to somewhere |
| Pie slice, store model 883564043, and our first flat one (Pie) | "that cherry pie looks horrible"; "super undetailed" | `pie_slice`, `pie_whole`, built from zaiyh's two pictures |
| Pie with fat strips and loose cherry balls (Pie) | "That's not how pie should look" | food is copied from a picture, never from memory |
| Plain store dog as Biscuit (Pie) | "a highly detailed dog model instead of using the Roblox one" | `library/props/biscuit_fur`: fur, joints, a tail that moves |
| Sets of plain SmoothPlastic, everything from Blender in flat colour (Pie) | "a bunch of untextured, undetailed mess" | store models and catalog clothes with wood, brick, stone and cloth grain |
| Hair of loose blocks or balls, home-made part bodies, flat plain rooms (Asleep First rough stills) | "it looks like the hair and the bodies were built in Blender, not Roblox Studio"; the background "looks like Blocky Studio" | rough cut only; from the first clip on real R6 bodies, catalog hair and clothes, Studio materials |
| Bare block people, no hair, printed faces (Three Words) | "it doesn't look good at all" | catalog hair, shirt, trousers and drawn faces from the first test on |
| Blank clothes, flat-box town hall, plain hero suit (Monster Dad) | "the clothing on some of the characters is all just blank"; "not detailed enough" | catalog clothes on everyone; frames, stone and trim on buildings |
| Round puppet monster with huge shiny eyes (Monster Dad) | "too goofy and the model is like super undetailed" | a detailed design picture zaiyh picks first, then the model beside it |
| Rock troll, second Studio version: soft carved slabs coloured per mesh corner, hippo grin, round eyes, sausage fingers (F Class) | "The monster still doesn't look good enough in Roblox Studio." | a creature seen close needs baked colour and bump pictures, teeth and nails with their own surface, a brow over the eyes, a face that threatens, side light |
| First Studio version of the rock troll: hundreds of pebbles, fine cracks, grit (F Class; my own test, not sent) | zaiyh: "Put it against old souls to improve the prop quality". Beside it he dissolved into the cave | "more detailed" = more carved pieces, each with its own tone, clear edges and one light on it; never more grit. `rock_troll.py`, `sdf_kit.py` |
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
| Smooth grey cap with flat fringe and bun (catalog 134988931540034, Three Knocks Teacher) | "I don't like the hair on the teacher" | hair with visible strands and a shape of its own; choices shown to zaiyh in her closest shot |
| Heads too big (Back Row) | "What's wrong with the characters heads they are so big" | the approved body |
| Scared faces with pupils and dark rings; mouths too small (acting test, Candles) | "Those don't look good"; "their mouths are so small you can't even see them" | `library/faces/Strong.luau`, judged at the size of the shot |
| Boring, still faces (Back Row) | "the faces are boring" | a feeling per shot, thick mouth and brows |
| Arms out like wings, waddling walk (Class Photo) | "why does he look like he's flying when he's moving his arms?" | `library/actions/Moves.lua`; the body faces what the hand touches |
| Two people standing in an eye (Monster Dad) | "What is that? Doesn't make any sense" | the watching face, then a cut to what it sees |

## Places and props of this video
### Asleep First: the places, and why each thing is in them

No reason, no object. The middle stays free. Bright orange is only the badge. No set from an earlier video comes back as it was.

**Story props, in the order they change**
| Prop | First | Changed | Paid off |
|---|---|---|---|
| Name badge, chest-wide, orange, MAX in huge black letters, a flap that opens | on Max (s25) | torn off (s30), on the dog (s31), dropped (s35), chewed open (s39), GUS written (s73) | upside down on Gus (s74, s81), turned (s83) |
| Score wall and chalk | s12 | one more line he does not enjoy (s38) | Gus, one (s87) |
| The list, folded, a child's writing | s40 | three names crossed out (s41, s43) | MAX is all that is left (s45) |
| Sleep mask with stars | on Gus (s16) | he peeks from under it (s48) | on Max (s65) |
| Star mug of warm milk | s15 | tips when he sees the dog (s32) | Max drinks it (s64) |
| Ice | the neighbor's tub (s6) | | Gus's feet (s61) |
| Drums | s8 | s53, far off | let in through the window (s62, s63), silent at s78 |

### STREET, night and day
**Theme:** nobody here may sleep. **Big shape:** a row of two-storey houses, every window lit. Street at least 16 studs between fronts, built on past the frame.
| Object | Who put it there, and why | What it does |
|---|---|---|
| Cups on sills, deck chairs, alarm clocks on a porch rail | people staying awake | steam; the clocks jump with the drums |
| Metal tub of ice, slippers beside it | the neighbor | he sits in it; melted in the morning |
| Drum kit and a lawn lamp | his wife | shakes the street; she is asleep on it at s79 |
| Mailbox near the lens | our house | the same thing passes the lens at s1, s53 and s79 |

### LIVING, STAIRS and HALL (one house, joined)
**Theme:** two boys alone at night. **Big shape:** a black chalk wall that climbs beside the stairs.
| Object | Who put it there, and why | What it does |
|---|---|---|
| One tall white lamp | to stay awake by | swings at the shout (s35) |
| Blanket fort, cereal bowls | Max's post for the night | he knocks it down (s34) |
| Dog bed | the dog | where it chews the badge |
| Stair rail | the house | shadow bars on Gus (s48) |
| Coat hooks, Mom's bag and keys | she leaves and comes home here | the bag is on her chair at s88 |
| Wall clock | the family | seven o'clock, sun still up |

### BEDROOM (night, memory, morning)
**Theme:** the one soft place. **Big shape:** the window between two beds.
| Object | Who put it there, and why | What it does |
|---|---|---|
| Two beds, Gus's soft, Max's hardly used | each boy | who sleeps first changes beds' meaning |
| Wall of photos | Mom, so Gus can learn the faces | frames turned to the wall one by one (s19, s54) |
| Gold bedside lamp | Gus | goes down as Max falls asleep |
| Comics and a torch on Max's side | he reads to stay awake | fly when the window opens |

### KITCHEN (night, morning)
**Theme:** milk alone at night, breakfast with a stranger. **Big shape:** the stove under one light.
| Object | Who put it there, and why | What it does |
|---|---|---|
| Milk pan, star mug | Gus | steam |
| Pancake pan, two plates, Mom's bag and coat on a chair | Mom, straight from work | says who she is before the joke |

### Small places for a few shots
| Set | Shots | Big shape and light |
|---|---|---|
| OTHER sofa | s2 | a telly's mint light on one sofa |
| OTHER breakfast | s4 s5 | yellow daylight, a small table |
| BATH | s26 | a white tub of foam, ducks, hard light |
| SCHOOL hall | s27 s28 s29 | long corridor, sun in stripes |
| LOST porch, gate, dark | s21 s22 s42 | one rose hue each |
| DREAM | s66 | a violet field of sheep to the horizon |

### Scenery places (zaiyh, 2027-01-01): beautiful on purpose, each with a far view
| Set | Shots | Big shape and light |
|---|---|---|
| HILL night | s10 s53 s58 | a grassy hilltop with one old tree, a big moon, the whole lit town below |
| SQUARE sunset | s17 | the town clock against a pink sky, a fountain, children playing |
| LAKE day | s30 | a wooden bridge, red autumn trees, sun glitter on the water |
| DREAM clouds | s67 | his bed over a sea of violet clouds (after the sheep of s66) |

## Look of this video
### Asleep First: the look (stage 2, on paper, 2027-01-01)

**Look statement:** a whole town wide awake at three in the morning, violet sky and hard mint-white windows, and one small bed that is the only soft, warm place in it.
Why it suits the story: awake is cold and loud, sleep is warm and costs you somebody.

**Accent rule:** bright orange belongs to the name badge and nothing else. No orange lamps, flames, cones or shirts. (Scaredy-Cat had red, Three Knocks yellow.)
**Not like the last video:** Three Knocks was navy rain, peach lamp, one dark street. Here the night is violet and dry and every window in the street is lit.

### Colour strip
| Beat | Main | Support | Accent |
|---|---|---|---|
| The town that will not sleep | violet night | mint-white windows | none |
| The score, milk and mask | mint-lit living room | black chalk wall | none; Gus's corner is soft gold |
| The ones he lost | one rose hue only (memory) | pale cream | none |
| School | clear cool daylight | pale blue lockers | orange badge, far too big |
| The dog, the shout | mint living room, harder shadows | dark hall | orange badge on the dog |
| The list | room nearly dark | one white lamp on the paper | orange badge, chewed |
| The race | gold bedroom invaded by violet and mint from the open window | steam, ice, drum flashes | orange badge turned over |
| "Night, loser" | gold, going down to one lamp | violet | orange badge on Gus |
| Morning | pale pink and cream sun | sky blue | orange badge, upside down |
| The lady | warm cream kitchen | white steam | none: she has no badge |

### Three signature images
1. **Frame 0:** a street at night with every window blazing and somebody staring out of each one, and a man on the lawn sitting in a tub of ice.
2. **The turn:** an orange badge chewed open on dark boards, a list in a child's writing, three names crossed out, MAX left.
3. **The ending:** two brothers in a kitchen doorway, small, and a woman at the stove smiling at two boys who have no idea who she is.

### The one thing the pictures must do
**The viewer has to know the lady is Mom before the boys do not.** Same hair, same blue nurse clothes and the same face in all three: leaving for work at 9 s, "ma'am" at 21 s, the kitchen at the end. If that is missed, the last line is lost.

### Sets
| Set | Who, and what they left | Light | Landmark |
|---|---|---|---|
| STREET | people who may not sleep: coffee cups on every sill, deck chairs on lawns, alarm clocks on a porch rail | every window mint white | the neighbor's lawn: tub of ice, drum kit |
| LIVING | two boys alone at night: blanket fort, cereal bowls, dog bed | one tall white lamp | the chalk wall with the score, running up beside the stairs |
| BEDROOM, upstairs | two beds: Gus's made and soft, Max's never slept in first, comics, torch | gold bedside lamp; the window gives violet and mint | the window to the drums |
| BATH | bath toys, foam to the chin, he sits in it fully dressed | white tile | the badge |
| SCHOOL hall | children who yawn: lockers, a yawning class poster, mop and bucket | daylight from the side | the janitor |
| KITCHEN, morning | Mom home from work: bag and coat on the chair, pan, two plates | low pink sun | the stove |
| LOST (small, one hue) | Grandma's porch; the best friend's gate; the front door with Mom | rose only | the person, left standing |
Before building: search `library/` and the scene-match pages first; no set from an earlier video comes back as it was.

### Cast
| Who | Silhouette | Colour | Odd feature |
|---|---|---|---|
| Max, tells it | the tall one, spiky hair, hoodie | slate blue | an orange badge as big as his chest |
| Gus | half his size, round curly hair, pyjamas with feet | cream with stars | sleep mask pushed up on his forehead |
| Mom | long ponytail, nurse clothes | clear blue | the watch pinned on her front |
| The dog | low, shaggy | grey-brown | wears the badge; `biscuit_fur`, other coat |
| Neighbor | big, bath robe, bare feet | dusty pink | sits in a tub of ice |
| His wife | tiny behind a huge drum kit, curlers | mint | never stops |
| Grandma, best friend, janitor | one prop each: knitting, football, mop | rose; janitor grey | |
Everyone in the street has tired eyes and a different way of staying awake.

### Hard list
| Hard | Staging that shows it | Reference |
|---|---|---|
| Writing with chalk, crossing out MAX | insert: the hand and the chalk or pen, the mark grows behind the tip | own: our drawing entry R54 is a rejected one |
| The dog chews the badge open | dog side on and close to the lens, badge in the teeth, head shakes, paper slides out | own: no dog entry |
| Gus hears of the badge | close, then pull back to both with the dog between them | R27 |
| Bare feet into ice | insert from the side of the bucket, then a cut to his face | own: none fits |
| Pinning the badge on Gus | over Max's shoulder; his hands flat on the badge, Gus's face clear above | R30 |
| Holding back sleep, falling asleep | head drops in three steps, catches itself; eyes change, not only the head | R19 |
| The brothers in the last shot | both seen from the front in the doorway first, then past them to her | R06, R40 |
First hard sample: the badge onto Gus with "Night, loser". It carries the story.

**Mouths move only on spoken lines:** Max "Night, loser", the shout, "In case I forget you", "Stay awake", "It's upside down", "Who's that?"; Gus "Put it back on", "Go and win", "Who?", "Night, loser", the last line. None on narration.

## Commands
- Check only: `.venv\Scripts\python.exe scripts/roblox/record.py projects/asleep-first/studio/Shots.lua out/asleep-first/<name> --from A --to B --check-only`
- Record: the same without `--check-only`. No other command records a clip.
- Studio: set STUDIO_ID and REC_STUDIO to the open place's id (list_roblox_studios) and REC_POLISH=0. One chat uses Studio at a time.

## Report back to the main chat
What is made (file paths), what was looked at full size, every check's result with numbers, what is wrong or unchecked, what was changed from a card and why. Send nothing to zaiyh: the main chat does. Commit only your own files, by path.
