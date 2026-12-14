# Stars Fall On The Rich: shot list v1 (paper, 2026-12-13)

Script approved by zaiyh 2026-12-13 ("I approve it. It looks awesome"): projects/star-gap/script.txt, 470 words = 2:18
at 205 wpm. Seconds below are planned at 205 wpm (reveal L39 at 163 wpm); re-timed to words.json when the voice lands.
zaiyh: "needs crazy visuals, very good visuals."
Camera: library/camera/OSCam.lua (push / travel / jump / ots / wide). Actions: library/actions/R6Actions.lua.
Clip = out/ref/os_clips/<clip>.mp4 (the Old Souls shot each row copies).

## Sets (4, built with the prep recipe: real materials, 2 PointLights per lamp, small lights near actors, one mood each)
| set | what it is | mood | time | reuse |
|---|---|---|---|---|
| HOME | the kid's Lower Town room: plank ceiling = Upper Town's floor (dust falls), chalk tally wall "STARS", window looking up at the underside, Dad's lamplighter pole, candle + string of tin lanterns | warm amber candle | night (+ one cool morning variant: window light only) | library/sets/living_room restyled poor |
| UNDER | Lower Town street + the old empty square under the Gap: giant stilts, the dark underside of Upper Town overhead with drips and pipes, boarded shops, bakery, river edge, door lanterns | teal-blue shadow (always in their shadow; night darker, same hue) | day-in-shadow + night | new; library lamps/crates/barrels |
| UPPER | Upper Town: mansions each alone in a big garden, the UPPER TOWN gate arch, fountain, pony, rooftop party with band, fireworks and silver star nets; the edge where you see the stilts drop to Lower Town | warm gold + night blue sky with stars | night (party) | new |
| MAYOR | the mayor's bedroom: gold, four-poster bed, the Gap (railed square hole in the floor, light falling through it), ceiling that collapses | rich gold | night | new; interior of an UPPER mansion |
Night or dark interior: most of the video (the story is a night story); the day shots (L15-L18 mornings) are in UNDER's shadow.

## Set gate (before any recording of that set; zaiyh asked "do our backgrounds hold up to his for sure?" - not yet)
On 6 stills per set with the cast in them:
- `tune_check.py`: all 14 targets PASS, including small bright lights 40-70 in frame (prep's living room had 11).
- `clean_measure.py` vs his 1080p frames: background edge density <= his (prep: 1.24x, too busy) and background
  colour spread >= ~0.9x his (prep: 0.68x).
- Fix in the SET, never the grade: fewer props directly behind actors (props crowd the frame edges and the near
  foreground instead), plain painted walls, more and brighter bulbs/lanterns (Neon bulbs + 2 PointLights each), a
  second colour accent per set (UNDER: warm door lanterns in the teal; UPPER: blue night against gold).
- Shirts: the tighter lens magnifies classic shirt templates into stair-steps; pick smooth or high-res shirt textures
  and check one waist-up still per actor.
- Report each set's numbers to zaiyh on a sheet beside his frames, before V1.

## Crazy-visual moments (built and checked first)
1. The two-level city wide: Upper Town's gardens on stilts over Lower Town's lamps (A8, A16, A62, A103).
2. The Long Night: dozens of star streaks (Beam + trail + PointLight) over the city; nets on poles catching glowing stars (A62-A67, A73).
3. The star's fall: bounces off a roof in sparks, rolls across the mayor's carpet, drops through the Gap in a shaft of light into the kid's hands, lighting the face from below (A75-A80).
4. Dad's eyes clearing, and the mayor's ceiling crashing onto his bed in dust (A87-A94).
5. Last image: the mayor's scared face looking down through the Gap, the kid stepping into the light on the exact spot (A111-A116).

## Shot list
size: W wide/establishing, F full figure, M waist-up, I insert (<= 1 s with no face), C close-up (peaks only).
move: push (default, ~17%/s), pull, travel, jump kN (piece k of N), ots, still, whip.

| shot | words (line) | s | size | lens / angle | who | WHAT THEY DO | move | foreground | clip |
|---|---|---|---|---|---|---|---|---|---|
| A1 | The night the mayor's (L1) | 1.1 | W | chest, low 3/4 | daughter | holds a glowing star up over her head in the garden | push | hedge | 049 |
| A2 | daughter wished | 0.6 | I | hand level | daughter's hands | the star bursts into light between her fingers | push | - | 004 |
| A3 | for a pony, | 0.9 | F | chest | daughter, pony | pony appears in sparkles, she hugs its neck | push | fountain rim | 029 |
| A4 | my dad went | 0.9 | M | chest, below eye | Dad, kid | HOME: Dad staggers at the window, hand to eyes; kid grabs his arm | push roll | chair back | 052 |
| A5 | blind. | 0.5 | C | eye level | Dad | his eyes go grey; mouth open | push | - | 014 |
| A6 | Honestly, I thought (L2) | 1.0 | W | chest | kid | UNDER: sweeping the square, shrugs | jump 1/2 | crate | 029 |
| A7 | it was a coincidence. | 1.0 | M | chest | kid | stops, looks up at the underside | jump 2/2 | crate | 029 |
| A8 | In our world, (L3) | 0.8 | W | low, far | city, kid tiny | night: a star streak across the sky over both towns | wide push | stilt | 023 |
| A9 | when a star falls, | 1.0 | F | low, looking up | rich man | on a roof, lunges with a net, catches the star | whip | roof edge | 033 |
| A10 | whoever catches it | 0.8 | I | hand level | his hands | cupping the glowing star | push | net rim | 004 |
| A11 | gets one wish. | 1.0 | M | chest | rich man | eyes shut, wishing, gold light on his face | push | - | 052 |
| A12 | And stars always land (L4) | 1.2 | W | low | Upper roofs, people | a star arcs onto the highest roof; a butler runs to it | wide push | chimney | 044 |
| A13 | on the highest roof. | 1.1 | W | low | kid | UNDER: points up between the stilts | push | barrel | 049 |
| A14 | That's why the rich built Upper Town. (L5) | 1.6 | W | low | rich couple | walk under the UPPER TOWN gate arch (sign readable) | wide push | gate post | 130 |
| A15 | A whole city on stilts, | 1.4 | W | street level up | Lower folk | carts and walkers pass between giant stilts | travel | cart | 044 |
| A16 | right on top of ours. | 1.7 | W | chest, pulls away | kid | pull from the kid in the street up to reveal the underside overhead | pull | lamp post | 000 |
| A17 | Up there, every house sits in its own big garden. (L6) | 1.5 | W | low | gardener | a mansion alone in a garden; gardener clipping a hedge | wide push | hedge | 044 |
| A18 | Nobody lives close | 1.5 | F | travel 3/4 | rich lady | walks a long garden path, waves at a neighbour far away | travel | topiary | 087 |
| A19 | to anybody. | 1.4 | M | chest | rich man | alone on a balcony sipping tea | push | railing | 052 |
| A20 | Down here, we live right under their floors. (L7) | 1.2 | F | chest | kid, Dad | HOME: footsteps thump above, both look up | push | table | 000 |
| A21 | (cont.) | 1.1 | I | low | - | dust sifts through the planks over the candle | push | candle | 004 |
| A22 | We get their shadow, (L8) | 1.0 | W | low | neighbours | UNDER by day: people working in permanent shade | push | crates | 044 |
| A23 | their noise, | 0.7 | M | chest | kid | covers ears as the lamp swings from stomping above | push roll | - | 052 |
| A24 | and whatever they drop | 1.1 | F | low | kid | trash rains through the Gap's shaft of light; kid steps back | push | broom | 029 |
| A25 | through the Gap. | 1.0 | I | sign level | - | post sign "THE GAP - KEEP CLEAR" | still | - | 019 |
| A26 | The Gap is a hole (L9) | 1.2 | I | looking up | - | the lit square hole in the underside, chandelier glow in it | push | stilt | 004 |
| A27 | in the mayor's floor, | 1.3 | F | chest | mayor | MAYOR: steps round the railed hole in his gold bedroom | push | bedpost | 029 |
| A28 | over the old square | 1.1 | W | low | kid tiny | UNDER: the empty square, boarded shops | jump 1/2 | broom | 000 |
| A29 | where nobody lives. | 1.1 | W | low | kid | (same, closer) kid alone sweeping | jump 2/2 | broom | 000 |
| A30 | Sweeping under it is my job. (L10) | 1.5 | W | chest | kid | sweeps a pile; light from the Gap on the stones | push | barrel | 029 |
| A31 | Peels. | 0.4 | I | ground | - | a peel slaps down | still | - | 013 |
| A32 | Bottles. | 0.4 | I | ground | - | a bottle clinks and rolls | still | - | 013 |
| A33 | Never anything good. | 0.9 | M | chest | kid | picks up a broken toy, tosses it in the bin | push | bin | 052 |
| A34 | Dad used to light the lamps (L11) | 1.6 | F | low | Dad, kid | memory, warm: Dad on a ladder lighting a lamp, kid holds the ladder | push | ladder | 029 |
| A35 | on our street. | 1.0 | I | lamp level | - | the lamp flares to life | push | - | 004 |
| A36 | Now every night I walk him to the window, (L12) | 1.6 | F | travel | kid, Dad | HOME: kid leads Dad by the hand (pull/pulled) | travel | chair | 119 |
| A37 | and he says | 1.3 | F | chest | Dad, kid | kid helps Dad sit by the window (sitDown) | push | table | 102 |
| A38 | the same thing. | 1.2 | M | chest | Dad | turns his face up to the window light | push | sill | 052 |
| A39 | "Count the stars (L13) | 0.9 | M | ots | Dad talks | smiling, talking (mouth) | ots | kid's shoulder | 010 |
| A40 | for me, kid." | 0.9 | M | chest | kid | smiles back, nods | push | sill | 010 |
| A41 | So I counted. (L14) | 0.8 | M | chest | kid | at the window, points up, counting | push | sill | 052 |
| A42 | Every star that landed up there, | 1.0 | I | through window | - | a star streaks onto the Upper roofline | push | window frame | 004 |
| A43 | I chalked | 1.0 | F | chest | kid | chalks a tally on the wall | push | chair | 029 |
| A44 | on our wall. | 1.0 | I | wall | - | the chalk wall: "STARS" and rows of tallies | push | - | 019 |
| A45 | And every morning after a star, (L15) | 1.5 | W | low | kid | UNDER morning: steps out the door, looks round worried | push | door frame | 087 |
| A46 | something went wrong down here. | 1.7 | W | low | neighbours | packed, pointing at something off screen | push | backs of heads | 020 |
| A47 | A star, (L16) | 0.5 | I | wall | - | a tally line scraped on in chalk | jump 1/3 | - | 013 |
| A48 | and the bakery burned down. | 1.5 | W | low | baker | kneels in front of the smoking bakery (charred BAKERY sign) | push | barrel | 029 |
| A49 | A star, (L17) | 0.5 | I | wall | - | next tally, closer | jump 2/3 | - | 013 |
| A50 | and the river went brown. | 1.5 | W | low | woman | lifts a bucket of brown water at the river edge, startled | push | reeds | 029 |
| A51 | A star, (L18) | 0.5 | I | wall | - | next tally, closer still | jump 3/3 | - | 013 |
| A52 | and the baby next door got a cough | 1.6 | M | chest | mother, baby | rocks the coughing baby in a doorway, worried | push | door frame | 052 |
| A53 | that wouldn't stop. | 1.0 | M | chest | kid | watching from across the street | push | cart | 052 |
| A54 | Up there, a new fountain. (L19) | 1.0 | F | low | rich guests | UPPER: fountain bursts on, guests clap | push | fountain rim | 049 |
| A55 | A new ballroom. | 1.0 | W | low | dancers | chandelier ballroom, couples spin | push roll | pillar | 000 |
| A56 | A new pony. | 0.9 | F | travel | daughter | rides the pony across the lawn, laughing | travel | hedge | 049 |
| A57 | Thirty-one stars. (L20) | 0.9 | F | chest | kid | HOME: stands back from the full chalk wall | push | chair | 029 |
| A58 | Thirty-one bad mornings. | 0.9 | M | chest | kid | worried face, candle light | push | candle | 052 |
| A59 | I showed Dad the wall. (L21) | 1.0 | I | hand | kid, Dad | kid guides Dad's hand over the chalk lines | push | - | 056 |
| A60 | He laughed. | 1.0 | M | chest | Dad | laughs, head back | push | - | 052 |
| A61 | "That's not a curse, kid. (L22) | 1.3 | M | ots | Dad talks | gentle, talking | ots | kid's shoulder | 091 |
| A62 | That's just being poor." | 1.3 | M | chest | Dad, kid | Dad pats the kid's shoulder; kid not convinced | push | table | 010 |
| A63 | Then came the Long Night, (L23) | 1.5 | W | low | kid tiny, bottom | sky full of star streaks over the two-level city | wide push | stilt | 023 |
| A64 | when the sky rains stars. | 1.4 | F | low | kid | UNDER: looks up, starlight flickering on the face | pull | lamp post | 055 |
| A65 | Upper Town threw a party on their roofs. (L24) | 1.6 | W | low | crowd | UPPER rooftop party: band, dancers, lanterns | push | railing | 044 |
| A66 | Music. | 0.4 | M | chest | trumpeter | blows the trumpet | push | - | 020 |
| A67 | Fireworks. | 0.5 | F | low | guests | fireworks burst, faces lit, arms up | push | - | 020 |
| A68 | Big silver nets. | 1.0 | F | low | rich men | swing huge nets on poles; a star drops into one | whip | net pole | 033 |
| A69 | Down here, everybody locked their doors. (L25) | 0.9 | W | low | neighbour | UNDER: slams a door, shutters close | push | lantern | 087 |
| A70 | (cont.) | 0.9 | I | lock | - | a bolt slides shut | push | - | 013 |
| A71 | Except me. (L26) | 1.0 | W | low | kid | alone in the square under the lit Gap | wide push | broom | 000 |
| A72 | I was sweeping under the Gap. | 1.1 | F | chest | kid | sweeps, glances up at firework light through the Gap | push | barrel | 029 |
| A73 | Then the sky | 0.7 | M | chest | kid | light floods the face; shields eyes (startled) | jump 1/2 | - | 014 |
| A74 | went white. | 0.8 | C | chest | kid | (closer) | jump 2/2 | - | 014 |
| A75 | One star missed (L28) | 1.0 | F | low | rich men | UPPER: lunge with nets, miss, tumble | whip roll | net pole | 047 |
| A76 | every net up there. | 0.9 | F | chest | rich man | swings an empty net, falls on his face | push | railing | 047 |
| A77 | It bounced off a roof, (L29) | 1.0 | I | roof | - | the star hits roof tiles in sparks and bounces | whip | - | 033 |
| A78 | rolled across the mayor's floor, | 1.2 | F | floor level | mayor | MAYOR: the star rolls across the carpet past his startled face as he sits up | push | bedpost | 029 |
| A79 | and dropped straight | 1.0 | F | chest | mayor | dives after it from the bed, too late | push | railing | 047 |
| A80 | through the Gap. | 1.5 | F | from below | kid below | UNDER: the star falls down the shaft of light toward the kid's upturned face | push | stilt | 004 |
| A81 | Into my hands. (L30) | 0.9 | C | below chin | kid | catches it; light bursts up into the face (peak 1) | push | - | 014 |
| A82 | It was warm. (L31) | 1.0 | I | hand | - | the star pulsing in cupped hands | push | - | 004 |
| A83 | It hummed, like it was waiting. | 1.3 | M | chest | kid | staring at it, light on the face | push | - | 052 |
| A84 | I didn't wish for gold. (L32) | 1.2 | F | low | kid | looks up through the Gap at the gold party | push | broom | 049 |
| A85 | I didn't wish for a pony. | 1.2 | M | chest | kid | closes eyes, holds the star to the chest | push | - | 052 |
| A86 | "I want my dad (L33) | 1.0 | M | chest | kid talks | speaking (mouth) | jump 1/2 | - | 014 |
| A87 | to see again." | 1.0 | C | chest | kid | (closer) the star bursts and flies up out of the hands | jump 2/2 | - | 014 |
| A88 | In the morning, (L34) | 1.2 | W | low | kid | HOME morning: comes through the door, stops | push | door frame | 087 |
| A89 | Dad was standing at the window, | 1.3 | F | chest | Dad | turns from the window | push | chair | 029 |
| A90 | looking right at me. | 1.3 | C | eye level | Dad | clear eyes, wet, smiling (peak 2) | push | - | 136 |
| A91 | "You got tall," he said. (L35) | 1.5 | M | chest | Dad talks, kid | hands on the kid's shoulders, talking, then they hug | push | table | 010 |
| A92 | Then, above us. (L36) | 0.7 | M | chest | Dad, kid | hugging, both look up | push | - | 010 |
| A93 | Crack. | 0.6 | I | ceiling | - | the plank ceiling shudders, dust pours | whip | - | 033 |
| A94 | The mayor's ceiling had come down. (L37) | 1.5 | F | low | mayor | MAYOR: ceiling caves onto the bed; he crawls out in plaster | whip roll | rubble | 047 |
| A95 | Right on his bed. | 1.4 | W | low | mayor | the smashed bed under rubble, mayor coughing beside it | push | bedpost | 000 |
| A96 | I looked at the chalk on our wall. (L38) | 1.3 | F | chest | kid | HOME: turns to the chalk wall | push | chair | 029 |
| A97 | Thirty-one lines. | 1.0 | I | wall | - | slow push over the tallies | push | - | 019 |
| A98 | A wish doesn't make luck. (L39, slower) | 1.4 | M | chest | kid | the realisation lands | jump 1/2 | candle | 052 |
| A99 | It takes it. | 1.0 | I | through window | - | the mansion's underside right over their roof | push | window frame | 004 |
| A100 | From whoever is closest. | 1.5 | M | chest | kid | (closer) | jump 2/2 | candle | 052 |
| A101 | And up there, nobody lives close to anybody. (L40) | 1.4 | W | low | gardener | UPPER garden: callback framing of A17 | wide push | hedge | 044 |
| A101b | (cont.) | 1.4 | F | low 3/4 | gardener | callback: clipping his hedge, alone in the big garden (A101 ran 3.3 s; a second angle) | push | hedge | 044 |
| A102 | Except us. (L41) | 0.9 | W | high to low | kid on roof | pull from the kid's roof to show the mansion standing right on it | pull | stilt | 000 |
| A103 | They didn't build Upper Town to be near the stars. (L42) | 1.5 | W | low | rich couple | callback of A14: the UPPER TOWN arch | wide push | gate post | 130 |
| A104 | They built it on top of us. (L43) | 1.4 | W | street level up | Lower folk | stilts driven right through Lower houses, people under them | push | cart | 044 |
| A105 | Every star they caught, we paid for. (L44) | 1.4 | F | chest | kid | walks the street, looking at the neighbours | travel | crates | 049 |
| A106 | The bakery. (L45) | 0.6 | F | low | baker | callback of A48 | push | barrel | 029 |
| A107 | The river. | 0.6 | F | low | woman | callback of A50 | push | reeds | 029 |
| A108 | The baby. | 0.6 | M | chest | mother | callback of A52 | push | door frame | 052 |
| A109 | Dad's eyes. (L46) | 0.8 | M | chest | Dad | at the window, looking out | push | sill | 052 |
| A110 | For a pony. | 0.9 | F | low | daughter | brushing the pony, humming | push | hedge | 049 |
| A111 | I looked up through the Gap. (L47) | 1.2 | W | low | kid | steps into the square under the Gap, looks up | push | broom | 049 |
| A112 | The mayor was looking down at me, plaster in his hair. (L48) | 1.6 | M | POV up (1 of max 2) | mayor | looking down through the Gap, plaster in his hair | push | Gap rail | 052 |
| A113 | He wasn't angry. He was scared. (L49) | 1.4 | C | eye level | mayor | scared face (peak 3) | push | rail | 014 |
| A114 | The next star could fall any night. (L50) | 1.4 | W | low | kid small, bottom | one star twinkles over the city | wide push | stilt | 023 |
| A115 | Now I know exactly where to stand. (L51) | 1.6 | F | low | kid | steps onto the exact spot; light from the Gap on the face | push | broom | 049 |
| A116 | And so does he. (L52) | 1.2 + 1.5 hold | F | chest | mayor | backs away from the Gap's edge, staring down | pull | rail | 102 |

## Count (on paper)
- 116 shots, 127 s of words (the voice's pauses take it to ~138 s). Median 1.0 s; none over 3 s (longest 1.7 s).
- Mix (counted by script): W 21 (18%), F 41 (35%), M 30 (26%), I 20 (17%), C 4 (3%). Old Souls ~25/30/20/15/10:
  wides a little low, so when re-timing to the voice turn 4-5 F rows in UNDER/UPPER into wides. Close-ups only on the
  peaks A5, A81, A90, A113 (OSCam README: 3-5 per video).
- POV: 1 (A112). No setup 3 times in a row (the chalk jump A47/49/51 alternates with other shots).
- No-face shots: inserts <= 1.0 s; the wide sky shots A8/A63/A114 keep the kid in frame.
- Every shot: someone doing something; extras move in every Lower and Upper wide.

A20, A72, A80: paper W -> F (2026-12-14): a wall behind the lens stops the camera before the person reads as a wide; checked on stills.
