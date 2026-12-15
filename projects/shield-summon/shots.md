# Never Catch The Princess 👑 : shot plan v1 (paper, 2026-12-15, for plan_yes)

Script approved ("That is the final script."). Voice: Adam - Dominant, Firm (v4), locked C2 pitch. Seconds come from
words.json by plan_count once the voice is aligned. Camera: library/camera/OSCam.lua. Actions: library/actions/R6Actions.lua.

## Sets (each a whole world; colour arc: bright + cool at the summoning -> dark + warm in the cell)
| set | what it is | light |
|---|---|---|
| STREET | 1 s "before": a modern street, Theo walking home in his hoodie, the pavement flashes white | grey afternoon |
| THRONE | THE hook set, biggest + most detailed: long hall, glowing summoning circle on the floor, 4 heroes in a row with weapons, throne on a tall dais, the King, Vera beside him, knights lining the aisle (kneel on cue), maids, columns, banners, chandeliers, red carpet. Tall windows behind the throne show the danger: burning villages + smoke on the horizon (zaiyh: "emphasize in the background too") | bright cool daylight through windows; circle glow; fire orange on the horizon |
| GUESTROOM | Theo's castle room / dining corner: bed, table with soup, Vera sewing his sleeve, window onto the town | warm candle-free lamp light (no strong light near white) |
| STAIRS | spiral tower stairs + long upper hall: torches, rugs, portraits, arrow-slit windows; the empty hall Vera checks both ways | dusk orange through slits, torches |
| GATE/TOWN | castle gatehouse and the town street: townhouses, market stalls, carts, crowd throwing rotten fruit, guards dragging Theo | overcast, cold |
| CELL | stone dungeon cell: bars, straw, chain, one torch down the corridor; the back wall cracks open onto stars | dark, warm torch; then cold starlight |
| VOID | the open wall: stars, silence, deep space beyond the cell | starlight, blue/violet |

Lighting (zaiyh: every set its own lighting): each set above gets its own Studio mood in `studio/SSMoods.lua` and its own
recorder grade in `studio/setgrade.json`, tuned on that set's raw frames. Story variants are their own moods:
`stairsfb` / `thronecold` (the replays in the cell, drained), `cellvoid` (cell after the wall opens: cold starlight).

## Clues (seen on screen before the reveal)
1. The shield's gem glows faintly whenever Theo is alone ("it hummed"): planted in GUESTROOM, paid off in CELL.
2. Vera checks the hall both ways before she "trips" (STAIRS): replayed in CELL when he works it out.
3. Torn sleeve: Vera sews HIS torn sleeve (GUESTROOM); later she holds HER ripped sleeve (STAIRS).
Motive stays unsolved on purpose (zaiyh): no shot hints at why.

## Must not change (approved)
Script words; title; opens on the summoning: 4 heroes lined up, weapons in hand, huge detailed throne room with knights
and maids; save-the-world stakes in the King's line AND in the background; music "Fallen Down (but more comforting)";
her motive left open; last word his "Yes." with angry, determined eyes.

## What each Old Souls clip does (first / middle / last frame read from out/shield-summon/clipsheet/, moves from index.md)
Every row's `clip` points here. Frames at 30 fps; "cut" = the last frame is already the next shot.
| clip | what I see | measured move | what we copy |
|---|---|---|---|
| 000 | 0.0 s lens low among crib rails, tilted (roll -11), moves through the nursery to two babies under a glow; 1.6 s | pull 12%, pan R 0.28w | THRONE s1/s5: lens low behind knights/carpet, moving through a packed room to the heroes |
| 004 | 0-1.5 s glowing ring + sparkles over one crib, push straight in on the baby | push 27%, tilt down 0.11h | the gem/space inserts s13, s54b, s61: one glowing subject, push |
| 010 | 0-1.0 s two kids waist-up behind the cribs, lens at crib height, wall frames behind; last frame cuts to a dad | push 53%, pan R 0.20w | two-shots s18, s21, s24, s42: chest-height pair, foreground object low |
| 013 | 0-1.1 s a clock + birth card fill the frame, nearly static; cut to the girl | push 11% | prop inserts s11, s46b, s32: the object big and readable |
| 014 | 0.0-0.8 s girl big in frame, shocked mouth, party lights + cake behind, hair edge in foreground | push 35%, pan R 0.13w | close-ups s25, s34, s40, s50, s51, s64, s65: face big, set lit behind |
| 020 | 0.4 s crowd of reporters packed tight, heads + raised arms, all moving | push 11% | s19 knights kneeling, s45 crowd throwing fruit: packed bodies moving |
| 023 | 0.9 s rocket on the pad, lens low, it begins to lift with smoke | push 12%, tilt up 0.09h | s16 window view of burning villages, s57 the star field: one wide that says where |
| 029 | 1.1 s astronaut full figure among machine parts, foreground clutter | push 8% | weapon shots s7-s9, s66: busy hands with the object, clutter near lens |
| 033 | 2.7 s astronaut tumbling by a ship in space, fast move with roll | pull 8%, tilt up 0.18h, roll -10 | s33 the catch, s56 the wall opening: a fast move on the action |
| 044 | 1.2 s plaza with SPACE CENTER sign + small figures, ends inside on a ring | push 19%, pan R 0.10w | s14, s41 the King on the dais, s44 the town: place + people, lens low |
| 047 | 1.0 s two characters jostled under a spinning ring, faces mid-shout | pull 13% | s31 the trip, s36 guards running: chaos framed full figure |
| 049 | 1.8 s man full figure in a park, push to his face, cut to the building | push 58%, pan R 0.22w | s2, s4, s6: full figure, set behind, strong push |
| 052 | 0.8 s angry boy waist-up, building behind, lens slightly under his eyes | push 21% | every M emotion shot (s3, s17, s28, s37, s60, s62...) |
| 055 | 2.0 s boy goes onto a night roof past a lit door, blue night | pull 26%, pan R 0.36w | s52 Theo alone in the cell, s58 silhouette in the opening |
| 056 | 1.5 s a watch held up to the lens, face behind it, then cut | push 30% | s22/s37b hands + sleeve: the object with the face behind |
| 087 | 0.9 s boy walks through a doorway toward the lens, light behind | push 12%, pan R 0.10w | s20 Vera down the steps, s43 the gate, s46 into the cell |
| 091 | 0.9 s man behind a desk waist-up, window + rocket model behind | push 37% | s15 the King talking |
| 102 | 1.6 s boy seated, desk + office props crowding the frame edge | push 9% | s12, s23, s47, s53, s54: seated Theo, props at the frame edge |
| 113 | 3.5 s a man pulls a lever by a round door, cold steel; cut to a corridor | push 64%, tilt down 0.25h | s27 climbing the tower stairs: strong push up a tight space |
| 119 | 1.0 s two characters through a round door, depth through the frame | push 21%, shake 2.1 | s26 walking the castle hall |
| 130 | 1.6 s CHAMBER 1 sign over the set, a figure turns; cut to a door | push 14%, pan R 0.17w | s30 the empty hall (torches/banner carry the wide) |
| 136 | 2.8 s crying man fills the frame, tears, red light behind | push 7%, roll +5 | s67 "Yes.": the one peak close-up, held |

## Shot table
Camera recipes from the shot cookbook (`library/camera/README.md`): faces at ~47% from the top in every type (within 5%),
roll capped at 1.5, `still = true` on ~1 in 6 shots, OTS at fov 38, people in `avoid` for wides. Placed with OSCam after plan_yes.

| shot | words | s | size | lens / angle | who | WHAT THEY DO | move | foreground | clip | face | cookbook |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s1 | I got summoned | 1.15 | W | low, behind heroes | 4 heroes, knights, maids | THRONE: the 4 heroes already stand in a row inside the circle, weapons in hand; the circle flares white under them; knights line the aisle; smoke on the horizon in the windows | push | knight shoulder | 000 | Theo shocked | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s2 | to this world as a hero. | 1.57 | F | chest, 3/4 front | 4 heroes | circle light fades; Theo at the end of the row blinks, looks round the hall | push | candle stand | 049 | Theo shocked | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s3 | Or so I thought. | 1.19 | M | chest, slightly low | Theo | glances down at his small shield, swallows | push | Sword hero's arm | 052 | Theo worried | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s4 | One second I was walking home from school. | 2.01 | W | hip, side track | Theo | STREET: walks home with backpack; the pavement flashes white under him | track | lamp post | 049 | Theo neutral | travel: OSCam travel, aim 4.1 |
| s5 | The next, I was standing in a giant throne room | 2.3 | W | low, centre aisle | all | THRONE establishing: the huge hall, 4 heroes small in the circle, throne high on the dais, chandeliers | pull | carpet edge + knight | 000 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s6 | with three other guys. | 1.16 | F | chest, 3/4 | Sword, Spear, Bow | the three stand tall, confident, look round | push | banner | 049 | heroes proud | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s7 | They held a sword, a spear | 1.46 | M | chest | Sword, Spear | Sword hero lifts the sword, whip across to the Spear hero spinning his spear | whip | - | 029 | proud | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s9 | and a bow. | 1.11 | F | chest, 3/4 | Bow | Bow hero draws the string and smirks, the others behind him | push | - | 049 | proud | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s10 | I held a shield. | 1.24 | M | chest, slightly low | Theo | lifts a small round wooden shield, green gem in the middle; his hoodie sleeve is torn at the elbow (clue 3 planted) | push | Bow hero's shoulder | 052 | Theo unsure | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s11 | Just a shield. | 0.88 | I | over shield | - | the plain shield in his hands, gem dull | push | his fingers | 013 | - | insert: CFrame subject, aim 4.5, push 0.09 (check by eye) |
| s12 | Sometimes, when I was alone, | 1.76 | W | low, room corner | Theo | GUESTROOM night: the whole room, Theo small and alone on the bed, shield on his knees | push | bedpost | 102 | Theo sad | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s13 | it hummed. | 0.84 | I | over shield | - | the gem glows faintly, a soft pulse (clue 1) | push | blanket fold | 004 | - | insert: CFrame subject, aim 4.5, push 0.09 (check by eye) |
| s14 | An old king stood over us. | 1.69 | F | low, looking up | King, Vera | THRONE: King on the dais, Vera standing beside the throne; the tall windows behind them show burning villages | pull | dais step | 044 | King stern | full: OSCam.push size "full", aim 4.45, push 0.12 (as pull) |
| s15 | "Welcome, heroes." | 1.3 | M | chest, low | King | spreads his arms, talking | push | throne arm | 091 | King warm, talking | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s16 | "Monsters burn a new village every night. | 1.98 | W | through window | King (back) | over the King's shoulder out of the window: villages burning, black smoke on the hills | push | the King's silhouette | 023 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s17 | You four are the only ones | 1.78 | M | chest | King | points down at the four heroes, talking | push | Vera's shoulder | 052 | King grave, talking | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s18 | who can save our world." | 1.51 | F | over King's shoulder | 4 heroes | the four look up at him, the circle at their feet | push | King's cape | 010 | heroes awed | ots: OSCam.ots fov 38, aim 4.3, push 0.09 |
| s19 | Then every knight in the room knelt to us. | 2.26 | W | low, down the aisle | knights, maids | knights kneel in a wave down the aisle, maids curtsy (hold) | push | kneeling knight | 020 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s20 | His daughter, Princess Vera, | 1.35 | F | chest, 3/4 | Vera | walks down the dais steps in her gown past the kneeling knights | track | kneeling knight | 087 | Vera happy | travel: OSCam travel, aim 4.1 |
| s21 | came straight to me. | 1.07 | F | chest, two-shot | Vera, Theo | stops in front of Theo, smiles; he looks away, shy | push | Spear hero's arm | 010 | Vera happy, Theo shy | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s22 | She fixed my torn sleeve. | 1.43 | M | chest, two-shot | Vera, Theo | GUESTROOM: Vera sews the tear in his hoodie sleeve, he watches her (clue 3) | push | sewing basket | 056 | Vera happy, Theo shy | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s23 | She brought me soup. | 0.93 | I | table height | Vera's hands | her hands set a steaming bowl down on the table (the soup he remembers in s63) | push | table edge + bread | 013 | - | insert: CFrame subject, aim 4.5, push 0.09 (check by eye) |
| s24 | She laughed at my bad jokes. | 1.61 | M | chest, two-shot | Vera, Theo | Vera laughs, hand to mouth; Theo grins | push | bowl | 010 | Vera laughing, Theo happy | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s25 | Honestly, nobody had been that nice to me in years. | 2.7 | C | eye level, slightly low | Theo | close: soft smile, wet eyes (hold) | push | - | 014 | Theo happy-sad | close: OSCam.push size "close", aim 4.3, dist 5, push 0.35 |
| s26 | On the third night, she showed me the castle. | 2.09 | W | hip, tracking | Vera, Theo | STAIRS hall at dusk: they walk past portraits, Vera points | pull | pillar | 119 | Vera happy, Theo happy | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s27 | Halfway up the tower stairs, | 1.42 | F | low, up the stairs | Vera, Theo | climbing the spiral stairs, Vera ahead | push | stair rail | 113 | Vera neutral | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s28 | she stopped and checked the hall. | 1.42 | M | chest | Vera | stops; turns her head left down the hall (clue 2) | push | torch bracket | 052 | Vera cold | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s29 | Both ways. | 0.74 | W | hall height | Vera | Vera small at the top of the long hall, turns her head right | push | torch bracket | 052 | Vera cold | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s30 | Empty. | 0.54 | W | hall height | - | the long upper hall, torches, nobody | push | rug edge | 130 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s31 | Then she tripped. | 0.67 | F | low, 3/4 | Vera | pitches forward off the step (fast, 12-20 frames) | whip | stair edge | 047 | Vera fake-scared | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s32 | I dropped my shield | 1.13 | F | low, 3/4 | Theo | Theo lets the shield fall and lunges forward | push | step | 013 | Theo shocked | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s33 | and caught her. | 0.87 | F | chest, 3/4 | Theo, Vera | Theo catches her in both arms; behind his back her own hand yanks her sleeve on the rail and tears it (clue 3) | whip | rail | 033 | Theo shocked | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s34 | For one second, she smiled up at me. | 2.22 | C | over Theo's shoulder | Vera | in his arms she smiles up, small and sly (hold) | push | Theo's arm | 014 | Vera sly smile | ots: OSCam.ots fov 38, aim 4.3, push 0.09 |
| s35 | Then she screamed. | 1.14 | F | chest | Vera, Theo | she shoves away from him, screaming | push | - | 052 | Vera screaming, Theo shocked | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s36 | Guards came running. | 0.96 | W | low, up the hall | guards | guards pour round the corner toward them | push | pillar | 047 | guards angry | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s37 | She was crying, | 0.73 | M | chest | Vera | kneels, crying into her hands | push | guard's leg | 052 | Vera crying | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s37b | holding her ripped sleeve. | 1.29 | M | chest, low | Vera | lifts her face, crying, clutching the ripped sleeve to her chest (clue 3) | push | gown fold | 056 | Vera crying | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s38 | "He grabbed me!" | 1.19 | F | behind the guard | Vera | two-shot past a guard: Vera points at Theo, sobbing; Theo frozen | push | guard's arm | 010 | Vera crying, talking | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s39 | "I caught you. | 0.95 | M | chest | Theo | hands up, pleading, talking | push | guard's spear | 052 | Theo shocked, talking | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s40 | You fell." | 0.67 | M | chest | Theo | close: desperate, talking | push | - | 014 | Theo desperate, talking | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s41 | The king didn't even ask. | 1.44 | F | low, looking up | King, Theo | THRONE: Theo on his knees held by guards; the King turns his back | pull | guard | 044 | King cold, Theo sad | full: OSCam.push size "full", aim 4.45, push 0.12 (as pull) |
| s42 | The other three heroes looked at the floor. | 1.76 | F | chest, 3/4 | Sword, Spear, Bow | the three look down, away from him | push | column | 010 | heroes ashamed | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s43 | They dragged me out the gate | 1.1 | W | low, gatehouse | guards, Theo | GATE: guards drag Theo under the portcullis; he clutches his shield | track | portcullis | 087 | Theo sad | travel: OSCam travel, aim 4.1 |
| s44 | and through the town. | 1.09 | W | hip, street | crowd, Theo | TOWN street packed with people jeering, stalls, carts | pull | market stall | 044 | crowd angry | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s45 | People threw rotten fruit at me. | 1.7 | F | chest, 3/4 | Theo, crowd | fruit splats on his hoodie, he flinches | push | thrown tomato | 020 | Theo crying | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s46 | Then they locked me | 0.72 | W | low, down the corridor | Theo, guard | CELL establishing: the dungeon corridor, guards shove Theo into the last cell | push | bars | 087 | Theo sad | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s46b | in a cell. | 1.28 | F | outside the bars | Theo | the barred door slams in front of his face; a guard tosses his shield in through the bars | push | bars | 013 | Theo sad | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s47 | That's when I got it. | 1.6 | M | chest, low | Theo | sitting against the wall, eyes widen | push | straw | 102 | Theo shocked | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s48 | She checked that hall | 1.26 | M | chest | Vera | replay: Vera looking both ways (cold blue tint) | push | torch bracket | 052 | Vera cold | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s49 | before she fell. | 1.44 | F | low, 3/4 | Vera | replay: the 'trip' | push | stair edge | 047 | Vera fake-scared | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s50 | She didn't trip. | 1.42 | C | eye level | Theo | close: realisation, jaw tight | push | - | 014 | Theo shocked | close: OSCam.push size "close", aim 4.3, dist 5, push 0.35 |
| s51 | She picked me. | 1.45 | M | chest | Vera | replay: her sly smile in his arms | push | Theo's arm | 014 | Vera sly smile | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s52 | I still don't know why. | 1.88 | W | low, corridor | Theo | Theo small in the dark cell, torch down the corridor (hold) | pull | bars | 055 | Theo sad | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s53 | I sat in the dark for hours, | 1.37 | F | floor, 3/4 | Theo | hugs his knees, torch flicker | push | chain | 102 | Theo sad | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s54 | until my shield | 0.95 | F | floor, 3/4 | Theo | lifts his head toward the shield beside him | push | chain | 102 | Theo sad | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s54b | started to hum. | 1.01 | I | over shield | - | the gem glows, brighter each pulse (clue 1 paid) | push | straw | 004 | - | insert: CFrame subject, aim 4.5, push 0.09 (check by eye) |
| s55 | The gem in the middle cracked, | 1.18 | M | chest, low | Theo | the gem on his knees cracks, light spills up over his face | push | - | 004 | Theo shocked | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s56 | and the wall behind me opened. | 1.92 | W | low, 3/4 behind Theo | Theo | the back wall splits, stones fall away, starlight floods in | whip | bars | 033 | Theo shocked | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s57 | Stars. | 0.76 | W | through the opening | - | VOID: an endless star field | pull | broken stone edge | 023 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s58 | Silence. | 0.74 | F | behind Theo | Theo | Theo silhouetted in the opening | push | rubble | 055 | - | full: OSCam.push size "full", aim 4.45, push 0.12 |
| s59 | Nothing but space. | 1.24 | W | wide, behind | Theo | deep space, the cell a tiny box of light behind him | pull | - | 000 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 (as pull) |
| s60 | A calm, old voice came out of it. | 2.16 | F | chest, low | Theo | looks up into the stars, lit blue | pull | stone edge | 052 | Theo awed | full: OSCam.push size "full", aim 4.45, push 0.12 (as pull) |
| s61 | "They took everything from you. | 1.86 | W | through the opening | Theo (back) | past Theo's back: the stars pulse with the words, a faint glow gathers | push | Theo's back, low in frame | 004 | - | wide: OSCam.wide / push size "wide", aim 5.0 (3.35 in a room), push 0.05 |
| s62 | Do you want revenge?" | 1.38 | M | chest | Theo | his face hardens (hold) | push | - | 052 | Theo sad -> angry | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s63 | I thought about her soup. | 1.39 | M | chest | Theo | eyes down, remembering; soup steam faintly over the shot | push | stone edge | 013 | Theo sad | waist: OSCam.push size "waist", aim 4.3, push 0.18 |
| s64 | Her laugh. | 0.65 | C | chest | Vera | flash: Vera laughing | push | - | 014 | Vera laughing | close: OSCam.push size "close", aim 4.3, dist 5, push 0.35 |
| s65 | Her scream. | 0.69 | C | chest | Vera | flash: Vera screaming | push | - | 014 | Vera screaming | close: OSCam.push size "close", aim 4.3, dist 5, push 0.35 |
| s66 | I picked up my shield. | 2.06 | F | low, looking up | Theo | stands, grips the shield, the cracked gem blazes | pull | rubble | 029 | Theo angry | full: OSCam.push size "full", aim 4.45, push 0.12 (as pull) |
| s67 | "Yes." | 2.32 | C | eye level | Theo | close: angry, determined eyes, gem light on his face (hold to the end) | push | - | 136 | Theo angry-determined, talking | close: OSCam.push size "close", aim 4.3, dist 5, push 0.35 |
