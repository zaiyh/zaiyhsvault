# Raffle: shot plan

Written 2026-12-25 for `plan_yes`. Paper only: no camera has been placed, nothing is built and nothing has been filmed
(Roblox Studio is busy with Streetlight and Memory Shop). Reads with [sets.md](sets.md) and [cast.md](cast.md).
Seconds come from `words.json` (voice take 1, last word at 36.51 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 39 | 33 or more (0.9 a second of voice) | yes: 1.07 a second |
| picture | 36.51 s of voice, then 1.5 s of black | | |
| median shot | 0.90 s | 1.3 or less | yes |
| shortest / longest | 0.59 s (s26) / 1.48 s (s34) | 0.6 / 3.0 | s26 ("the river came") is a one-beat insert |
| the last shot | s39, 1.18 s of picture on "haven't told Mum.", then 1.5 s of black (the script counts it as 2.68 s) | | the pat on the pocket, her arm round him and his head dropping all happen before the black |
| shots under 0.8 s | 12 of 39 (9 under 0.75 s) | most between 0.8 and 2.0 | they sit on the short phrases ("basket.", "she said.", "Mum said.") |
| sizes | W 10 (26%), F 10 (26%), M 9 (23%), I 7 (18%), C 3 (8%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 4 points |
| camera strength | median move 14%; fast moves of 25%: s2, s4 (the fist), s13 (the drop), s15 (the scream), s26 (water under the door), s29 (up onto the roof), s30 (the flooded street) | median 12% or more; action 25% or more with roll | yes on paper; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes |
| hook | s1-s2, 2.1 s, one sentence, one place (the square). The board's 42, the ticket's 42 and the hill house are in the first frame | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s11 (Mum's pockets), s34 (the gate and the dry hill) | only story-turning lines | yes |
| close-ups | 3: s15, s21, s38 | 3 to 5 | yes |
| each place opens on a wide | square s1, hill s7, river street s22 (day) and s25 (night), roof s29 (night) and s30 (dawn) | every set | all but the kitchen: see point 3 below |
| something to read | s1 and s2 (42), s5 (WELCOME), s7 (HILL HOUSE), s9 (WINNERS ONLY), s22-s23 (SOLD, RIVER VIEW!), s24 (KITCHEN), s31 (RIVER STREET), s34 (WINNERS ONLY) | one shot in four | yes: 10 of 39 |
| a new place or corner | square 0-5.8 s, hill 5.8-9.8, square 9.8-19.4, river street 19.4-22.8, kitchen 22.8-25.0, roof 25.0-29.8, the hill 29.8-32.7, roof 32.7-end | every 10-12 s | yes |
| words covered | 121 of 121, in order | all | yes |

`plan_count.py` output, unedited:

```
39 shots, 38.0 s; median 0.90 s (<= 1.3), longest 2.68 s (<= 3)
mix % W 26 / F 26 / M 23 / I 18 / C 8  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s23', 1.03)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s. s23 is the SOLD, RIVER VIEW! board with Mum's hand
rapping it, 0.03 s over. It is the sign we have to read.

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| The ticket in his fist beside Mum's pocket -> Mum patting her empty pockets -> her hand on that pocket at the end | s4, s11, s39 |
| Mum hopes; the crowd claps; "Maybe next year" -> the raffle was the way out | s11, s16, s19, s33-s34 |
| Mrs. Pike's scream, which reads as terror and was joy -> her stiff look back -> she waves from the hill | s15, s18, s35 |
| Sandbags at every door, a tide line on every wall, SOLD, RIVER VIEW! -> the river in the kitchen | s5, s22-s23, s25-s27 |
| The gate and WINNERS ONLY -> the water stops at that gate | s9-s10, s34 |
| "Nobody ever comes back down" -> their streets are gone | s7-s10, s30-s31 |

## Things I need you to know before you say yes

1. **Nine things in the picture are mine, not in the script.** Say no to any one and it goes:
   - Mum half lifts a folded WELCOME leaflet to a neighbour, who looks away (s5);
   - a kid at school whispers the rule to him in the square (s6);
   - the gate at the foot of the hill and its signs, HILL HOUSE (s7, s18) and WINNERS ONLY (s9, back in s34 with the water at its foot), and a town child holding its bars at dusk (s10);
   - the estate board on their house: SOLD, RIVER VIEW! (s22-s23);
   - his face at the lit kitchen window as the river comes over the bank (s25);
   - the street sign RIVER STREET standing out of the flood, with two older sign posts behind it (s31);
   - Mrs. Pike in a bright yellow dressing gown and her kids in yellow pyjamas on the balcony, so they can be seen from the roof on a phone (s34-s36);
   - the roof has become a home by the end: a washing line between the chimneys, a kettle on a camping stove (s37);
   - the last shot: Mum pats her coat pocket one more time, then puts her arm round him (s39).
2. **Three detail shots need a hand with fingers** (s2 the thumb sliding off 42, s4 the fist closing, s13 the hand opening over the basket). Our characters have block hands. I build one hand with fingers for these three shots and show it to you first. If it looks wrong, the fallback is the block hand: the card pressed to his chest, then slid out of sight.
3. **The kitchen does not open on its wide.** The water coming under the door is a half-second insert (s26) and the wide is the next shot (s27). Every other place opens on a wide.
4. **Mrs. Pike's scream has to read both ways** (s15): terror the first time, joy on a second watch. On the hill she only looks back and half lifts a hand (s18); her first real wave is s35. Her face gets built and shown to you before that scene is filmed.
5. **Only Mum and the boy look new.** Everyone else, Mrs. Pike too, wears the same grey town rain cape; hers has a plum scarf so we can find her. From the flood on, the boy is in pyjamas with his green anorak over them and Mum is in her mustard coat over a nightdress.
6. **Raffle tickets are the only orange things in the town,** and his is the only one seen close. The raffle ball is white.
7. **To build and show you before their scenes are filmed:** the flood (water in the kitchen, and the whole street under water), the hill with the big house, Mrs. Pike's scream, the hand, two people sitting on the roof ridge (a test still), eight faces for the boy, eight for Mum and five for Mrs. Pike.
8. **Your town from Streetlight is reused for the river street and the square,** as you agreed. The hill, the big house, the gate, the kitchen and the roof are new.
9. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls.
10. **The reference clip notes** are the ones written from the frames for the One More Second and Streetlight plans. I did not re-open the clips for this plan.
11. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "That night," at 22.05 s (s25). I have not heard them against this voice. Every sound, shot by shot, and the four sounds the library lacks (the scream above all) are in [sounds.md](sounds.md).
12. **The reviewer agent read this plan on paper twice and failed it both times.** First pass, 13 faults (the scream given away by a happy wave at s18, five beats crammed into s11, three signs to read in 0.8 s, kneeling and a child on a hip that our characters cannot do). Second pass, on the rewritten table, 18 more, mostly rows that no longer agreed with each other (the water level between s27 and s28, the Pike kids on the lawn and then on the balcony, a lens behind Mum on a line where her mouth moves). All 31 are fixed in this table. I did not run a third pass. It cannot judge anything that moves.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s4 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
