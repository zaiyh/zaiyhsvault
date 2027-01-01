# Sets, backgrounds, lighting and props in Roblox story Shorts: a frame teardown

**Status: finished.** All 26 videos have frame notes and pixel counts. No still is stored in this repo.

Seen on 1 January 2027. 26 videos, 22 channels, about 290 frames looked at in 52 captures (5 of the 52 came back grey or covered and were wasted).
Techniques only. Nothing here is a design to copy.

How to read this file:
- **[seen]** = I saw it in a still frame at that time. **[by eye]** = my estimate from a still, give or take 10 points. **[measured]** = counted from pixels by a script (see "Lighting").
- A time like `44s` is where the frame was taken. Video codes V1 to V26 are listed in the first section.
- I saw stills, not motion, and heard no sound. "Moves" is only claimed where a still shows it (things in mid-air, blur, particles) or where two frames differ.
- **Name fix carried over from earlier notes:** "Old Souls" is a video by the channel Gneef, not a channel. It is V1 here and is the quality bar.

## Which videos were looked at, and what is in each one, shot by shot?

### Takeaway
The 26 videos fall into four clear levels of set effort: fully built and lit worlds (Gneef, OddlyBlox, PurpleHat, FinnVerse, Sonic Rants, Spok, Blocko), clean simple builds (R6Rants, GBloxzs, TeamDeam, Blocky Tears, In This Town, Jimmy Stories, Lurk Story, NullVille, Xenost), borrowed or stock places (Tyler, Michael Roblox, Baseplate, Roblox Untold) and no set at all (Zoomie Rants). The best ones change place about every 10 seconds, or show one place from a new angle every 2 to 6 seconds.

### Cited Findings

#### The searches (19, all on YouTube with the "under 4 minutes" filter)
roblox sad story animation · roblox horror story animation shorts · roblox school bully story animation shorts · roblox rich vs poor story animation shorts · in this town roblox story · roblox medieval kingdom story animation · roblox story night city animation sad shorts · roblox hospital story animation shorts · roblox forest camping story animation shorts · roblox classroom teacher story animation shorts · roblox story shop store worker animation shorts · roblox family dinner kitchen story animation shorts · in this world roblox story animation · roblox rant story animation shorts · roblox brookhaven sad story shorts · roblox ai story animation shorts · roblox story bedroom at night monster under bed animation · roblox story giant animation in this town · roblox story space astronaut animation shorts.
Eleven videos came from these searches (V10 to V19, V21, V22, V25). The rest came from names already in `lab/research/`.

#### The videos

| Code | Channel | Video | Length | Kind of story | Main kinds of set | Set effort |
|---|---|---|---|---|---|---|
| V1 | Gneef | [Old Souls](https://www.youtube.com/watch?v=c6WMDv-vQ2c) | 172s | sad, space | nursery, kitchen, bedroom, lab, street, deck, space, ship rooms | built and lit |
| V2 | Gneef | [Arms & Legs](https://www.youtube.com/watch?v=fJe4GZR7vIU) | 152s | dark fable | timber bedroom, pink bedroom, village | built and lit |
| V3 | Gneef | [1,000,000 Steps](https://www.youtube.com/watch?v=gHBRuoHok6s) | 112s | "in this town" | one suburb, outdoors only | built, plain daylight |
| V4 | Xenost | [My brother CAN'T feel pain!](https://www.youtube.com/watch?v=OZva-6vx4jk) | 42s | family comedy | sandbox, bedroom, gym, street, lab, void | simple, flat light |
| V5 | Blocko | [Slowpoke](https://www.youtube.com/watch?v=iFfrPSpYHaY) | 135s | "in this town" | one sunny town | built and lit |
| V6 | PurpleHat | [The Pit Always Keeps One](https://www.youtube.com/watch?v=i_owIamTSEc) | 136s | horror-sad | city park, pit, gold pit | built and lit |
| V7 | R6Rants | [The Granter](https://www.youtube.com/watch?v=afV4GJC0Nig) | 150s | monster fable | box fort, bedroom, classroom, night street, void | clean simple |
| V8 | In This Town | [You Forget Everything When You Turn 12](https://www.youtube.com/watch?v=3eL4UWdLGd8) | 49s | "in this town" | kitchen, yard, night street, living room | simple blocks |
| V9 | OddlyBlox | [The GIANT Only Moves in the DARK](https://www.youtube.com/watch?v=HwSX4fLgFJQ) | 144s | giant, horror | coast village, bedroom, beach, lamp room | built and lit |
| V10 | Lurk Story | [He just wanted to surprise him](https://www.youtube.com/watch?v=5fMDXGDrLwY) | 58s | sad, speech bubbles, square picture | one dining room | clean, well lit |
| V11 | Tyler | [Evil TEACHER Made Kids Fight With SWORDS](https://www.youtube.com/watch?v=gPImLgszB1A) | 22s | school, "true story" | one classroom | stock-looking |
| V12 | FinnVerse | [I became a Knight for the Girl I Could Never Marry](https://www.youtube.com/watch?v=2eaSZSEsZlI) | 145s | medieval romance | cathedral, meadow, arena, castle | built and lit |
| V13 | Jimmy Stories | [The Boy Behind The Hospital Curtain](https://www.youtube.com/watch?v=qmB6lJ2f2WA) | 58s | horror | hospital front, one ward | clean simple |
| V14 | dex animations | [A Karen Got Me Fired, So I Bought the Store](https://www.youtube.com/watch?v=dr3M9PE7J20) | 50s | shop revenge | one supermarket | barely seen |
| V15 | Michael Roblox | [Rich family vs poor family?](https://www.youtube.com/watch?v=cYpSbdI1l90) | 59s | rich vs poor | hospital room, bedroom, street | ready-made game map |
| V16 | Sonic Rants | [My Dad Taught My Bully How To Punch](https://www.youtube.com/watch?v=A6D40dM1Tdw) | 148s | school bully, sad | one boxing gym, a hall | built and lit |
| V17 | Baseplate | [This Astronaut Was Stuck In Space](https://www.youtube.com/watch?v=-ykNs0x1Wos) | 35s | history joke | grey baseplate, capsule | baseplate on purpose |
| V18 | NullVille | [In This City.. You Get One Last Dream..](https://www.youtube.com/watch?v=zLOKnnvgMsU) | 60s | city, night | neon city, dream lab | clean simple, neon |
| V19 | Blocky Tears | [he only asked for a cake](https://www.youtube.com/watch?v=uDalX89vEDw) | 56s | sad, speech bubbles | cell, birthday room, corridor, desk, doorway | clean simple |
| V20 | GBloxzs | [I Got The Worst Rank In The World](https://www.youtube.com/watch?v=vYmRHtYpob4) | 139s | rank fable | school hall, waiting room, street | clean simple |
| V21 | Tyler | [2 Sisters SURVIVED 2 Nights ALONE In The Forest](https://www.youtube.com/watch?v=70X4WEPmovo) | 23s | "true story" | one forest | ready-made-looking map |
| V22 | Roblox Untold | [There Was a Photo in My Gallery I Never Took](https://www.youtube.com/watch?v=w6Mr8fKi1Kw) | 12s | horror | one bare bedroom | weakest built set |
| V23 | Spok Stories | [The Deep](https://www.youtube.com/watch?v=_eCcfd01_64) | 142s | sea fable | deck, sea town, deep water, cave | built and lit |
| V24 | TeamDeam | [If Your Initials Are BACKWARDS](https://www.youtube.com/watch?v=cJKQBPLPg4M) | 173s | "in this town" romance | snowy town, bedrooms | clean simple |
| V25 | Zoomie Rants | [He ate people's eye](https://www.youtube.com/watch?v=gfcjeasW4Ds) | 35s | "rant" | none | no set: game footage plus still pictures |
| V26 | Xenost | [Someone SCARY moved in next door!](https://www.youtube.com/watch?v=dzW-8UfdR2g) | 68s | family comedy | house, living room, street, yard | clean simple |

#### Shot inventory (every frame I looked at)
Props are counted as separate things a viewer can name. "fg" = close to the lens at the frame edge.

**V1 Gneef, Old Souls** (31 frames) — [video](https://www.youtube.com/watch?v=c6WMDv-vQ2c)
- 1s, 5s nursery: 6 cribs in two rows, empty aisle in the middle, a heart monitor on a stand at the end of the aisle, name cards and wheels on the cribs; dark green back wall with soft glowing balls out of focus. Cribs are cut by the bottom edge. Plain about 55% [by eye].
- 10s hospital from outside at night: navy wall, white lit windows, red cross, name sign, dark trees at the bottom, a yellow streak crossing the sky.
- 14s boy at a table under one framed picture, whole frame one warm brown.
- 18s birthday kitchen: hanging lamp with a glowing bulb, "18TH" flags, framed picture, fancy wall clock, cake with "18" as big as a third of the table, cup, table, two chairs, a chair back cut by the frame corner. About 8 props. Whole frame yellow, with yellow light streaks.
- 22s bedroom: shelf with 4 model rockets and coloured books, small lights under the shelf, rocket poster with words, night window, bed, a box on his lap. About 10 props, all at the top and edges; he is in the middle.
- 26s rocket and tower in brown haze, smoke at the base. 30s workshop: sparks flying from a big tube.
- 35s seat inside a ship: stars outside, red floor.
- 40s homecoming: banner letters fill the top third and are cut by the frame, paper strips falling, about 12 heads of a crowd fill the bottom 30%.
- 44s training lab: a two-ring spinning frame about three times his height with him seated inside, yellow-black round platform, a watcher's back in the corner, screens with words, windows showing pines.
- 52s, 56s night street: a man holds a wooden sign on a pole; the sign fills the top 40%; hand-painted words in two colours; dark pines, fence, road.
- 60s day street, two walking; grey paving, trees, towers.
- 64s, 69s night deck from above: telescope on legs at the edge, rug, plant, string of lights on the rail, he holds a small device with a screen. Orange pool of light on the deck, purple-blue at the edges.
- 74s to 95s space: black with stars, one huge striped planet, a suit with a name tag and coloured chest buttons, a rail, a line.
- 103s gate pillar, fence, trees by day.
- 108s, 112s, 120s den: window showing a night city made of small yellow squares, row of bulbs, curtain, plank floor, rug corner; flag and dark frame on the wall, desk. 112s is washed brown (a memory).
- 130s, 168s a yellow-black striped door frame he steps through; a second man and a window to trees behind; two glowing lights on a blue-grey wall; metal tread floor.
- 137s, 141s round hatch in a red room; a suited figure beyond.
- 146s plan room: three navy posters with white line drawings and words, a big plan on the desk, two pencils, a cup; a man puts his hand on the plan. Bare wall about 40%.
- 154s he turns a red wheel valve with a yellow label on a pipe; tread floor fills half the frame.
- 160s gauge room: 4 dials, 6 pipe ends, the striped door, pink light.

**V2 Gneef, Arms & Legs** (17 frames) — [video](https://www.youtube.com/watch?v=fJe4GZR7vIU)
- 1.5s straight down: teal rug with a gold diamond border on plank floor, two cots. 3 props.
- 9s he sits on a wooden rail holding a yellow ball the size of his head; timber houses, grass, sky with clouds; the rail fills the bottom-left.
- 17.5s close on a woman: dark teal wall and one beam only.
- 25s a "MISSING" poster with a drawn face on a notice board fills half the frame; fence, turquoise canal, green hill, village behind.
- 33.6s pink bedroom: knitted bed cover, pillows, wall art (circle and zigzags), string lights, column, mug on a shelf, round clock behind his head. Pink rug with gold border is the bottom 35%.
- 49.6s a wooden doll the size of a child, bead bracelet; about 15 broken planks on the ground; tall grass, bamboo, sky.
- 58s straight down on a bed: boy asleep, the doll beside him, lamp glow in the corner.
- 65.6s loose legs in the frame. 97.7s close-up of a red scab on a leg.
- 113.7s, 129.7s timber bedroom: dark posts on cream wall panels, the same circle-and-zigzag wall art in teal, a bright lamp streak, shelf.
- 145.7s two people; the doll lies in the bottom-left corner; teal curtains, window.

**V3 Gneef, 1,000,000 Steps** (14 frames) — [video](https://www.youtube.com/watch?v=gHBRuoHok6s)
- Every person wears a dark screen on the chest with bright digits (999,784 at 1s, 581,316 at 6s, 268,450 at 13s, 300 at 36.7s, 48 at 72s).
- 1s street: three walkers, power lines overhead, street lamp. 6s low angle, a wooden tower and wire, one small far person.
- 13s grandma on a pole above roofs. 24.8s half-timber house, a dog, grass tufts, boulder.
- 36.7s boy sits in a cracked orange seat; blue house, white car, fence, pines.
- 48.5s a pram with thin curved handle and four spoked wheels on grass with fallen leaves. 96s, 100s the pram tips over a rock edge by water.
- 60s two women on a park path. 72s he runs, benches on the hill. 107.8s a postman upside down with a parcel.

**V4 Xenost, My brother CAN'T feel pain!** (14 frames) — [video](https://www.youtube.com/watch?v=OZva-6vx4jk)
- 0.4s indoor sandbox: 2 sandcastles, a blue bucket cut by the frame edge, cream wall with one frame, chair. Plain about 65%.
- 4.9s bedroom: bed, table, a white first-aid bag on the floor in the middle. 9.3s gym from below, ring ropes.
- 13.8s boy holds a bat over his head; 4 red punch bags along a white wall; two heads cut by the bottom edge.
- 18.2s a bike and a thrown boy from above on white floor. 22.7s grass and a "GYM" sign.
- 27.1s two scientists hold a tray with a red button; ready-looking town behind.
- 31.6s black star void, arms crossed. 36s red plank wall, door with panes, shelf, shiny floor; plain about 70%. 40.5s white lab.

**V5 Blocko, Slowpoke** (14 frames) — [video](https://www.youtube.com/watch?v=iFfrPSpYHaY)
- Every person wears a round dial on the belt: green "5" (1s, 129s), yellow "7" (86.8s), red (101s), and a broken one crusted with about 20 rusty chunks (29.8s).
- 1s house front, blue door, leaves blowing, dust puffs.
- 15.6s school door: red banner with words, balloons at its corners, 5 sheets of paper in mid-air, black doorway behind the boy.
- 44s girl on skates with a dog on a red lead. 58s shop fronts, a speed sign showing "20" at the right edge; empty road about 45%.
- 72.5s high view down the main street: road is half the frame with a dashed yellow line, striped shop awnings repeat, about 8 runners far off.
- 101s painted circle on the road. 115s canal: water 30%, wooden stairs, a tall glowing sign.

**V6 PurpleHat, The Pit Always Keeps One** (14 frames) — [video](https://www.youtube.com/watch?v=i_owIamTSEc)
- 1.4s hero close with a number plate "16" on the chest; glass towers blurred behind.
- 15.8s playground: two pits ringed with orange tube and a white dashed painted circle, towers with coloured roofs, slide, about 9 children, birches. Teal ground about 40%.
- 30s woman, white balloons, blurred crowd. 44.5s orange paper path on the ground, flags overhead.
- 58.9s hero holds a lit lighter at chest height and a sheet of paper in the other hand; the flame lights the face; the background is plain dark blur.
- 73s a wall of carved names crossed out with orange lines.
- 87.7s inside the pit: blue steel walls, one orange pipe, black bags piled at the bottom edge.
- 102s the names wall with tally marks, about 25 paper scraps on a shiny blue floor, two black bags.
- 116.5s gold, white and blue balloons and flags. 130.9s a hill of gold coins, curved gold rails, about 100 people far off.

**V7 R6Rants, The Granter** (14 frames) — [video](https://www.youtube.com/watch?v=afV4GJC0Nig)
- 1.5s a tall thin monster against plain blue sky (about 80% of the frame). 17s its head close; banknotes floating.
- 33s a cardboard fort: a hand-written sign taped on, two cardboard door flaps opening, two cushions, a round rug.
- 49s a bedroom seen through white window bars, with a flower box of 4 bushes at the bottom; inside: bed, bookshelf, frame, lamp, chair.
- 65s bedroom: striped wallpaper, a newspaper poster with a headline, desk and lamp, a bin with 5 or 6 paper balls on the floor, a rug of rings, the bed corner near the lens.
- 80.9s classroom: chalkboard with a written list and a drawn grin, checker floor, desk.
- 96.7s a red door and brass knob, a hand reaching. 112.6s night house with a lit doorway and family inside, a dust cloud.
- 128.5s the monster from behind, three heads near the lens. 144s black void, the monster screaming.

**V8 In This Town, You Forget Everything When You Turn 12** (14 frames) — [video](https://www.youtube.com/watch?v=3eL4UWdLGd8)
- 0.5s a cake (two cylinders and 12 stick candles) fills the bottom half; a fridge made of one box with two squares; green-lit room. 4 props, plain about 60%.
- 5.7s a string of flags overhead. 10.8s toy chest, yellow poster on a blue wall.
- 16s night: two "lantern men", a house with 4 lit windows in yellow and teal, a path (35%), a fence, toy balls on the ground.
- 21s a wooden bell frame against a big moon. 31.5s a dog made of orange boxes with one ear block.
- 36.7s, 41.9s living room: plank ceiling (25%), blue walls, stair rail, a crate; at 41.9s grandma has appeared behind the crate.

**V9 OddlyBlox, The GIANT Only Moves in the DARK** (14 frames) — [video](https://www.youtube.com/watch?v=HwSX4fLgFJQ)
- 1.4s boy in a red coat holds an ice cream; giant and striped lighthouse behind; he is warm, the world is blue.
- 16.6s wide: lighthouse, stone village, cobbled road, leaning lamp, hills, sea.
- 31.7s bedroom: blue wall with about 12 white sailboats in a grid, flags, bed with round knobs, patchwork quilt of about 20 squares in 6 colours.
- 46.9s cobbles, wire fence, stone stairs up the middle, 7 or more pastel houses, washing on a line between houses.
- 62s beach wide: boy small at the bottom, giant far off about twenty times his height. 77s the lighthouse beam as a cone of light on the giant.
- 92s, 137.8s lamp room: a wall of window panes showing night sky (60% of frame), a lever with a red ball (dad holds it at 92s, the boy pulls it at 137.8s), two white mugs on the table near the lens, a frame at the left edge.
- 107.5s the giant's eye fills the window panes. 122.6s giant in the sea, a tiny lighthouse and a boat light.

**V10 Lurk Story, He just wanted to surprise him** (13 frames) — [video](https://www.youtube.com/watch?v=5fMDXGDrLwY)
- One dining room from about 6 angles. 0.6s table: two-tier cake with 5 strawberries and a lit candle, 2 plates, a glass, a teal gift with gold bow (7 props); window blinds, a dark balloon, red curtains.
- 6.7s close-up of rain on a window pane.
- 18.8s cream panelled lower wall, olive wallpaper above, 2 or 3 frames, three balloons, chair; warm light on the baby's edge.
- 31s a man with a gun, bookshelf, a candle near the lens. 37s a table lamp on a dresser.
- 43s to 55s the whole picture turns cold blue-grey; a child's drawing; about 10 bits scattered on the floor.

**V11 Tyler, Evil TEACHER Made Kids Fight With SWORDS** (10 frames) — [video](https://www.youtube.com/watch?v=gPImLgszB1A)
- One white classroom, 10 angles in 22 seconds. White walls about 70 to 75% of most frames, a blue glowing strip where wall meets ceiling, marble-look floor, desks, a window with sky.
- 0.4s a girl holds a sword one and a half times her height. 5.1s desks pushed into a ring. 7.5s whiteboard shows "02:00"; 21.5s it shows "00:00". 9.8s a boy holds a phone.

**V12 FinnVerse, I became a Knight for the Girl I Could Never Marry** (14 frames) — [video](https://www.youtube.com/watch?v=2eaSZSEsZlI)
- 1.5s cathedral: 3 coloured-glass windows, a white flower arch, red carpet steps up the middle, knights on both sides, flowers in the bottom corner, petals in the air.
- 16.8s meadow: separate grass blades and small flowers, a castle of many blue pointed towers, a boy with a wooden sword, a girl holding a bouquet the size of her head between them. 32s she holds a basket of bread.
- 47.5s arena: sand floor 35%, stands with 100 or more people, royal box, 8 crest banners, dust at the fighters' feet.
- 62s to 139s six of ten frames are faces with the set blurred behind; 93.6s the bride's bouquet sits in the bottom-left corner.

**V13 Jimmy Stories, The Boy Behind The Hospital Curtain** (14 frames) — [video](https://www.youtube.com/watch?v=qmB6lJ2f2WA)
- 0.6s tilted brick front: about 14 windows, 3 lit yellow, 1 showing the ward inside, a name band.
- 6.7s a pale hand comes through an olive curtain beside his head; cream wall, teal stripe at waist height, white trim, night window.
- 18.9s a nurse with no face. 31s the hand lifts his wrist; drip bag, bed rails.
- 43s morning: checker floor with sun patches, ceiling grid with light panels, curtains on rails, a board with 8 coloured papers, clock, wheelchair, cart.
- 49s an eye in the gap between two curtains (curtain is 90% of the frame). 55.5s a corridor of curtains with 6 arms reaching out, moonlight on the floor, city lights in the end window.

**V14 dex animations, A Karen Got Me Fired, So I Bought the Store** (10 frames) — [video](https://www.youtube.com/watch?v=dr3M9PE7J20)
- All ten frames are close or medium shots. The shop shows only as green window frames, a red EXIT sign, a ceiling grid with light strips and blurred shelf signs.
- 0.5s, 32s apron tag reads "CASHIER"; 37s, 47.8s it reads "OWNER". 5.8s, 26.8s, 47.8s a coupon with large words, as wide as his chest, held up to the lens. 11s a phone with a photo held near the lens. 42.5s an orange cart with pink boxes at the bottom edge. 47.8s the picture turns pale teal.

**V15 Michael Roblox, Rich family vs poor family?** (10 frames) — [video](https://www.youtube.com/watch?v=cYpSbdI1l90)
- 0.6s, 6.8s straight down on grey hospital beds on pale carpet (carpet about 60%). 13s to 25s a white bedroom. 31s to 56s a pastel street with palms and paving. No prop is handled. Crown and gown against plain brown clothes carry the story. One speech bubble at 44s.

**V16 Sonic Rants, My Dad Taught My Bully How To Punch** (14 frames) — [video](https://www.youtube.com/watch?v=A6D40dM1Tdw)
- 1.5s boxing gloves the size of his head in both bottom corners, a small hanging bag far left, a six-pane window; top third of the frame is black.
- 32.7s black and white: dad fits gloves on a small boy. 48s a ribbed heavy bag at the left edge, a bare bulb at the top, a red rope.
- 64s tilted look up at a hanging hall sign and one tube light on a grey wall that is 80% of the frame.
- 79.6s two evenly spaced blue night windows on a brick wall, a dark band above, the white ring floor as the bright patch.
- 95s a bruise on the face. 126.5s black and white: about 10 blind slats, two bent open around the eyes.

**V17 Baseplate, This Astronaut Was Stuck In Space** (10 frames) — [video](https://www.youtube.com/watch?v=-ykNs0x1Wos)
- 4s a blank white figure on the grey starter floor: sky 55%, floor 45%. 11.5s the only prop is a wooden sign on a post reading "15", under a red sunset sky. 33.8s he sits on the floor holding a red flag.
- 0.4s, 18.9s, 22.6s, 26.4s capsule: every wall is the same metal tread surface; a window shows a picture of Earth.

**V18 NullVille, In This City.. You Get One Last Dream..** (10 frames) — [video](https://www.youtube.com/watch?v=zLOKnnvgMsU)
- 0.6s two see-through teal statues on stands, candles on the ground, towers with glowing lines, moon. 6.9s people break into flying squares.
- 26s a chair in a lab; wall screens with a brain, bars and a wave, all teal. 32s a glowing table of cubes with hands on it. 38.7s a woman holds a device with buttons. 51s a dome window with Earth.

**V19 Blocky Tears, he only asked for a cake** (14 frames) — [video](https://www.youtube.com/watch?v=uDalX89vEDw)
- 0.6s cell: grey block wall 55%, bars, a small barred window with blue light, a child's photo taped to the wall, a striped bench; the prisoner is orange.
- 12.4s memory room: warm yellow wall, "HAPPY BIRTHDAY" letters, 4 balloons, one-leg table, cake and candle, 2 chairs. 24s the same room with dad's chair empty.
- 30s the same framing as 0.6s, with the cake now on a small table in the cell.
- 36s corridor: 2 light panels, a clock at the end, a green stripe along the walls; plain 75%.
- 41.9s a red dial phone close on a desk, a door, the clock. 47.8s the guard holds the receiver.
- 53.8s the guard hands the girl a plate with a cake slice at chest height at her red door; a glowing porch lamp.

**V20 GBloxzs, I Got The Worst Rank In The World** (14 frames) — [video](https://www.youtube.com/watch?v=vYmRHtYpob4)
- Everyone wears a square letter badge on the chest (red-bordered "Z" at 60s and 89s, blue "B" at 16s, gold "VIP" at 30.8s).
- 1.4s party hat, a slice of cake in his raised hand, benches with 3 adults.
- 16s waiting room: cream walls, teal stripe, 2 pale blue panels, 2 ceiling lights, two-tone floor tiles; a red carpet and red sofa far off; a bench of children along the bottom edge. Plain about 75%.
- 45.5s a "RANK-O-MATIC" booth one and a half times his height: teal box, orange sign, a row of about 10 bulbs, a screen showing "S". 133.6s the screen shows "READY"; a raccoon on a crate; 5 bubbles.
- 74.9s a giant purple monster. 104s a wall of small white cubes with a person-shaped hole and cubes flying off.

**V21 Tyler, 2 Sisters SURVIVED 2 Nights ALONE In The Forest** (10 frames) — [video](https://www.youtube.com/watch?v=70X4WEPmovo)
- One forest under five different lights in 22 seconds: green day (0.5s), pink haze with sun behind the trees (5.2s), rain (7.5s), night (14.6s), day (19.3s).
- 9.9s they hold a yellow cover over themselves, the only strong colour. 12s one eats a carrot. 19.3s a firefighter follows footprints on a dirt path. 21.7s a real photograph.

**V22 Roblox Untold, There Was a Photo in My Gallery I Never Took** (5 frames) — [video](https://www.youtube.com/watch?v=w6Mr8fKi1Kw)
- One bare yellow-green room and one bed (brown headboard, blue pillow, red blanket). Wall about 50% of the frame with nothing on it.

**V23 Spok Stories, The Deep** (10 frames) — [video](https://www.youtube.com/watch?v=_eCcfd01_64)
- The boy hugs a white egg to his chest in 1.4s, 16s, 61s and 76.5s; at 106.5s the egg glows yellow on the sea floor.
- 1.4s deck: barrel, net, round window, a cake with candles on the floor at the bottom centre.
- 16s diving through pink, green and teal rings. 31s deep water: a tiny diver, one glowing ball, rock shapes, 85% near black.
- 46s sea floor: sand, one orange starfish, a post; plain 75%. 61s sea town: white dome house, a board of coloured rank bars, officials at a desk, swimmers' heads along the bottom, patterned water 45%.
- 76.5s cave with blue crystals at both edges. 91.5s black-blue with one glow and a few specks, 90% plain.

**V24 TeamDeam, If Your Initials Are BACKWARDS** (10 frames) — [video](https://www.youtube.com/watch?v=cJKQBPLPg4M)
- Initials are printed on every shirt ("B.C.", "C.B." at 1.7s, "X.Q." at 20s, "T.R." at 74.8s) and names float over heads.
- 1.7s a clock tower with a blue pointed roof behind the couple, snow, a string of lights. 20s blue house with white frames and shutters, a red mug on the sill.
- 38s he pushes a big green box with yellow ribbon toward the lens; striped rug; striped wallpaper.
- 74.8s a man in front of a wall of about 14 suitcases in six colours.
- 93s room: striped wallpaper, lamp, cactus, wood floor. 129.6s blue curtains fill the frame.
- 147.9s main street looking straight to the clock tower; lights strung in zigzag overhead; shops both sides; two green suitcases beside the two people; the road is empty.

**V25 Zoomie Rants, He ate people's eye** (10 frames) — [video](https://www.youtube.com/watch?v=gfcjeasW4Ds)
- Every frame is game footage of brown studded blocks over bright green, with a still drawn picture in a box in the middle and a line of text. No set, no characters acting, no props.

**V26 Xenost, Someone SCARY moved in next door!** (10 frames) — [video](https://www.youtube.com/watch?v=dzW-8UfdR2g)
- 0.7s a boy seen from outside through an open window; inside: blue wall, clock, 3 small frames.
- 7.8s, 14.9s, 29s, 43.5s a red rubber stamp as big as a chest, held overhead by the neighbour and later by grandma.
- 22s green armchair, a shelf of 5 coloured things, table with a tray. 29s he holds a "MATH TEST" sheet; a box marked "OCTOBER" with cobwebs and dust.
- 50.6s, 57.8s two people sit against a dark green wall; at 57.8s a list headed "LAST ONE" is held to the lens. 64.9s two heads peek over a wooden fence from above.

### Inferences
- Pace of places: V1 shows about 17 places in 172 seconds, one new place roughly every 10 seconds. One-room videos (V10, V11, V16) replace new places with new angles: V11 shows 10 angles in 22 seconds.
- High views do not need a built set (V15 about 33M, V17 about 8.6M, both as listed on YouTube search pages), so set quality is a choice about the kind of channel, not a condition for views.

### Gaps
- Frames were sampled about every 5 to 17 seconds, so shots between samples were not seen. Counts of places are minimums.
- No sound was heard and no motion was watched.
- V22: only the first 5 of 10 sampled frames were viewed. A 10-second Brookhaven clip (GB8imyKDc1k) was loaded but not viewed, because it is not a narrated story.
- After about 37 video loads YouTube answered "This content isn't available, try again later" for every video. I did not try to get round it. It cleared by itself after a 27-minute pause, and the remaining pixel counts were then taken slowly. No more frames were looked at after the pause.
- View counts were not the aim here; those quoted come from YouTube's own pages on the day or from earlier notes in `lab/research/`.

## Backgrounds: what is behind the characters, and how do plain backgrounds still read as detailed?

### Takeaway
The good channels are nearly as plain by area as the weak ones: 38 to 66% of the frame is flat surface in 25 of the 26 videos, and only the one bare room reaches 75%. The difference is what is done to the plain surface: it is darker or coloured, it is split by one line or band, it carries one small repeated shape, and one glowing thing sits on it.

### Cited Findings
- **Plain area hardly separates good from weak [measured].** Share of the frame that is flat (neighbouring pixels within 2% brightness, frames shrunk to 90 pixels wide, 14 frames per video). Built and lit: V3 38%, V6 43%, V2 45%, V23 47%, V12 48%, V9 53%, V1 54%, V5 56%, V16 58%. Clean simple: V10 41%, V8 45%, V18 46%, V26 51%, V24 55%, V20 56%, V4 60%, V7 62%, V13 64%, V19 66%. Borrowed, stock or none: V21 39%, V25 47%, V14 53%, V11 55%, V15 55%, V17 60%, V22 75%. The quality bar (V1, 54%) and the stock classroom (V11, 55%) are the same. Only the bare bedroom (V22, 75%) stands apart. Sources: the videos in the table above.
- **A wall is split by one band at waist height.** Cream above and a teal stripe with white trim in a hospital — [V13 6.7s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=6s); cream panels below and olive paper above — [V10 18.8s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=18s); a teal stripe round a waiting room — [V20 16s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=16s); a green stripe down a corridor — [V19 36s](https://www.youtube.com/watch?v=uDalX89vEDw&t=36s); a blue glowing strip at the ceiling line is the only detail in the stock classroom — [V11 0.4s](https://www.youtube.com/watch?v=gPImLgszB1A&t=0s).
- **A wall is split by posts.** Dark timber posts on cream panels turn one bare wall into framed boxes — [V2 113.7s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=113s).
- **A wall carries one small shape repeated evenly.** About 12 white sailboats in a grid — [V9 31.7s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=31s); thin stripes — [V7 65s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=65s), [V24 93s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=93s); names with tally marks cut into concrete — [V6 102s](https://www.youtube.com/watch?v=i_owIamTSEc&t=102s); two evenly spaced windows on brick — [V16 79.6s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=79s); a grid of windows, a few lit — [V13 0.6s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=0s), [V1 10s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=10s).
- **The ceiling and floor carry a grid.** Ceiling tiles with light panels — [V13 43s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=43s), [V14 16s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=16s); checker or two-tone floor — [V13 43s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=43s), [V7 80.9s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=80s), [V20 16s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=16s); metal tread floor filling half the frame — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s); painted circles and dashed lines on open ground — [V6 15.8s](https://www.youtube.com/watch?v=i_owIamTSEc&t=15s), [V5 72.5s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=72s).
- **Rugs with a border cover bare floor.** Teal rug with gold diamonds — [V2 1.5s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=1s); pink rug with gold edge as the bottom 35% — [V2 33.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=33s); rug of rings — [V7 65s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=65s).
- **The background is a window onto somewhere else.** A night city of small yellow squares — [V1 112s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=112s); pines through lab windows — [V1 44s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=44s); trees through a doorway — [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s); a wall of panes showing night sky, 60% of the frame — [V9 92s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=92s); city lights at the end of a ward — [V13 55.5s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=55s).
- **The background is blurred.** Faces in front of a cathedral and castle that are only soft shapes, 6 frames of 10 — [V12 93.6s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=93s); towers and crowd blurred behind the hero — [V6 1.4s](https://www.youtube.com/watch?v=i_owIamTSEc&t=1s), [V6 30s](https://www.youtube.com/watch?v=i_owIamTSEc&t=30s); plain dark blur behind a held flame — [V6 58.9s](https://www.youtube.com/watch?v=i_owIamTSEc&t=58s).
- **The background falls into dark.** Top third black, brick half in shadow — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s); dark pines behind a night sign — [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s); dark green wall with soft glowing balls — [V1 1s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=1s).
- **The background is sky or water and almost nothing else.** Blue sky 80% behind a monster — [V7 1.5s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=1s); stars and one huge planet — [V1 78s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=78s); sand, one starfish and blue water — [V23 46s](https://www.youtube.com/watch?v=_eCcfd01_64&t=46s); near-black water with one glow — [V23 31s](https://www.youtube.com/watch?v=_eCcfd01_64&t=31s).
- **Layers of depth.** The strongest frames have four or five: something cut by the frame edge, the person, a middle thing, the far wall, and something past the wall. Cribs cut at the bottom, cribs, monitor, wall, glowing balls — [V1 1s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=1s); window bars, flower box, boy, furniture, wall — [V7 49s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=49s); gloves, boy, ring, wall, window — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s); mugs, boy, lever, panes, sky — [V9 137.8s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=137s). Weak frames have two: person and wall — [V22 1.4s](https://www.youtube.com/watch?v=w6Mr8fKi1Kw&t=1s), [V4 36s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=36s).
- **Something near the lens at an edge or corner is common in the good ones.** A chair back — [V1 18s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=18s); a crowd of heads across the bottom 30% — [V1 40s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=40s); black bags — [V6 87.7s](https://www.youtube.com/watch?v=i_owIamTSEc&t=87s); a bench of children — [V20 16s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=16s); crystals at both edges — [V23 76.5s](https://www.youtube.com/watch?v=_eCcfd01_64&t=76s); flowers in a corner — [V12 1.5s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=1s).
- **Shooting through a frame.** Through window bars — [V7 49s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=49s), [V9 107.5s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=107s); through an open window from outside — [V26 0.7s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=0s); through a curtain gap — [V13 49s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=49s); through bent blind slats — [V16 126.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=126s).
- **Where there is no built background.** Grey starter floor and a sky picture — [V17 4s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=4s); a ready-made game street — [V15 31s](https://www.youtube.com/watch?v=cYpSbdI1l90&t=31s); game footage with a picture box on top — [V25 0.7s](https://www.youtube.com/watch?v=gfcjeasW4Ds&t=0s); a black star void for one line — [V4 31.6s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=31s), [V7 144s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=144s).

### Inferences
Things a builder can do tomorrow in Studio:
- Stop trying to fill walls. Keep them plain, then give each wall exactly three things: **one band** (a 0.2-stud-thick strip at waist height, or a skirting and a ceiling strip, in a second colour), **one repeated shape** (a SurfaceGui or Decal tiled evenly, or the same window cloned at even gaps) and **one glow** (a lit window, a lamp, a Neon strip).
- Give open floor a reason to be empty: a rug with a border, a two-tone tile grid, a painted line or circle, or one patch of light. An untouched floor of one colour is what reads as "baseplate".
- Build every acting spot as four layers and check them by name before recording: edge object near the lens, person, middle object, far wall with an opening in it.
- Put an opening in the far wall and put something simple behind it (dark tree shapes, yellow squares on dark blocks for a city, a sky). This is the cheapest "world beyond the frame".
- For close shots, turn on DepthOfFieldEffect with the far wall out of focus. A busy set then behaves like a plain one, which is how V12 and V6 get detail and calm at once.
- For a void, do not use pure black alone: add one glow and a few drifting specks (V23 31s, 91.5s).
- This extends step 9 of `set-building` ("one plain wall, or one shape repeated evenly, plus one calm band"): the band and the repeated shape were seen on 9 channels, so they are the norm, not one channel's habit.

### Gaps
- Plain percentages marked [by eye] are estimates from stills. The [measured] figure counts flat pixels after shrinking the frame, so fine texture (wood grain, fabric) counts as plain and burnt-in captions count as detail.
- [measured] uses 14 evenly spread frames per video, so it is a sample, not every shot. For V21 one of the 14 frames is a real photograph, and for V25 the frames are game footage, not a set.
- I cannot tell from a frame whether a town or forest is the maker's own build or a bought or free map. "Ready-made-looking" is a judgement from style mismatch (V4 27s, V21, V15).

## Sets: how many, how big, indoors or outdoors, how often reused?

### Takeaway
There are two working models. "Many small corners" (V1: about 17 places, each shown for one or two shots) and "one world shown many ways" (V3, V5, V9, V16, V10: one town or one room, new angle each shot). Both keep something new on screen every few seconds. Nobody good holds one angle of one place.

### Cited Findings
- V1 shows at least 17 places in 172 seconds: nursery, hospital front, table room, kitchen, bedroom, launch pad, workshop, ship seat, homecoming, lab, night street, day street, deck, space, gate, den, and four ship rooms — [V1](https://www.youtube.com/watch?v=c6WMDv-vQ2c).
- Most V1 places are corners, not rooms: the frame shows one wall, a bit of floor and 5 to 10 props — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s), [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s), [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s).
- One outdoor town for a whole video: V3 has no indoor shot in 14 frames — [V3](https://www.youtube.com/watch?v=gHBRuoHok6s); V5 uses one sunny town with about 6 spots — [V5](https://www.youtube.com/watch?v=iFfrPSpYHaY).
- One room for a whole video: a dining room from about 6 angles — [V10](https://www.youtube.com/watch?v=5fMDXGDrLwY); a gym — [V16](https://www.youtube.com/watch?v=A6D40dM1Tdw); a classroom with 10 angles in 22 seconds — [V11](https://www.youtube.com/watch?v=gPImLgszB1A); a ward plus its outside wall — [V13](https://www.youtube.com/watch?v=qmB6lJ2f2WA).
- The same framing is used twice so the viewer sees what changed: cell without cake, then with cake — [V19 0.6s](https://www.youtube.com/watch?v=uDalX89vEDw&t=0s) and [V19 30s](https://www.youtube.com/watch?v=uDalX89vEDw&t=30s); birthday room with dad, then his chair empty — [V19 12s](https://www.youtube.com/watch?v=uDalX89vEDw&t=12s) and [V19 24s](https://www.youtube.com/watch?v=uDalX89vEDw&t=24s); lamp room with dad at the lever, then the boy — [V9 92s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=92s) and [V9 137.8s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=137s).
- One place becomes several by changing the light: one forest under 5 lights in 22 seconds — [V21](https://www.youtube.com/watch?v=70X4WEPmovo); one ward at night and in the morning — [V13 25s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=25s) and [V13 43s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=43s).
- The world goes on past the frame in the built channels: a village, canal and hill behind a poster — [V2 25s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=25s); a street running to a far tower — [V24 147.9s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=147s), [V5 72.5s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=72s); houses stacked up a hill — [V9 46.9s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=46s). In the weak ones it stops at a wall — [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw), or at the edge of a starter floor — [V17 11.5s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=11s).
- A town is named by one big shape behind the person: a clock tower — [V24 1.7s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=1s); a lighthouse — [V9 16.6s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=16s); a castle of pointed towers — [V12 16.8s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=16s); a rocket — [V1 26s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=26s).
- Scale is used as a set: a giant twenty times the boy — [V9 62s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=62s); a hill of coins with about 100 people — [V6 130.9s](https://www.youtube.com/watch?v=i_owIamTSEc&t=130s); a ring frame three times the boy — [V1 44s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=44s).
- Indoors against outdoors in the frames seen: V1 about two thirds indoors or space; V3 and V5 all outdoors; V10, V11, V14, V16 all indoors.

### Inferences
- For a 60 to 90 second story, plan either 6 to 9 corners (one wall, 5 to 10 props, built only as wide as the lens) or one full place with 8 or more planned angles. A half-way plan (two full rooms, three angles) is what none of the good videos do.
- Build corners, not rooms, where a place is seen once. V1's plan room is one wall, a desk and three posters.
- Plan one "same framing twice" pair per story: lock the camera, change one object, and let the second shot carry the turn.
- Before building a second set, ask whether a new time of day on the first set would do the job (V21, V13).

### Gaps
- Sizes in studs cannot be read from frames.
- How much of each town exists beyond what the frames show is unknown.

## Lighting: time of day, direction, warm against cool, darks, visible lamps, mood changes?

### Takeaway
The best-looking videos are dark on average with almost nothing burnt white, keep strong colour, show the lamp or window that lights the shot, and put a warm person in a cool place (or the reverse). Bright, pale and even light was measured only in stock, borrowed or baseplate videos and one shop video. Dark with strong colour is needed for the look but does not make it: a bare room and a ready-made forest measure the same as the best.

### Cited Findings
- **Brightness and colour [measured]**, 14 frames per video, scale 0 to 100. "Dark share" = part of the frame under 15% brightness. "White share" = part over 90%. "Colour" = average strength of colour.

| Video | Average brightness | Dark share | White share | Colour | Darkest to brightest frame |
|---|---|---|---|---|---|
| V1 Gneef Old Souls | 37 | 34% | 3% | 47 | 13 to 64 |
| V2 Gneef Arms & Legs | 43 | 24% | 5% | 59 | 24 to 70 |
| V3 Gneef 1,000,000 Steps | 40 | 15% | 0% | 53 | 20 to 54 |
| V9 OddlyBlox | 32 | 27% | 1% | 58 | 13 to 50 |
| V10 Lurk Story | 32 | 41% | 5% | 57 | 8 to 61 |
| V6 PurpleHat | 40 | 17% | 1% | 55 | 16 to 50 |
| V5 Blocko | 39 | 16% | 1% | 52 | 24 to 59 |
| V12 FinnVerse | 43 | 20% | 1% | 42 | 23 to 77 |
| V13 Jimmy Stories | 35 | 11% | 2% | 39 | 21 to 60 |
| V8 In This Town | 45 | 21% | 1% | 64 | 7 to 60 |
| V7 R6Rants | 45 | 28% | 12% | 52 | 23 to 67 |
| V26 Xenost (newer) | 48 | 14% | 6% | 51 | 28 to 63 |
| V4 Xenost (older) | 49 | 23% | 2% | 26 | 6 to 68 |
| V11 Tyler classroom | 71 | 9% | 30% | 18 | 61 to 80 |
| V14 dex animations | 59 | 5% | 15% | 36 | 34 to 68 |
| V16 Sonic Rants | 23 | 52% | 0% | 47 | 8 to 42 |
| V19 Blocky Tears | 43 | 18% | 1% | 44 | 20 to 60 |
| V23 Spok Stories | 46 | 17% | 3% | 54 | 17 to 65 |
| V20 GBloxzs | 51 | 10% | 1% | 46 | 40 to 73 |
| V15 Michael Roblox | 59 | 8% | 12% | 40 | 33 to 71 |
| V17 Baseplate | 52 | 14% | 6% | 23 | 15 to 70 |
| V18 NullVille | 34 | 25% | 1% | 56 | 28 to 44 |
| V21 Tyler forest | 28 | 38% | 1% | 53 | 10 to 58 |
| V24 TeamDeam | 56 | 9% | 2% | 44 | 42 to 72 |
| V25 Zoomie Rants | 49 | 8% | 2% | 55 | 35 to 58 |
| V22 Roblox Untold | 29 | 37% | 0% | 57 | 13 to 47 |

  Sources: the videos in the table in the first section.
- **All nine built-and-lit videos sit in one band [measured]:** average brightness 23 to 46, white share 0 to 5%, colour 42 to 59 (V1, V2, V3, V5, V6, V9, V12, V16, V23). The darkest is the boxing gym (V16: brightness 23, more than half the frame under 15%) — same sources.
- **Bright or pale pictures were all low-effort sets or a bright shop [measured]:** brightness over 55 with white share of 12% or more in V11, V14 and V15; colour under 30 in V11, V17 and V4. A bright video with almost no white share is the snow town (V24: 56, 2%) — same sources.
- **The numbers alone do not pick out quality [measured]:** the bare bedroom (V22: 29, 37% dark, colour 57) and the ready-made forest (V21: 28, 38% dark, colour 53) fall inside the best band — same sources.
- **The quality bar swings widely between frames** (V1: 13 to 64; V23: 17 to 65), so the story has dark scenes and bright scenes. The stock classroom barely moves (V11: 61 to 80) and the one-look neon city moves least (V18: 28 to 44) — same sources.
- **Visible light sources.** A hanging lamp with a glowing bulb — [V1 18s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=18s); small lights under a shelf — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s); a string of lights on a rail — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s); a row of bulbs over a window — [V1 112s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=112s); two glowing wall lights — [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s); a bare bulb — [V16 48s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=48s); a table lamp — [V10 37s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=37s); a porch lamp — [V19 53.8s](https://www.youtube.com/watch?v=uDalX89vEDw&t=53s); a candle on a cake — [V10 0.6s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=0s); a lighter in the hand lighting the face — [V6 58.9s](https://www.youtube.com/watch?v=i_owIamTSEc&t=58s); a glowing egg — [V23 106.5s](https://www.youtube.com/watch?v=_eCcfd01_64&t=106s); a lighthouse beam — [V9 77s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=77s).
- **Windows as glowing shapes**, by night and by day: [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s), [V1 112s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=112s), [V8 16s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=16s), [V13 0.6s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=0s), [V7 112.6s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=112s).
- **Warm against cool in one frame.** Orange pool on a deck with purple-blue edges — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s); warm boy and navy wall — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s); warm boy in a blue night — [V9 1.4s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=1s); lamp-lit boy beside a blue window — [V13 6.7s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=6s); orange pipe in a blue pit — [V6 87.7s](https://www.youtube.com/watch?v=i_owIamTSEc&t=87s).
- **One colour wash per place.** All yellow — [V1 18s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=18s); pink to red in the ship rooms — [V1 160s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=160s); green room — [V8 0.5s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=0s); purple and teal city — [V18 0.6s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=0s).
- **A memory is shown by draining colour.** Washed brown — [V1 112s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=112s), [V1 40s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=40s); black and white — [V16 32.7s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=32s), [V16 126.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=126s). The reverse is used too: the memory is the warm one and the present is grey — [V19 12s](https://www.youtube.com/watch?v=uDalX89vEDw&t=12s) against [V19 0.6s](https://www.youtube.com/watch?v=uDalX89vEDw&t=0s).
- **The turn of the story changes the whole colour.** Warm room to cold blue-grey — [V10 43s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=43s); last frame to pale teal — [V14 47.8s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=47s); blue sky to red sunset — [V17 33.8s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=33s); blue night ward to bright morning — [V13 43s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=43s).
- **A bright patch on the ground with darker edges.** Deck — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s); ring floor — [V16 79.6s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=79s); sun patches on a ward floor — [V13 43s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=43s); moonlight on a corridor floor — [V13 55.5s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=55s).
- **Edge light on the person.** Warm rim on a baby from a lamp behind — [V10 18.8s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=18s); sun behind the trees — [V21 5.2s](https://www.youtube.com/watch?v=70X4WEPmovo&t=5s). In V1 the person is usually set against a darker or differently coloured wall instead of being rimmed — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s), [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s).
- **Air and glow.** Haze between tree layers — [V21 0.5s](https://www.youtube.com/watch?v=70X4WEPmovo&t=0s); brown haze round a rocket — [V1 26s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=26s); soft glow round lamps and windows — [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s), [V12 93.6s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=93s).
- **Plain sun works when the story is outdoors and comic.** Hard sun, deep blue sky, strong colour — [V5 72.5s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=72s), [V3 6s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=6s).
- **Flat light in the weak ones.** White, even, shadowless — [V11 5.1s](https://www.youtube.com/watch?v=gPImLgszB1A&t=5s); even and pale — [V4 0.4s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=0s), [V15 19s](https://www.youtube.com/watch?v=cYpSbdI1l90&t=19s).

### Inferences
Numbers to aim at, from the nine built-and-lit videos: average brightness 23 to 46 out of 100 (most are 32 to 43), 15 to 52% of the frame under 15% brightness, no more than 5% near white, colour strength 42 to 59. Treat these as a gate, not a goal: a render outside them will not look like the best, but a render inside them can still be a bare room (V22). Practical steps:
- Start each set from low Ambient and add light only where a lamp, window or flame could be. Then put that lamp, window or flame in the frame.
- Give each place one colour wash through a per-set ColorCorrectionEffect tint, and keep the hero's clothes the opposite temperature.
- Keep at least one dark scene and one bright scene in the script, so the darkest and brightest frames differ by 40 points or more as in V1.
- Mark the turn of the story with a whole-frame colour change (tint and saturation) rather than with a new set.
- Use our existing measuring habit: the same script run on our own renders gives brightness, dark share, white share and colour to compare with the table above.
- This agrees with the `lighting` and `scene-match` skills ("light from low ambient up", "halo"). What is new is the measured range and the finding that V1 often uses a darker wall behind the person in place of a rim light.

### Gaps
- Light direction was judged from stills only. Whether shadows are real-time or baked cannot be told.
- [measured] values include burnt-in captions (white text raises "white share" a little) and come from 14 sampled frames per video.
- Whether the colour washes are done in Studio or in the edit cannot be seen.

## Props: how many, where, which are story props, which are touched, which move, how big?

### Takeaway
Good shots hold about 3 to 10 props, almost all at the edges and top, with the middle left for the person. The story runs on very few of them: usually one thing with words or a number on it, worn or held, that comes back changed. Hands rarely grip; props are carried on the arm, hugged to the chest, held up to the lens or already on the body.

### Cited Findings
- **Counts per shot [seen].** V1: 3 (154s), 5 (112s), 6 to 7 (146s, 69s), 8 (18s), 10 (22s), 12 or more (1s, 160s). V10 table shot: 7. V16: 3. V19 cell: 3. V8 kitchen: 4. V17: 0 or 1. V22: 1. V11: 1 or 2 besides desks. Sources: [V1](https://www.youtube.com/watch?v=c6WMDv-vQ2c), [V10](https://www.youtube.com/watch?v=5fMDXGDrLwY), [V16](https://www.youtube.com/watch?v=A6D40dM1Tdw), [V19](https://www.youtube.com/watch?v=uDalX89vEDw), [V8](https://www.youtube.com/watch?v=3eL4UWdLGd8), [V17](https://www.youtube.com/watch?v=-ykNs0x1Wos), [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw), [V11](https://www.youtube.com/watch?v=gPImLgszB1A).
- **Placement: edges and top, middle free.** Shelf, poster, window and lights ring a boy who sits in the middle — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s); cribs down both sides of an empty aisle — [V1 1s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=1s); knights and flowers either side of a red carpet — [V12 1.5s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=1s); shops and lamps either side of an empty road — [V24 147.9s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=147s); telescope at the edge, boy in the middle — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s).
- **The story device is worn on the body and shows a word or number** (7 channels): chest counter — [V3 6s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=6s); belt dial — [V5 29.8s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=29s); number plate — [V6 1.4s](https://www.youtube.com/watch?v=i_owIamTSEc&t=1s); rank badge — [V20 60s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=60s); initials on shirts — [V24 1.7s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=1s); apron tag — [V14 0.5s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=0s); name tag on a space suit — [V1 78s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=78s).
- **Props with readable words are everywhere in the good ones.** A protest sign — [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s); a banner — [V1 40s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=40s), [V5 15.6s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=15s); plans on a wall — [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s); a valve label — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s); a missing poster — [V2 25s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=25s); a taped sign and a newspaper — [V7 33s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=33s), [V7 65s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=65s); a chalkboard list — [V7 80.9s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=80s); carved names — [V6 73s](https://www.youtube.com/watch?v=i_owIamTSEc&t=73s); a coupon — [V14 5.8s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=5s); a test sheet and a dated box — [V26 29s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=29s); a machine sign — [V20 45.5s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=45s); a speed sign — [V5 58s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=58s); a signpost — [V17 11.5s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=11s).
- **The prop changes state and that is the story beat.** Tag "CASHIER" to "OWNER" — [V14 32s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=32s) to [V14 37s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=37s); timer "02:00" to "00:00" — [V11 7.5s](https://www.youtube.com/watch?v=gPImLgszB1A&t=7s) to [V11 21.5s](https://www.youtube.com/watch?v=gPImLgszB1A&t=21s); machine screen "S" to "READY" — [V20 45.5s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=45s) to [V20 133.6s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=133s); counters falling from 999,784 to 48 — [V3 1s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=1s) to [V3 72s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=72s); dial green, yellow, red, broken — [V5 29.8s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=29s); egg white, then glowing — [V23 106.5s](https://www.youtube.com/watch?v=_eCcfd01_64&t=106s); cake arrives in the cell — [V19 30s](https://www.youtube.com/watch?v=uDalX89vEDw&t=30s).
- **One prop comes back across the video.** A wooden doll in at least 3 frames, last in a bottom corner — [V2 49.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=49s), [V2 58s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=58s), [V2 145.7s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=145s); a pram, first safe then tipping — [V3 48.5s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=48s), [V3 96s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=96s); a stamp that changes hands — [V26 7.8s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=7s), [V26 43.5s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=43s); a clock in three shots — [V19 36s](https://www.youtube.com/watch?v=uDalX89vEDw&t=36s), [V19 41.9s](https://www.youtube.com/watch?v=uDalX89vEDw&t=41s), [V19 47.8s](https://www.youtube.com/watch?v=uDalX89vEDw&t=47s); a striped door frame early and at the end — [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s), [V1 168s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=168s).
- **How props are held [seen].** Raised on a pole or handle above the head, clear of the face: sign — [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s); bat — [V4 13.8s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=13s); stamp — [V26 7.8s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=7s); sword — [V11 0.4s](https://www.youtube.com/watch?v=gPImLgszB1A&t=0s). Hugged to the chest with both arms: ball — [V2 9s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=9s); egg — [V23 76.5s](https://www.youtube.com/watch?v=_eCcfd01_64&t=76s); bouquet and basket — [V12 16.8s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=16s). Resting on the lap: box — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s). Pushed flat toward the lens: coupon — [V14 5.8s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=5s); list — [V26 57.8s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=57s); gift box — [V24 38s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=38s). Worn on the hands: gloves — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s). Held at chest height below the face: lighter — [V6 58.9s](https://www.youtube.com/watch?v=i_owIamTSEc&t=58s); device — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s).
- **Handing over.** One clear handover in 26 videos: a plate offered on the flat of the hand at chest height, the receiver's arms still down — [V19 53.8s](https://www.youtube.com/watch?v=uDalX89vEDw&t=53s). A second: a father fitting gloves onto a child's hands — [V16 32.7s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=32s).
- **Fixed things that a hand works.** Wheel valve — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s); lever with a red ball — [V9 137.8s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=137s); plan on a desk — [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s); glowing cubes — [V18 32s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=32s); door knob — [V7 96.7s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=96s); blind slats — [V16 126.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=126s); curtain — [V13 6.7s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=6s); phone receiver — [V19 47.8s](https://www.youtube.com/watch?v=uDalX89vEDw&t=47s). Each has a big, bright, simple grab point (a red wheel, a red ball, a brass knob).
- **Things the person is inside or on.** Spinning ring frame — [V1 44s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=44s); dream chair — [V18 26s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=26s); pram — [V3 48.5s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=48s); skates — [V5 44s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=44s); door frame stepped through — [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s).
- **Things caught moving by themselves in a still.** Paper in the air — [V5 15.6s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=15s), [V1 40s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=40s); banknotes floating — [V7 17s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=17s); leaves and dust — [V5 1s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=1s); sparks — [V1 30s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=30s); rocket smoke — [V1 26s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=26s); petals — [V12 1.5s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=1s); dust at feet — [V12 47.5s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=47s); rain on glass — [V10 6.7s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=6s); rain — [V21 7.5s](https://www.youtube.com/watch?v=70X4WEPmovo&t=7s); bubbles — [V20 133.6s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=133s); a streak across the sky — [V1 10s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=10s); a light beam — [V9 77s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=77s); cubes flying off a wall — [V20 104s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=104s); people breaking into squares — [V18 6.9s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=6s); cardboard door flaps open — [V7 33s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=33s).
- **Broken and spilt things mark what just happened.** About 15 broken planks — [V2 49.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=49s); about 10 bits on the floor after the turn — [V10 49s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=49s); about 25 paper scraps — [V6 102s](https://www.youtube.com/watch?v=i_owIamTSEc&t=102s); paper balls by a bin — [V7 65s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=65s); a person-shaped hole — [V20 104s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=104s).
- **Size.** Story props are made larger than life: a cake a third of the table — [V1 18s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=18s); a cake filling the bottom half — [V8 0.5s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=0s); a sign two people wide — [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s); a stamp as big as a chest — [V26 7.8s](https://www.youtube.com/watch?v=dzW-8UfdR2g&t=7s); gloves and bouquet the size of a head — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s), [V12 16.8s](https://www.youtube.com/watch?v=2eaSZSEsZlI&t=16s); a coupon as wide as a chest — [V14 5.8s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=5s). Background dressing stays true to size — [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s).
- **One strong-colour prop in a dull frame.** Red phone in a grey office — [V19 41.9s](https://www.youtube.com/watch?v=uDalX89vEDw&t=41s); red valve on grey metal — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s); red ball on a lever — [V9 92s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=92s); yellow cover in a dark forest — [V21 9.9s](https://www.youtube.com/watch?v=70X4WEPmovo&t=9s); orange starfish on sand — [V23 46s](https://www.youtube.com/watch?v=_eCcfd01_64&t=46s).
- **Detailed models or simple parts.** Detailed: pram with spoked wheels — [V3 48.5s](https://www.youtube.com/watch?v=gHBRuoHok6s&t=48s); telescope — [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s); lighter — [V6 58.9s](https://www.youtube.com/watch?v=i_owIamTSEc&t=58s); belt dial — [V5 29.8s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=29s). Simple parts that still read: phone from blocks and a disc — [V19 41.9s](https://www.youtube.com/watch?v=uDalX89vEDw&t=41s); cake from two cylinders and sticks — [V8 0.5s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=0s); dog from boxes — [V8 31.5s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=31s).
- **Insert close-ups of one prop.** Belt dial — [V5 29.8s](https://www.youtube.com/watch?v=iFfrPSpYHaY&t=29s); phone — [V19 41.9s](https://www.youtube.com/watch?v=uDalX89vEDw&t=41s); scab — [V2 97.7s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=97s); names wall — [V6 73s](https://www.youtube.com/watch?v=i_owIamTSEc&t=73s); rain on a pane — [V10 6.7s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=6s).
- **No handled prop at all.** V15 tells a whole story with clothes only — [V15](https://www.youtube.com/watch?v=cYpSbdI1l90); V25 has none — [V25](https://www.youtube.com/watch?v=gfcjeasW4Ds).

### Inferences
Things a builder can do tomorrow:
- Write the prop list in three columns before building: **the one story prop** (has a word, number or colour that changes; decide its two or three states now), **things a hand works** (give each a big bright grab point) and **dressing** (5 to 10 per corner, at the edges and top only).
- Put the story device on the body where possible (chest, belt, tag). It is then in every shot for free and needs no grip. A SurfaceGui on a part welded to the torso does it.
- Make the story prop 1.5 to 2 times true size and check it reads at phone size. Keep dressing true to size.
- Choose the hold from the list seen here rather than a finger grip: above the head on a handle, hugged to the chest, on the lap, flat on the hand, pushed to the lens. This fits the `physical-contact` skill ("the arm is a shelf").
- Plan one prop that returns changed, and one frame where its place in the frame shifts from centre to a corner (V2's doll).
- Add one thing that moves by itself to each wide shot with a ParticleEmitter or a small tween: paper, leaves, dust, petals, rain on glass, bubbles, a swinging sign.
- After the turn of the story, scatter 10 to 25 small bits on the floor of the same set.
- Plan two or three insert close-ups of props per story; they are cheap new pictures.
- One strong colour per frame goes on the prop the shot is about.

### Gaps
- Whether a prop truly moves, and how, was not watched. The list above is from stills only.
- Grip details at finger level cannot be judged at the frame size used (about 250 to 340 pixels wide per frame).
- Prop counts are for the frames sampled, not an average over each whole video.

## Materials and colour: palette size, strong or muted, plastic or textured, outline look?

### Takeaway
Nobody uses outlines. Each frame is built from about two or three colour families, with colour strength around 50 in most channels of every level. The real split is the surface: the top channels show cloth, wood and metal texture at a large, clean scale, while the weak ones show bare smooth plastic or one texture on everything.

### Cited Findings
- **Colour families per frame [measured]**: average number of 30-degree hue groups that each hold more than 8% of the coloured pixels: V19 1.9, V23 2.1, V21 2.1, V9 2.2, V10 2.2, V16 2.3, V17 2.3, V2 2.4, V22 2.4, V13 2.5, V15 2.5, V1 2.6, V25 2.7, V5 2.9, V12 2.9, V4 2.9, V24 2.9, V8 3.1, V11 3.1, V14 3.1, V3 3.2, V20 3.2, V26 3.3, V6 3.4, V7 3.9, V18 3.9. Every level of channel sits between 2 and 4. Sources: videos in the first table.
- **Colour strength [measured]** is 42 to 64 for 20 of 26 videos. The six below are the stock classroom (V11, 18), the baseplate video (V17, 23), the older Xenost video (V4, 26), the shop (V14, 36), the hospital (V13, 39) and the game-map video (V15, 40). Sources: same.
- **Warm or cool overall [measured]** (red minus blue, average): warmest V2 +20, V25 +20, V8 +18, V22 +18, V20 +17, V21 +16; coolest V18 −11, V5 −10, V6 −10, V23 −10, V13 −9. Both warm and cool videos appear at every level, so the overall tint is a story choice, not a quality mark. Sources: same.
- **A per-room palette of two or three colours.** Orange wood, cream and teal — [V2 113.7s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=113s); pinks and gold — [V2 33.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=33s); purple and teal with orange only on the hero — [V18 26s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=26s); grey room with one orange person — [V19 0.6s](https://www.youtube.com/watch?v=uDalX89vEDw&t=0s); navy and cream with a warm face — [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s).
- **The same object in another colour ties rooms together.** One wall-art design in pink in one bedroom and teal in another — [V2 33.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=33s), [V2 129.7s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=129s); one suitcase in six colours as a backdrop — [V24 74.8s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=74s).
- **Large, clean texture in the top channels.** Knitted bed cover and wood grain — [V2 33.6s](https://www.youtube.com/watch?v=fJe4GZR7vIU&t=33s); fabric blankets — [V1 1s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=1s); metal tread — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s); rough plaster wall — [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s); cobbles and patchwork — [V9 46.9s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=46s), [V9 31.7s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=31s); brick in shadow — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s).
- **Smooth toon surfaces also work when colours are clean.** Pastel smooth walls — [V7 65s](https://www.youtube.com/watch?v=afV4GJC0Nig&t=65s), [V20 16s](https://www.youtube.com/watch?v=vYmRHtYpob4&t=16s), [V24 93s](https://www.youtube.com/watch?v=cJKQBPLPg4M&t=93s).
- **Heavy built-in textures on simple boxes is a recognisable "in this town" look.** Carpet, plank and fabric surfaces on plain blocks with a dark vignette — [V8 31.5s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=31s), [V8 36.7s](https://www.youtube.com/watch?v=3eL4UWdLGd8&t=36s).
- **One texture on everything reads cheap.** The same metal tread on every wall — [V17 0.4s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=0s). Compare the same surface used on the floor only — [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s).
- **Glowing edge lines stand in for outlines in one channel** — [V18 0.6s](https://www.youtube.com/watch?v=zLOKnnvgMsU&t=0s). No black outline or cel edge was seen in any of the 26.
- **Clothes carry texture and small detail.** Knit jumper pattern — [V1 103s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=103s); coat toggles — [V9 46.9s](https://www.youtube.com/watch?v=HwSX4fLgFJQ&t=46s); varsity letter — [V16 1.5s](https://www.youtube.com/watch?v=A6D40dM1Tdw&t=1s); patterned hospital gown — [V13 6.7s](https://www.youtube.com/watch?v=qmB6lJ2f2WA&t=6s).

### Inferences
- Pick three colours per room before building and keep a fourth, stronger one for the person or the story prop.
- Use one surface per job: tread on the floor, plaster on the wall, cloth on the bed. Never one surface for a whole room.
- Keep texture scale large enough to read as cloth or wood at phone size and clean enough not to speckle (this matches the `materials` skill).
- Reuse one or two dressing models across rooms in each room's colours.

### Gaps
- The hue count is coarse: it ignores greys and browns with little colour, and counts captions.
- Which surfaces are Roblox built-ins and which are custom textures cannot be told from a frame.

## What separates the best-looking channel from the weakest on each point?

### Takeaway
On area of plain surface, on colour strength and on number of colours there is little or no gap, and a bare room can even match the best on darkness. The gap is in what the frames show: layers, openings in the far wall, a light source in the picture, range between dark and bright scenes, what is written on props, whether a prop changes, and whether anything drifts or glows.

### Cited Findings
| Point | Best (V1 Gneef, with V9, V6, V16 where noted) | Weakest with a built set (V22 Roblox Untold, V11 Tyler, V4 Xenost older) | Source frames |
|---|---|---|---|
| Plain surface share | 54% [measured] | 75% (V22), 55% (V11), 60% (V4) [measured] | [V1](https://www.youtube.com/watch?v=c6WMDv-vQ2c), [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw), [V11](https://www.youtube.com/watch?v=gPImLgszB1A), [V4](https://www.youtube.com/watch?v=OZva-6vx4jk) |
| What is on the plain surface | a band, a repeated shape, a glow | nothing, or one frame | [V1 146s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=146s), [V22 1.4s](https://www.youtube.com/watch?v=w6Mr8fKi1Kw&t=1s) |
| Layers of depth | 4 to 5 | 2 | [V1 1s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=1s), [V4 36s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=36s) |
| Far wall | has a window or door onto something | solid | [V1 130s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=130s), [V22 3.9s](https://www.youtube.com/watch?v=w6Mr8fKi1Kw&t=3s) |
| Places per video | about 17 in 172s | 1 | [V1](https://www.youtube.com/watch?v=c6WMDv-vQ2c), [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw) |
| Average brightness | 37, and 32 for V9 [measured] | 71 for V11, 49 for V4, but 29 for V22 [measured] | [V9](https://www.youtube.com/watch?v=HwSX4fLgFJQ), [V11](https://www.youtube.com/watch?v=gPImLgszB1A), [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw) |
| Share of frame near white | 3% [measured] | 30% for V11, 0% for V22 [measured] | same |
| Darkest to brightest frame | 13 to 64 [measured] | 61 to 80 for V11, 13 to 47 for V22 [measured] | same |
| Light source in frame | in most interiors | none seen | [V1 18s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=18s), [V11 2.8s](https://www.youtube.com/watch?v=gPImLgszB1A&t=2s) |
| Warm against cool | yes | no | [V1 69s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=69s), [V4 0.4s](https://www.youtube.com/watch?v=OZva-6vx4jk&t=0s) |
| Props per shot | 3 to 12 | 1 to 5 | [V1 22s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=22s), [V22 1.4s](https://www.youtube.com/watch?v=w6Mr8fKi1Kw&t=1s) |
| Words on props | on most sets | on one whiteboard | [V1 56s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=56s), [V11 7.5s](https://www.youtube.com/watch?v=gPImLgszB1A&t=7s) |
| Things a hand works | valve, plan, device, door | sword, phone | [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s), [V11 0.4s](https://www.youtube.com/watch?v=gPImLgszB1A&t=0s) |
| Things drifting or glowing | sparks, smoke, paper strips, glow | none seen | [V1 30s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=30s), [V22](https://www.youtube.com/watch?v=w6Mr8fKi1Kw) |
| Surfaces | several, one per job, large clean texture | smooth plastic, or one surface | [V1 154s](https://www.youtube.com/watch?v=c6WMDv-vQ2c&t=154s), [V17 0.4s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=0s) |

- The no-set end: V25 shows game footage with still pictures that look machine-made — [V25 0.7s](https://www.youtube.com/watch?v=gfcjeasW4Ds&t=0s). V15 is acted inside a ready-made game map — [V15 31s](https://www.youtube.com/watch?v=cYpSbdI1l90&t=31s). V17 uses the grey starter floor as its look — [V17 4s](https://www.youtube.com/watch?v=-ykNs0x1Wos&t=4s).
- A weak set can still land with props alone: V11 has one white room but a sword, a ring of desks and a timer that runs out — [V11 5.1s](https://www.youtube.com/watch?v=gPImLgszB1A&t=5s). V14 barely shows its shop and runs on a tag and a coupon — [V14 37s](https://www.youtube.com/watch?v=dr3M9PE7J20&t=37s).
- A simple build can look finished with light and one idea: a grey cell, one photo on the wall, one orange person — [V19 0.6s](https://www.youtube.com/watch?v=uDalX89vEDw&t=0s); one dining room lit by a lamp and a candle — [V10 0.6s](https://www.youtube.com/watch?v=5fMDXGDrLwY&t=0s).
- One channel changed level between two videos: the older one measured colour strength 26 and showed bare rooms, the newer one 51 with fuller rooms and shots through a window — [V4](https://www.youtube.com/watch?v=OZva-6vx4jk), [V26](https://www.youtube.com/watch?v=dzW-8UfdR2g).

### Inferences
- The order of pay-off for our builds, cheapest first: (1) darker base and a visible lamp or window, (2) an opening in the far wall with something behind it, (3) one edge object near the lens, (4) a band and a repeated shape on each plain wall, (5) words on two or three props, (6) one thing drifting, (7) a story prop with planned states.
- "AI slop" in this sample means no staged scene at all (V25), not a weak set. The weak-set videos are hand-made but bare, borrowed or flat-lit.
- Our existing rule "more props is rarely the fix" holds: V16 and V19 look finished with 3 props per shot.

### Gaps
- "Best" and "weakest" are my judgement of the picture, not of views or of the story.
- I cannot confirm from frames that any picture or voice is machine-made; V25's pictures only look it.
- The owner's own channel was not looked at, as instructed, so no side-by-side with our videos is made here.
- The measured numbers are averages over 14 frames. They cannot see layers, openings, words on props or motion, which is where the real gap is.
