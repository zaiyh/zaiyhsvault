# Movement round, s1-s10 (2026-12-31)

zaiyh: "The movement could be a lot more detailed [...] show like the fluidity movement of Old Souls and the rest of his stuff." Cameras stay as they are.

## What his movement does (hexed, ghost and skins read frame by frame, 23 rows; pictures only on the PC, `out/scaredy-cat/motion/`)
1. **The face goes first.** Eyes or mouth change 1-2 frames before the head; the head turns in about 5 frames; the hair swings in after it (Kit turning, skins 46.7 s).
2. **An arm dips before it rises**, gets there in about 4 frames, then creeps on and never locks (the coin, ghost 99.2 s).
3. **Body and arm do not arrive together.** The slide on the ice: arm up first, the whole body tilts after it, both come back at different times (ghost 142.3 s).
4. **One clear action per shot, small drift round it.** Many of his shots have people nearly still. More detail is not more waving.
5. **Faces change often**: a talking mouth every 2-4 frames, a blink, a tear or a sweat drop on top.
6. **Something answers the action**: sparks, hair, a second person, a crowd that moves by itself.
His files are 60 pictures a second (90% of the frames are new); ours are 30, zaiyh's choice of 2026-12-11. Part of "fluid" may be that. Not changed.

## Why ours looked stiff
One smooth curve moved every joint of a pose at once, `sin()` filled the rest, and the pose was then held.

## The tool
`flow()` and `trail()` in `studio/acting.luau`: a list of beats per joint, each with a wind-up, a swing past the mark and its own delay. Pure function of time.

## Plan per shot
| shot | the one action | goes first | follows | answers it |
|---|---|---|---|---|
| s1 | neighbour waves at a man who cannot wave back | her head finds him | arm dips, then waves; the wave dies when she sees the ice | the wasp swerves round his nose |
| s2 | dog scares the postman | his eyes, then head, find the dog | bag arm drops, chest back, arms up late, one foot catches him | letters leave the hand he throws up; dog lands with a dip |
| s3 | the frost climbs | hands try to shake it off, one stops, then the other | shoulders, then only the eyes still move | last letters land |
| s4 | the hat, the laugh, the ice bursts | his head thaws and laughs first | body, arms one after the other, he points | girl folds up laughing, dog tilts its head |
| s5 | the wasp lands on his nose | pupils | head stops, can tips late, shoulders rise, arm winds up | water spills, hat brim lags |
| s6 | nobody comes | - (he is ice) | sprinkler sweeps, flowers bend when the water passes | wasp |
| s7 | the bird lands on his hand | bird's head | body dips on landing, wings settle, it sings with its chest | flowers |
| s8 | three jokes fail | each stops at a different moment, eyes first | shoulders drop, then arms, then the prop | fish slides off, book sinks |
| s9 | capes come out down the row | the near mother shakes hers out | cloth swings after the hands, the child reaches | the next door starts a beat later |
| s10 | she pats the big dog | she looks at it before the hand goes | hand dips, pats twice, body leans in after | dog lowers its head into the hand, then wags |

## Shoes (2026-12-31, after "the character sliding around")
The study missed it: poses were compared, feet were not. `at()` turns and leans a body about its middle, so the shoes skate. Now everybody in s1-s10 stands on footprints (`plant`, `tread`, `walk` in `studio/acting.luau`) and `studio/feet.py` measures the slide: up to 7.1 studs before, .34 or less after. The rest of the video (s11 on) still uses `at()`: same change, scene by scene.

## The bridge rescue, s73-s86 (2026-12-31; stills and numbers only, not seen in motion, not seen by zaiyh)
Slide is the worst shoe in the shot, from `studio/feet.py`. Sheets: `out/scaredy-cat/look/s73_s76.jpg`, `s77_s81.jpg`, `s82_s84.jpg`, `s85_s86.jpg`.

| shot | what moves | weak | slide |
|---|---|---|---|
| s73 | only the bag: it swings and twists on its strap and dies down; she is ice | very still by design | 0 |
| s74 | her pupils jump twice to where he will come from, shake, drop to her hands; a tear wells, breath | head is ice, all acting is in the eyes | 0 |
| s75 | two heaves, hips back, strap shakes, bag falls, his shoes shoot out and he lands on his knees, looks up | his shoes skid on purpose | .97, on purpose |
| s76 | on the bag he throws the cape over her head, it whips round, two tugs on the knot | the cloth hides him for about .2 s; his face is mostly turned to her | .08 |
| s77 | he waits, shakes her three times, his face falls and turns to the lens | his hair covers his face until the turn | .02 |
| s78 | head hangs, snaps to the train, feet step round, one step back, arm up against the light | | .18 |
| s79 | hen: four steps, elbow flaps, pecking head, holds the last pose shaking, arms sink | an arm cuts across his mouth at the start | .01 |
| s80 | the tear runs and stops, cape | .6 s, nothing else can move | 0 |
| s81 | the 8 nearest kids laugh at her, each its own way (fold, point, belly, slap), one after another, faces to the lens; 24 behind keep the goat horns; he butts back, then folds up laughing. Lens lower and aimed higher: less floor, slides 10 studs | still a good strip of floor; the pointing arm is foreshortened | .03 |
| s82 | knees give, hands catch him, three uneven sobs, the wet face comes up | his face is hidden until 1.3 s | .01 |
| s83 | eyes shut, head ducks, hands over his ears, the sound costs him a step | tiny, his hair shades his face | .17 |
| s84 | head up, arms dip then fly open, he steps in, the other foot catches up | his face is never seen; his face and arm glow white for about .2 s near the start, and he is cut by the left edge there | .15 |
| s85 | he looks for a cape on his own shoulder, head snaps to the light, one foot gives and he sags | seen from behind | .14 |
| s85b | arms stop dead, body runs into them, he wrenches left and right, frost climbs, he stares | | .06 |
| s86 | eyes: his arms, hers, his, hers; the head follows the second time, breath in, a small smile | body still on purpose | 0 |

Open after `record.py --check-only` (frames 3216-3985): `zfight` fails on SET_SCHOOL (the catalog school, s81), `camera_move` fails on s77 (card says slide R, measured side -2%). Cameras were left as they were; turning the aim of s77 from `V(-.2, 3.7, .6)` -> `V(0, 3.7, .6)` to `V(-.3, 3.7, .6)` -> `V(.1, 3.7, .6)` should give the slide (not tried).

## The rescue relit and the brother turned to the lens (2027-01-01)

zaiyh said yes to fixing "the bridge's light and the brother's face". Side by side with the reference showed two faults: the light was even, and he stood with his back to us.
- **Light:** `hush()` in `acting.luau`, called last in the set-up of s73-s86 (not s81): moon and fills down to about a third, one small spotlight fixed to each head (range 9, angle 42) that dies before the body, the dark tinted blue by the ambient colour and a little haze, engine lamp and its light down by a third. Darkening by ambient alone made near-black go from 17 to 23%; the blue tint brought it back to 18%.
- **Staging:** two people who face each other are both cheated about 25-30 degrees toward the lens, and the head adds the rest (s77, s82, s84, s85). s82 is seen from her other side.
- **Feet:** sleepers are 1.1 deep, centres at z 0, 2.3, 4.6. The recorder's "feet 99 studs above the ground" means a shoe over a gap: stand people on those centres. s77, s82, s83, s84, s85 moved for it.
- The first take of s77 and s82 was filmed with his shoes over a gap and was filmed again.

## s11-s24 and the school (2027-01-01)
Slide: s11-s13 at most .05, s14 .41 (in the air on the ladder), s15 and s17 at most .36, the rest under that. Filmed and through the checks: s11-s13, s14-s18 (filmed again once the effects below are in).
| Shot | What happens | The place answers |
|---|---|---|
| s14 | swings out from the ladder, goes up one rung | dust in the sun |
| s15 | runs along the roof, pulls up, throws her arms out; he follows with his head and hops | birds on the roof go up as she comes |
| s16 | flinches as the bus goes, one step back, holds her own arm | the bus pulls leaves off the road |
| s17 | two children walk in and stop; she meets their stares and hides the mittens | ice cream drips |
| s18 | lifts the arm to see, it shakes, she pulls it in | cold glints off the cuff |
| s20 | each laughs on a beat of their own, she glances once | popcorn goes up, the telly flickers on them |
| s21 | claps at different speeds; she lifts her mittens and lets them sink | two party poppers |
| s22 | four stamps, the crowd falls silent one after another | mugs and confetti jump with each stamp |
| s23 | he runs in and stops short, she hides the mittens and steps back | |
| s24 | she charges on footprints, he sits down hard | |
| s81 | as before, every child now in different clothes | birds, a gust through flags and leaves, laughing tears |
| s27 | he spins and leans in with both hands out; she skids to a stop and shakes; the class turns its heads one after another | leaves, sun motes |
| s28-s32 | each child butts, points or folds on its own beat; she looks for a way out | leaves and motes |
| s33-s42 | sunset bridge: she creeps, he dares her, the bag swings; steps on sleepers only | foam, birds, falling stones |
| s43-s56 | night in the bedroom and the memory: blankets pulled, heads turning before bodies, his run at the speed the shoes grip | moth, claws, feathers |
| s57 | comes in out of the light, stops short, hand still on the frame | dust in the moonlight |
| s58, s59 | one foot feels for the next sleeper, the other follows; a look down she takes back | breath, moonlit specks |
| s60 | the glass shakes, his head snaps to it | rings in the water |
| s61, s62, s66 | the approved run at 12.8 studs a second | breath, lamp-lit dust, leaves |
| s63-s65 | hands go blue and she pulls them in; arms drop one after the other; she stamps because she cannot clap | sea spray, candle flames duck at each stamp |
| s67-s69 | he teeters, she runs under him; teeth on the sleeve; three pushes, the last with her whole weight | bricks, wool fluff |
| s70-s72 | he brakes, looks up; stones jump on the rail; runs to her | gravel, dust off the sleepers |
| s87-s89 | he waits with open arms, she tries one and it will not come | light specks |
| s90-s98 | he tips forward on his own feet till the heads meet; a tiny rub; she steps back as the ice goes; both runs at 15.4 studs a second | sparks, breath, ice |
| s99-s106 | fireflies; petals on the double bump; a wind-up before the mittens fly; small shaking feet | fireflies, petals, birds, leaves |

## Small shot changes, to list when the draft is sent (2027-01-01)
- s22: the camera only drops to her feet; the card's rise afterwards cancelled the drop out in 1.45 s.
- s24: he sits down behind his heels, and the camera goes with him.
- s25: two wires with birds over the street, a newspaper and a cup on the bin.
- s29: the near row of flags is out of the picture from above.
- s33: the camera stays with him when he stumbles; he shows his smirk to the lens.
- s35: seen from his other side, the near hand on the strap, the drop under the bag.
- s40: he walks between the rails, nearer, not behind the sign; the low sun is in the picture.
- s19: her teeth only show when she bites.
- s30, s39: the camera circles a fixed him, so the background really moves.
- s43, s49-s51: a patchwork quilt instead of a plain blanket, the same one when he was four.
- s51: the camera stands further back so Wren is whole in the picture as she climbs up.
- s57, s60: her house has painted boards, shutters and a flower box outside the window.
- s64: a LION board, a balloon, spilled popcorn and paving at the zoo.
- s31: the camera pushes in harder on the crowd.
- s56, s61, s62, s66, s72, s94-s96, s104: a new run, each shoe lands and grips; grit flies up behind him.
- s70: he stops on a planted heel and leans back, instead of gliding to a stop.
- s48: the camera rises more.
- s59: a little further back, so she is as big as the card says.
- s68, s87, s88: two coats and a scarf on the empty hall hooks.
- s89: the front door wider, both whole; flags and gulls behind them on the beach.
- s30: a longer sweep round him, and less light (his jeans were burnt white). s101: a little less light on the white shirt.
- Captions: at the top in s95, s96 (they sat on his face) and s102 (they sat on the WREN + ME tag).
- s57: the lit hall is seen through the door, its light falls on her floor (the plain bright door ate his hair).
- s63: light on her face. s67: a dressed green bin instead of a black box. s87, s88: both heads whole from the first frame.
- s56: he gains on the lens. s66: a wider arc round him.
- s96: his whole face in the picture. s97: the camera rises with the jump, still a wide.
- s100: both run in on real steps; the camera a little further back; petals fly.
- s102, s103, s106: flags over the road for the morning after, hopscotch in chalk, a dressed bin, wool fluff when the mittens drop.
- Sound: a step on every landing (they were silent), a wasp buzz made here, the opening song of Candles and Raffle as a stand-in.
**Draft 3 (2027-01-01, zaiyh: "fix them, but however, do not make it worse", "add a few more props in some scenes too"):**
- s11: the camera climbs him, boots to chin. s57: the old mittens stand on their cuffs in the open drawer. s106: no dust close to the lens.
- Props: s17 her bag and books dropped at her feet; s23 and s65 balloons and confetti on the floor (they hop when she stamps); s34 a man rowing under the bridge; s49 letter blocks (BAA) and a ball; s61 chalk, leaves, a drain, a ball on the road, he sits lower in the picture; s63 and s89 a sandcastle with a bucket; s104 leaves, drains, a ball going by. Leaves by day are green with petals: it is July. Trap: a shot that changes the Size of a set's own parts shrinks them again on every build (the mittens vanished in the take): clone them, hide the originals.
- Every daytime shot, s1-s10 too: light parts a little warmer, brightness the same, blues untouched (`warm()` in `studio/draft.py`).
- Sound: no birdsong; the song never stops (it went silent at 2:01); the opening as in draft 1; the last word whole.
