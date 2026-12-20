# Keep Your Eyes Down ☀️ : shot plan v1 (paper, 2026-12-19, for plan_yes)

Script approved (425 words, script_yes). Voice: Shield Summon settings, 203 wpm, 127.5 s (voice_yes). Seconds come from
words.json (`scripts/plan_count.py --write`). Camera: library/camera/OSCam.lua (placed after plan_yes, never by hand).

## Sets (each its own world and its own light; colour arc: bright cool morning -> hotter, whiter light at the end)
| set | what it is | light (EDMoods + setgrade.json) |
|---|---|---|
| STREET (SetSuburb, 32000) | the whole morning block: Eli's porch, lawns + sprinklers, the corner market with the produce crates (the orange man), side street, crosswalk + crossing guard + school bus, Maple Creek school front. The sun billboard always at the same spot of the sky | `street`: clock 8 sun low from +X, long shadows; `streetlast`: the ending, whiter sun, sky cracks |
| CLASSROOM (SetClassUS, 35000) | Mrs. Kemp's room: board "THE SUN / 93,000,000 MILES AWAY", NEVER LOOK AT THE SUN poster, clock at 9:14, rows of desks, Eli's window desk (the sun band across its bare middle), the empty desk, Nate's desk, the teacher desk + coffee mug | `class`: clock 16 through the -X windows, sun 4.2, ambient 96 |
| CAFETERIA (SetCafeteria, 37000) | Maple Creek Cafe: lunch line with the fish-stick pan (burnt one front-left), TODAY: FISH STICKS board, five-day menu all FISH STICKS, 8 tables, EliTable by the windows | `cafeteria`: bright, cooler, windows on +Z |
| BEHIND THE GYM (SetSuburb pad, x 190-212) | brick gym wall, back door, GYM STAFF ONLY, AC units, dumpster, fence with its shadow striping the pad | `behindgym`: clock 8, fence shadows |

## Clues on screen before the reveal (fair play)
1. The window shadow: the same sun band crosses Eli's bare desk in EVERY classroom shot (morning, lunch, last bell): s52-s56.
2. Nobody looks up: every street wide has walkers eyes-down (heads bowed 18 deg), even the crossing guard.
3. The sun sits at the same spot in every street wide (SUNDIR fixed; never moves between shots or days).
4. The empty desk (s18-s19), paid off by "He looked up." (s68) and Nate's pointing hand (s69-s70).
5. "Eyes down": Mom (s8) -> lunch lady (s45) -> Mom again (s75) -> he looks up (s79).
6. The orange: caught (s1-s2) -> let it roll (s77). The coffee at 9:14: spilled (s15) -> caught (s29) -> poured out (s34-s35).
What the sun is stays open (zaiyh: "I want people to argue"): no shot explains it.

## Must not change (approved)
Script words; title; the sun is a scary toothy otherworldly horror grin (not cute); voice as approved; music added later
by zaiyh; the ending order: looks up -> sun smiles -> crack -> pieces fall -> street splits -> people look up -> last line.

## The sun (built in the sets stage: EDSun billboard, plain face + grin crossfade)
- Plain face in every shot until s83; the grin (`Grin.ImageTransparency` 1 -> 0 over 0.6 s) on "smiled", wider on "Wide,".
- Per frame: `Anchor.Position = camPos + SUNDIR * 300` so it sits at the same sky spot from every lens (street SUNDIR;
  through the class windows the class sun direction).
- Ending VFX (ParticleEmitters + parts, never balls): white crack lines across the sky dome from the sun (s86-s88),
  falling sky shards with blue glass faces (s89-s90), the street splitting at EliStopRoad (s91-s92). Each gets a test
  still at shot distance before the V1.

## Talking faces + no still characters
- Mouths move only on quoted lines, in the shot's emotion (talk_0/1/2 sets): Mom (s8, s75), Mrs. Kemp (s12-s13, s36),
  Eli (s39, s67), Nate (s41-s42, s65-s66, s68), the lunch lady (s45). Eli's narration is his inner voice: mouth shut.
- Emotion faces per shot (column `face`), read at shot size: eyes carry it, the body backs it (head down, slump, hands).
- Eli's close shots: lens just under his eye line, chin up a little (his fringe hides his eyes otherwise).
- Everyone in frame moves (column `everyone moves`), background extras included. Seated legs hang; walkers step.

## What each Old Souls clip does (first / middle / last frame, read for Shield Summon from out/shield-summon/clipsheet/; moves from out/ref/os_clips/index.md)
Daytime clips carry the street (044, 049, 052, 023, 087); interiors take the warm interior clips. His night grade is never copied.
| clip | what I see | measured move | what we copy |
|---|---|---|---|
| 000 | 0.0 s lens low among crib rails, tilted, moves through the nursery to two babies under a glow; 1.6 s | pull 12%, pan R 0.28w | class/cafeteria establishing (s10, s20, s47): lens low behind desks/tables, moving through a full room |
| 004 | 0-1.5 s glowing ring + sparkles over one crib, push straight in on the baby | push 27%, tilt down 0.11h | the sun inserts (s81): one glowing subject, straight push |
| 010 | 0-1.0 s two kids waist-up behind the cribs, lens at crib height, wall frames behind; last frame cuts to a dad | push 53%, pan R 0.20w | two-shots at the table and the wall (s23, s38, s63): chest-height pair, foreground low |
| 013 | 0-1.1 s a clock + birth card fill the frame, nearly static; cut to the girl | push 11% | prop inserts: the clock 9:14, the burnt fish stick, TUESDAY paper, the splash, the desk band (s3, s14, s22, s35, s52-s54) |
| 014 | 0.0-0.8 s girl big in frame, shocked mouth, party lights behind, hair edge in foreground | push 35%, pan R 0.13w | close-ups on the peaks (s30, s45, s66, s68, s73, s83-s85) |
| 020 | 0.4 s crowd of reporters packed tight, heads + raised arms, all moving | push 11% | the class turning to stare (s31), people looking up (s95) |
| 023 | 0.9 s rocket on the pad in daylight, lens low, it begins to lift with smoke | push 12%, tilt up 0.09h | the sky shots of the ending (s80, s86-s89, s97): one low wide, the event in the sky |
| 029 | 1.1 s astronaut full figure among machine parts, foreground clutter | push 8% | busy-hands shots: the orange man's crates, Kemp at her desk, the lunch lady serving (s2, s15, s21) |
| 033 | 2.7 s astronaut tumbling by a ship in space, fast move with roll | pull 8%, tilt up 0.18h | s92 the street splitting away from Eli: a fast move on the action |
| 044 | 1.2 s daytime plaza with SPACE CENTER sign + small figures walking, ends on a ring | push 19%, pan R 0.10w | every street wide with walkers (s3, s26, s58, s93): place + people, lens low |
| 047 | 1.0 s two characters jostled under a spinning ring, faces mid-shout | pull 13% | s90 shards smashing beside people, s49 desks, s70 the burned hand scraping away |
| 049 | 1.8 s man full figure in a daytime park, push to his face, cut to the building | push 58%, pan R 0.22w | full figures outdoors (s5, s59, s71, s76, s78, s96) |
| 052 | 0.8 s angry boy waist-up, building behind, daylight, lens slightly under his eyes | push 21% | every waist-up emotion (s7, s40, s46, s55, s79, s82) |
| 056 | 1.5 s a watch held up to the lens, face behind it, then cut | push 30% | hands + face inserts: the collar (s72), the notebook (s28, s56), the desk band with his face (s51) |
| 087 | 0.9 s boy walks through a doorway toward the lens, light behind | push 12%, pan R 0.10w | walks: into class (s48), up to Nate (s63) |
| 091 | 0.9 s man behind a desk waist-up, window + model behind | push 37% | Mrs. Kemp at the board/desk talking (s11, s13, s36) |
| 102 | 1.6 s boy seated, desk + office props crowding the frame edge | push 9% | Eli seated at his desk (s18, s50) and at lunch |
| 119 | 1.0 s two characters through a round door, depth through the frame | push 21%, shake 2.1 | s43 the lunch lady coming down the aisle between tables |
| 130 | 1.6 s CHAMBER 1 sign over the set, a figure turns; cut to a door | push 14%, pan R 0.17w | s62 GYM STAFF ONLY over the wall, Nate waiting |
| 136 | 2.8 s crying man fills the frame, tears, red light behind | push 7%, roll +5 | s98 the last shot: the grin fills the frame, held |

## Cookbook recipes (library/camera/README.md "Shot cookbook"; faces at ~47% from the top, roll <= 1.5, still = true on ~1 in 6)
W = wide: `OSCam.push` size "wide", aim 5.0 (3.35 in a room), push 0.05; empty sky/set: `OSCam.wide`, people in `avoid`.
F = full: `OSCam.push` size "full", aim 4.45, push 0.12. T = travel: `OSCam` travel, aim 4.1 (walkers pass the lens).
M = waist: `OSCam.push` size "waist", aim 4.3, push 0.18. O = over the shoulder: `OSCam.ots` fov 38, aim 4.3, push 0.09.
I = insert: CFrame subject, aim 4.5 (with a face: waist size), push 0.09; checked by eye. C = close: size "close", aim 4.3, dist 5, push 0.35.

## Shot table
| shot | words | s | size | lens / angle | who | WHAT THEY DO | move | foreground | clip | face | cookbook | talking | everyone moves |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s1 | I caught the orange | 1.07 | M | chest, 3/4 front, sun behind Eli | Eli, orange man | STREET, frame 0 = the event: Eli on the sidewalk already holds his palm under the crate edge, bored; an orange tumbles off the stack straight into it | push | produce crate + oranges | 052 | Eli bored (neutral) | M | no mouths (narration) | orange man stacks fruit; walkers pass behind eyes down |
| s2 | before the man even dropped it. | 1.53 | F | hip, low 3/4 | orange man, Eli | the man turns with a crate, sees the orange already in Eli's hand, his own hand still reaching for it; Eli tosses it back without looking | push | crate corner | 029 | man startled | F | no mouths | walkers pass eyes down; awning flutters |
| s3 | That was forty-one times | 1.15 | W | low, across the road | Eli + town | the morning block: Eli walks on toward school past the newspaper box (front page TUESDAY, same headline); every walker eyes down; the sun at its spot over the roofs | push | newspaper box: TUESDAY | 044 | - | W | no mouths | walkers both ways eyes down; sprinklers tick; a car rolls past |
| s3b | on the same Tuesday. | 1.16 | I | low, at the news box | the paper | (zaiyh 2026-12-20: split s3) insert: the TUESDAY front page in the news box, SUNNY ALL DAY, the lens pushes in | push | newspaper box: TUESDAY | 049 | Eli neutral | F | no mouths | Eli walks; walkers eyes down behind |
| s5 | Every morning, Mom fixes my collar | 1.68 | F | chest, 3/4 from the lawn | Mom, Eli | PORCH: the door opens, Eli steps out; Mom bends and straightens his hoodie collar with both hands; the sprinkler arcs across the lawn | push | sprinkler + porch rail | 049 | Mom happy | F | no mouths | sprinkler sweeps; a neighbour waters roses eyes down; Mom's hands busy |
| s7 | and says the same thing. | 1.31 | M | chest, slightly low, wider: her hands and body in view (zaiyh 2026-12-20) | Mom | she smiles, about to say it, hands still on his collar | push | Eli's shoulder (soft) | 052 | Mom happy | M | no mouths | Mom breathes, tilts head |
| s8 | "Eyes down, Eli, | 1.07 | O | over Eli's shoulder, wider | Mom | Mom says it warmly, glances once at the sky and back | push | Eli's hood + backpack strap | 010 | Mom happy, talking | O | Mom talks (happy) | Mom pats his collar flat; sprinkler; neighbour |
| s8b | the sun's bright today." | 1.09 | F | chest, 3/4 front from her left (s5 side) | Mom, Eli | (zaiyh 2026-12-20: split s8) she tips his chin down with one finger; Eli turns to go | push | bush | 049 | Mom happy, talking | F | Mom talks (happy) | sprinkler; neighbour |
| s10 | At school, Mrs. Kemp | 1.12 | W | low, behind the back row | class, Kemp | CLASSROOM establishing: rows of kids heads down, Kemp at the board with the sun drawing; window light across the desks | push | chair back + backpack | 000 | - | W | no mouths | kids write; one sharpens a pencil; Kemp chalk in hand |
| s11 | teaches the same sun lesson. | 1.64 | M | chest, front | Kemp | Kemp taps the chalk sun on the board, turns to the class smiling | push | teacher-desk apple + mug | 091 | Kemp happy, talking | M | Kemp talks (scene chatter) | Kemp gestures; kids write behind |
| s12 | It's ninety-three million miles away, | 1.68 | I | chest, close on the board | Kemp's hand | her chalk underlines 93,000,000 MILES AWAY, with her face at the frame top | push | chalk tray | 056 | Kemp happy, talking | I | Kemp talks (happy) | chalk squeaks; dust |
| s13 | and it keeps us safe. | 1.51 | F | chest, low 3/4 | Kemp + class | Kemp faces the class, hands together; every kid keeps eyes down on the desk | push | Eli's desk edge, sun band on it | 091 | Kemp happy, talking | F | Kemp talks (happy) | kids nod and write without looking up |
| s14 | At nine fourteen, | 0.95 | I | eye level, on the clock | - | the wall clock: the minute hand clicks onto 9:14 | push | - | 013 | - | I | - | the second hand sweeps |
| s15 | she spills her coffee. | 1.04 | F | hip, desk height | Kemp | her elbow knocks the mug at her desk; coffee floods the papers; she gasps (same every day) | push | pencil cup | 029 | Kemp shocked | F | no mouths | the front row kids flinch, keep eyes down |
| s16 | The same paper plane | 0.97 | F | chest, 3/4 back row | S2 | a back-row kid launches a paper plane, arm follows through | pull | desk edge | 029 | - | F | no mouths | kids around him write |
| s17 | hits the same kid. | 1.31 | F | chest, side | S5 | the plane bonks the back of S5's head; he does not even turn | push | the plane's tail in frame | 052 | S5 blank | F | no mouths | S5 keeps writing; neighbours stay eyes down |
| s18 | The desk next to mine is always empty, | 1.62 | F | chest, slightly low | Eli | Eli at the window desk (sun band across it) glances at the empty desk beside him: chair tucked, dust, no bag | push | the empty desk's corner | 102 | Eli worried | F | no mouths | Eli turns his pencil; kids beyond him write |
| s19 | and nobody says why. | 1.41 | W | low, front corner | class | the room from the front: one empty desk in the middle of a full class; nobody looks at it | push | front desk + pencil cup | 000 | - | W | no mouths | kids write, turn pages; Nate doodles |
| s20 | Lunch is fish sticks, | 0.88 | W | low, by the tray cart | lunch line | CAFETERIA establishing: TODAY: FISH STICKS board, the line shuffling, tables full | push | tray cart | 000 | - | W | no mouths | line shuffles; kids eat; lunch lady serves |
| s21 | and the one on the left is always | 1.57 | M | chest, over the counter | lunch lady, Eli | the lunch lady slaps four fish sticks onto Eli's tray with tongs | push | sneeze-guard glass edge | 029 | lunch lady worried (tired) | M | no mouths | kids behind Eli wait with trays |
| s22 | burnt. | 0.62 | I | tray height | Eli's tray | the left fish stick is black; Eli's fork pokes it; his face above, out of focus | push | milk carton | 013 | Eli bored | I | - | fork pokes; trays clatter behind |
| s23 | And my best friend Nate | 1.03 | F | chest, two-shot | Nate, Eli | Nate drops into the seat opposite Eli with his tray, grinning | push | Eli's tray (soft) | 010 | Nate happy | F | Nate greets Eli (scene chatter) | Nate sits; kids eat behind |
| s24 | tells the same cow joke, | 1.12 | M | chest, front | Nate | Nate leans in, hands up, telling it | push | chocolate milk | 091 | Nate happy, talking | M | Nate talks (happy) | Nate's hands move; kids behind chew |
| s25 | and laughs before the punchline. | 1.64 | O | over Eli's shoulder | Nate | Nate cracks up, slaps the table before he finishes; Eli does not laugh | push | Eli's hair + shoulder | 010 | Nate happy, talking | O | Nate laughs (happy talk) | Nate slaps the table; a kid behind turns |
| s26 | Honestly, I thought I was stuck in a loop, | 1.88 | W | low, across the road (same as s3) | Eli + town | STREET again, the exact s3 framing: the same walkers in the same places, the same car, Eli walking | push | mailbox + hedge | 044 | - | W | no mouths | the same walkers eyes down; the same car |
| s27 | and only I knew. | 1.27 | F | chest, 3/4 front | Eli | Eli stops on the sidewalk, turns his head and watches the eyes-down walkers go by | push | lamp post | 052 | Eli worried | F | no mouths | walkers stream past him |
| s28 | So on day forty-two, | 1.14 | I | desk height | Eli's notebook | CLASSROOM: Eli draws the 42nd tally, his face above; the sun band across the page | push | pencil | 056 | Eli determined (worried) | I | - | his pencil scratches |
| s29 | I caught her coffee cup first. | 1.54 | F | chest, 3/4 | Eli, Kemp | at her desk, 9:14: her elbow swings, Eli is already there and catches the mug mid-tip | push | papers on her desk | 029 | Eli determined | F | no mouths | kids at the front look up from their work |
| s30 | Mrs. Kemp froze, | 0.75 | C | eye level, under | Kemp | her smile freezes, eyes on the cup in his hands | push | mug rim (soft) | 014 | Kemp shocked | C | no mouths | she stops breathing; hair still |
| s31 | and the whole class turned and stared. | 2.09 | W | low, behind Kemp's desk | class | every head in the room turns to Eli at the same moment (hold) | push | the mug + Eli's hands | 020 | class blank | W | no mouths | all heads turn together, then stop dead |
| s32 | Nobody blinked. | 1.08 | F | chest, along a row | S3, S4, A? | three kids in a row stare, eyes wide open, unblinking | push | desk edge | 052 | blank stares | F | no mouths | only their chests breathe |
| s33 | Then she smiled, | 0.98 | M | chest, slightly low | Kemp | her smile comes back, slow and wide | push | Eli's shoulder | 091 | Kemp happy | M | no mouths | she breathes out |
| s34 | took the cup, and poured it out herself. | 1.88 | F | chest, 3/4 | Kemp, Eli | she takes the mug from his hands and tips it over her own papers, calmly | push | pencil cup | 029 | Kemp happy | F | no mouths | the class still staring |
| s35 | Splash. | 0.73 | I | desk height | the desk | coffee splashes over the lesson papers | push | - | 013 | - | I | - | coffee runs off the desk edge |
| s36 | Let's try that again. | 1.26 | M | chest, under her eye line | Kemp | she says it sweetly, straight at Eli | push | Eli's hood (soft) | 091 | Kemp happy, talking | M | Kemp talks (happy) | she sets the empty mug down |
| s37 | They knew, all of them. | 1.64 | W | low, from the front | Eli + class | Eli small at the front; the whole class staring at him from their desks (hold) | pull | front desk | 000 | Eli shocked | W | no mouths | the class breathes in unison |
| s38 | At lunch, I grabbed Nate. | 1.32 | F | chest, two-shot | Eli, Nate | CAFETERIA: Eli grabs Nate's sleeve across the table; Nate's fork stops | push | trays | 010 | Eli worried, Nate worried | F | no mouths | kids eat and chat behind |
| s39 | Why is every day the same? | 1.43 | O | over Nate's shoulder | Eli | Eli asks it low and fast | push | Nate's curls + shoulder | 010 | Eli worried, talking | O | Eli talks (worried) | Eli grips the sleeve |
| s40 | He stared at the floor. | 1.04 | M | chest, front | Nate | Nate's smile drops; he stares down at the floor | push | chocolate milk | 052 | Nate worried | M | no mouths | Nate's hands go still |
| s41 | Please, Eli, | 0.91 | M | chest, slightly low | Nate | Nate looks up at Eli, pleading | push | Eli's tray | 052 | Nate worried, talking | M | Nate talks (worried) | Nate twists his napkin |
| s42 | just do it like yesterday. | 1.24 | O | over Eli's shoulder | Nate | Nate leans in, whispering it | push | Eli's shoulder | 010 | Nate worried, talking | O | Nate talks (worried) | kids behind keep eating, eyes down |
| s43 | Even the lunch lady | 0.88 | F | low, down the aisle | lunch lady | she comes down the aisle between the tables toward them, wiping her hands | push | table end + tray | 119 | lunch lady worried | F | no mouths | kids at the tables bow their heads as she passes |
| s44 | leaned in and whispered, | 1.25 | M | chest, two-shot | lunch lady, Eli | she bends between Eli and Nate, face close to Eli | push | milk carton | 010 | lunch lady worried | M | no mouths | Nate shrinks back |
| s45 | Eyes down, sugar. | 1.21 | C | eye level, under | lunch lady | she whispers it, eyes wet and scared | push | her hairnet edge | 014 | lunch lady worried, talking | C | lunch lady talks (worried) | she glances up at the window, then down |
| s46 | That's what Mom says. | 1.07 | M | chest, 3/4 | Eli | Eli goes still, realising | push | lunch lady's arm | 052 | Eli shocked | M | no mouths | lunch lady straightens up behind him |
| s47 | After that, everyone got weird: | 1.74 | W | low, inside the class door | Eli + class | CLASSROOM: Eli walks in; heads turn away from him one by one | push | door frame | 000 | - | W | no mouths | kids look away, whisper behind hands |
| s48 | teachers went quiet when I walked by, | 1.47 | F | chest, track | Eli, Kemp, A4 | Kemp and the teacher A4 talk by the door, stop mid-word as Eli passes between them, watch him | track | door frame | 087 | Kemp + A4 worried | T | Kemp + A4 talk, then stop | Eli walks; both teachers turn their heads after him |
| s49 | and kids slid | 0.95 | W | low, desk height | Eli + class | Eli sits; the desks round him scrape away from his, all at once, leaving a ring of floor | pull | desk legs | 047 | Eli sad | W | no mouths | desks scrape, chairs drag, kids avoid his eyes |
| s49b | their desks away. | 1.02 | F | chest, 3/4 | S6, Eli | the girl beside him drags her desk the last foot away, eyes down, and does not look back; Eli alone in the empty ring | push | her desk corner | 047 | Eli sad | F | no mouths | she drags; kids behind sit very still |
| s50 | Then I noticed the shadow | 1.05 | M | chest, slightly low | Eli | Eli alone at his desk; his eyes drop to the desk top | push | the moved-away desk | 102 | Eli worried | M | no mouths | Eli breathes; kids far off write |
| s51 | of the window on my desk. | 1.57 | I | desk height, across the top | Eli's desk | the window's sun band across the bare wood, his hand flat in it, his face above | push | notebook edge | 056 | Eli worried | I | - | dust in the light |
| s52 | Morning, | 0.56 | I | desk height, wider than s51: desk top + wall clock behind (s52-s54 one jump-cut burst) | the desk + clock | the band on the desk, the clock behind at 9:14 | push (one slow push carried across s52-s54) | - | 013 | - | I | - | dust drifts |
| s53 | lunch, | 0.46 | I | same frame as s52 | the desk + clock | jump cut: the clock at 12:05; the band exactly the same | push (continues) | - | 013 | - | I | - | dust drifts |
| s54 | last bell, | 0.79 | I | same frame | the desk + clock | jump cut: 3:00, kids' legs leaving behind; the band exactly the same | push | - | 013 | - | I | - | legs pass behind |
| s55 | it never moved, | 0.97 | M | chest, under | Eli | Eli stares at the band, frozen | push | desk edge | 052 | Eli shocked | M | no mouths | empty room behind, a chair settles |
| s56 | not once in forty-two days. | 1.66 | I | desk height | notebook | 42 tallies, the band lying across them; Eli's face above | push | pencil | 056 | Eli shocked | I | - | his finger counts the tallies |
| s57 | The sun hadn't moved. | 1.07 | W | low, past Eli to the window | Eli, the sun | Eli looks out of the window: the sun at the same spot, plain face (POV 1 of 2: his head in frame) | push | Eli's head + shoulder | 023 | Eli shocked | W | no mouths | blinds sway a little |
| s58 | And nobody in this town | 1.43 | W | low, across the road | town | STREET: the whole block, everyone eyes down, the sun at its spot | push | hedge | 044 | - | W | no mouths | walkers eyes down; guard waves the sign without looking up |
| s59 | ever looked up. | 1.01 | F | very low, looking up | crossing guard | the crossing guard, head bowed, the sun right above him | push | stop sign | 049 | guard blank | F | no mouths | guard steps into the crosswalk |
| s60 | They weren't against me, | 1.07 | M | chest, 3/4 | Mom | PORCH: Mom watering plants, eyes down, the smile gone | push | porch rail | 052 | Mom sad | M | no mouths | Mom pours; sprinkler |
| s61 | they were scared. | 0.94 | F | chest, front | orange man | his eyes flick up toward the sky and snap back down, hands shaking on the crate | push | oranges | 052 | man worried | F | no mouths | walkers pass behind |
| s62 | Behind the gym, | 0.85 | W | low, from the fence | Nate | BEHIND THE GYM establishing: brick wall, GYM STAFF ONLY, Nate alone against the wall | push | fence bars | 130 | Nate worried | W | no mouths | AC fan spins; Nate kicks at the ground |
| s63 | I asked Nate one more time. | 1.58 | F | chest, two-shot | Eli, Nate | Eli walks up to Nate at the wall and stops in front of him | push | AC unit | 010 | Eli determined, Nate worried | F | no mouths | Eli steps; Nate presses back to the wall |
| s64 | He was shaking. | 0.74 | F | chest, front | Nate | Nate trembling, hands balled | push | Eli's shoulder (soft) | 052 | Nate worried | F | no mouths | Nate shakes (small fast arm/head jitter) |
| s65 | It likes this day. | 1.1 | O | over Eli's shoulder | Nate | Nate whispers, eyes on the ground | push | Eli's shoulder | 010 | Nate worried, talking | O | Nate talks (worried) | Nate shakes |
| s66 | Do it right, and it stays happy. | 1.66 | C | eye level, under | Nate | Nate's eyes dart toward the sky's edge and back down | push | brick (soft) | 014 | Nate worried, talking | C | Nate talks (worried) | Nate shakes |
| s67 | What about the kid who sat next to me? | 1.66 | O | over Nate's shoulder | Eli | Eli asks, steady | push | Nate's curls | 010 | Eli worried, talking | O | Eli talks (worried) | Eli leans in |
| s68 | He looked up. | 0.86 | C | eye level, under | Nate | Nate whispers it, tears | push | - | 014 | Nate sad, talking | C | Nate talks (sad) | Nate's chin trembles |
| s69 | Nate pointed at the sky, | 1.27 | F | low, looking up | Nate | his arm rises slowly and points straight up | push | AC unit | 049 | Nate sad | F | no mouths | Eli watches the hand |
| s70 | then pulled his hand back like it burned. | 1.57 | F | chest, 3/4 | Nate | he snaps the hand back and clutches it to his chest | push | Eli's arm | 047 | Nate shocked | F | no mouths | Eli flinches |
| s71 | Next morning, | 1.31 | F | chest, 3/4 from the lawn (same as s5) | Eli, Mom | PORCH: the exact s5 framing; the door opens, Eli steps out, Mom behind him | push | sprinkler + porch rail | 049 | - | F | no mouths | the same neighbour waters the same roses |
| s72 | Mom's hands shook on my collar, | 1.38 | I | chest, close | Mom's hands, Eli | her hands tremble fixing his collar, his chin above | push | collar | 056 | Eli sad | I | - | her fingers fumble the fold |
| s73 | and her eyes were red. | 1.46 | C | eye level, under | Mom | Mom's eyes red and wet, trying to smile | push | Eli's hood (soft) | 014 | Mom sad (sad2) | C | no mouths | she sniffs, breath shaky |
| s74 | She'd been doing this a lot longer than me. | 1.86 | O | over Mom's shoulder | Eli | Eli looks at her, understanding (hold) | push | Mom's hair | 010 | Eli sad | O | no mouths | Mom smooths the collar flat |
| s75 | Eyes down, Eli. | 1.09 | M | chest, slightly low | Mom | she says it, voice breaking | push | Eli's shoulder | 052 | Mom sad, talking | M | Mom talks (sad) | Mom's hands drop |
| s76 | Outside, the man dropped his orange, | 1.67 | F | hip, low 3/4 (s2's side) | orange man, Eli | STREET: the orange slips from the man's hand; Eli is right there and does not reach | push | crate corner | 049 | man worried | F | no mouths | walkers pass eyes down |
| s77 | and I let it roll. | 1.8 | F | ground level, low | Eli | the orange rolls past Eli's sneakers toward the lens and into the road; Eli stands still | push | the curb | 049 | Eli determined | F | no mouths | walkers step around him |
| s78 | I stopped dead in the street. | 1.36 | F | chest, front, in the road | Eli | Eli walks to the middle of the road and stops dead; walkers flow round him | push | the rolling orange | 049 | Eli determined | F | no mouths | walkers part around him, eyes down |
| s79 | And I looked up. | 1.94 | M | low, under his chin | Eli | slowly he lifts his chin; sunlight floods his face (hold) | push | - | 052 | Eli worried -> shocked | M | no mouths | walkers freeze mid-step around him |
| s80 | The sun was right | 1.1 | W | very low, behind Eli | Eli, the sun | over the back of Eli's head: the sun at its exact spot over the roofs (POV 2 of 2) | push | Eli's head | 023 | - | W | no mouths | walkers frozen, eyes down |
| s81 | where it always was. | 1.84 | C | the sky, low over the roof edge | the sun | the sun, plain face, a slow push in | push | roof edge | 004 | sun plain | C | - | heat shimmer |
| s82 | Then, slowly, | 1.5 | M | low, under his chin | Eli | Eli staring straight up, not breathing; white light flickers on his face | push | - | 052 | Eli shocked | M | no mouths | walkers frozen round him, eyes down |
| s83 | it smiled. | 1.12 | C | the sky, tight on the face | the sun | the toothy horror grin crossfades in (0.6 s) | push | - | 014 | sun GRIN | C | - | light flickers |
| s84 | Wide, | 0.42 | C | the sky, jump cut closer | the sun | jump-cut closer: the grin stretches wider | push | - | 014 | sun GRIN wide | C | - | - |
| s85 | like it had been waiting for me. | 2.16 | C | eye level, under | Eli | Eli frozen, face lit white, eyes wide (hold) | push | - | 014 | Eli shocked2 | C | no mouths | his chest heaves |
| s86 | Crack. | 0.88 | W | low, the sky over the street | the sky | a white crack line bursts across the blue from beside the sun | push | rooftops | 023 | - | W | - | birds scatter |
| s87 | A line ran across the sky | 1.54 | W | low, street + sky | town | the crack races across the sky over the whole block | push | lamp post | 023 | - | W | - | walkers frozen, eyes down |
| s88 | like a broken window, then another. | 1.86 | W | low, looking up | the sky | a second crack; the sky looks like a smashed window pane | push | roof edge | 023 | - | W | - | dust shakes off roofs |
| s89 | Pieces of sky | 1.26 | W | low, street level | the street | blue glass shards drop out of the sky toward the street | push | car roof | 023 | - | W | - | walkers crouch, still eyes down |
| s90 | fell like glass. | 1.62 | F | chest, 3/4 | orange man | a shard smashes on the road beside the orange man, spraying glints | push | crates | 047 | man shocked | F | no mouths | he ducks behind the crates |
| s91 | The street split | 0.88 | I | ground level | Eli's sneakers | the road cracks open between Eli's feet | push | crack edge | 013 | - | I | - | debris jumps |
| s92 | under my feet. | 1.44 | W | low, down the road | Eli | the crack tears away down the street from him, fast | pull | road surface | 033 | Eli shocked2 | W | no mouths | cars rock; walkers stumble |
| s93 | All down the block, | 1.28 | W | low, across the road | town | everyone stopped, the cracked sky above them | push | hedge | 044 | - | W | no mouths | people stand frozen, then begin to lift their heads |
| s94 | people looked up | 0.7 | F | chest, front | Mom | on the porch Mom lifts her face to the sky | push | porch rail | 052 | Mom shocked | F | no mouths | she drops the watering can |
| s95 | for the first time. | 2.04 | W | low, in the crowd | town | the whole street, every face turned up to the grinning sun (hold) | push | a walker's shoulder | 020 | all faces up | W | no mouths | heads tilt up one after another |
| s96 | Mrs. Kemp was wrong. | 2.17 | F | low, at the school front | Kemp | Kemp in the school doorway, chalk slipping from her fingers, looking up (hold) | push | school sign | 049 | Kemp shocked | F | no mouths | kids behind her look up too |
| s97 | It was never ninety-three | 1.22 | W | very low, from the road | Eli + the sun | Eli tiny in the cracked street; the grinning sun huge and low, far too close | push | road crack | 023 | sun GRIN | W | - | shards still falling |
| s98 | million miles away. | 2.52 | C | the sky | the sun | the grin fills the frame and keeps coming; cut to black on the last frame (hold) | push | - | 136 | sun GRIN | C | - | the cracks spread round it |

## Counted on paper
`plan_count.py --write` (2026-12-19): 96 shots, 127.2 s; median 1.27 s (<= 1.3), longest 2.52 s (s98, the last hold);
mix W 22 / F 30 / M 18 / I 12 / C 10 (+ 7 over-the-shoulder, Old Souls 5%); over 3 s: none; same setup 3 in a row: none.
- Its "no-face inserts over 1 s" list (s12, s28, s51, s56, s72) are inserts WITH a face in frame (Kemp at the top of
  s12, Eli above his desk/notebook in s28/s51/s56, his chin over Mom's hands in s72): the cookbook's insert type
  "with a face". Every insert without a face is under 1 s (s14, s22, s35, s52-s54, s91).
- Hook: 0-2.6 s is one sentence in one place (the market), the orange already falling in frame 0, camera pushing.
  3-10 s runs 2.3 / 1.7 / 1.3 / 2.2 s (one shot per clause, no slideshow).
- POV: 2 (s57 through the window, s80 behind Eli), both with his head in frame. Close-ups on the peaks only:
  Kemp froze, the lunch lady's whisper, Nate's two lines, Mom's red eyes, the sun's smile, Eli's face, the last frame.
- Each set opens with a wide: street s3, porch s5 (full, the house behind), class s10, cafeteria s20, gym s62.

## Question for zaiyh (cast, stage 4 rule)
"One of zaiyh's main characters appears in every video" (lessons 2026-12-09); `assets/main_character/` was never made,
and no earlier video had one. My pick: make Eli the recurring main character from now on (save his avatar spec to
`assets/main_character/`). Or name the character you want in this video.
