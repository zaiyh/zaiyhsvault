# Raffle: shot plan

Written 2026-12-25 for `plan_yes`; this is the sixth version, of 2026-12-26 (32 shots: s8 and s9 were joined into s8 on zaiyh's yes, and every other shot kept its number, so there is no s9; the first version sent to zaiyh had 39).
Paper only: no camera has been placed, nothing is built and nothing has been filmed (Roblox Studio is in use by
another chat). Reads with [sets.md](sets.md), [cast.md](cast.md) and [sounds.md](sounds.md).
Seconds come from `words.json` (voice take 2: the ending re-recorded 2026-12-27, last word at 36.79 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 32 | 33 or more (0.9 a second of voice) | **one short, 0.88 a second:** the price of letting the ticket drop be seen (zaiyh's yes, 2026-12-26) |
| picture | 37.6 s (the voice ends at 36.79 s), then 0.7 s of black | | |
| median shot | 1.06 s | 1.3 or less | yes |
| shortest / longest | 0.62 s (s30) / 2.02 s (s6) | 0.6 / 3.0 | yes |
| seconds 3 to 10 | s3 1.91 (it starts at 2.1 s), s4 1.89, s5 1.90, s6 2.02 | 1.2 to 2.3 s, one shot per clause | yes; s4 carries two clauses in two beats |
| the last shot | s33, 2.0 s of picture on "haven't told Mum." (it runs 0.8 s past the last word), then 0.7 s of black; the script counts it as 2.68 s | | the pat, her arm round him and his head dropping each get their own beat |
| shots under 0.8 s | 7 of 32: s14 0.69, s15 0.77, s18 0.70, s19 0.76, s21 0.65, s22 0.70, s30 0.62 | most between 0.8 and 2.0 | they sit on "she said.", "Next year?", "Mum said.", "That night,", "our kitchen.", "Mum carried me", "from up there" |
| sizes | W 8 (25%), F 10 (31%), M 7 (22%), I 4 (12%), C 3 (9%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 3 points |
| camera strength | median move 14%; fast moves of 25%: s2 (the thumb), s8 (the drop), s10 (the scream), s19 (the river comes over), s20 (water under the door), s21 (the kitchen fills), s22 (the piggyback wade), s23 (up onto the roof), s24 (the flooded street), s29 (Mrs. Pike waves; no roll). No move was made bigger for this version | median 12% or more; action 25% or more with roll | yes on paper; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes |
| hook | s1-s2, 2.1 s, one sentence, one place (the square). The board already reads 42 in the first frame, the same 42 is on the card beside his head near the lens, and the hill house is over the stage roof | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s3 (he hides it, 1.91), s4 (new in town, and the rule, 1.89), s5 (up to the big house, 1.90), s6 (the gate shuts, 2.02), s7 (Mum's pockets, 1.47), s8 (the drop, 2.03), s12 (Mrs. Pike looks back, 1.55), s28 (the gate and the dry hill, 1.48), s33 (the last shot, 2.0) | holds of 2 to 2.8 s on the story-turning lines, about 4 to 6 here | **NOT MET, and declared:** nine holds, three of them at 2 s. zaiyh's call (point 13) |
| movement (zaiyh's rule of 2026-12-26) | every row names a whole-body move for its main person that is already under way on the first frame, a second mover, and something moving in the world | all three in every shot, and not from bigger zooms | yes on paper; in the detail shots (s2, s20, s25) the hand, the feet or the floating chair is the main mover. Measured after recording: video_check motion at least 100% of Old Souls |
| close-ups | 3: s10, s15, s32 | 3 to 5 | yes |
| each place opens on a wide | square s1, hill s5, river street s16, kitchen s19, roof s23; back on the roof s30 | every set | yes, with one declared exception: the return to the hill gate (s28) is a full shot, not a wide. A wide there made the two children too small to see |
| something to read | s1 and s2 (42), s5 (HILL HOUSE), s6 (WINNERS ONLY), s8 (42), s16-s17 (SOLD, RIVER VIEW!), s18 (KITCHEN), s25 (RIVER STREET), s28 (WINNERS ONLY) | one shot in four | yes: 10 of 32 |
| a new place or corner | square 0-5.9 s, hill 5.9-9.8, square 9.8-19.4, river street 19.4-22.1, kitchen 22.1-25.0, roof 25.0-29.9, the hill 29.9-32.7, roof 32.7-end | every 10-12 s; a new place only at a sentence end | yes, with three declared exceptions, each inside one sentence: "Mum carried me / up to the roof" (kitchen to roof), "The raffle picks / who gets the hill" (the look at what her arm points to), "Mrs. Pike waves / from up there" (the look back from the roof) |
| words covered | 122 of 122, in order | all | yes |

`plan_count.py` output, unedited:

```
32 shots, 38.3 s; median 1.06 s (<= 1.3), longest 2.50 s (<= 3)
mix % W 25 / F 31 / M 22 / I 12 / C 9  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s17', 1.03)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s, whether or not a face is in it. s17 is the SOLD, RIVER
VIEW! board, 0.03 s over, and Mum's face is in it, in profile at the left edge. The detail shots with no face are all
under a second: s2, s20 and s25.

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| The ticket in his closed hand beside Mum's pocket -> Mum patting her empty pockets -> her hand on that pocket at the end | s3, s7, s8, s33 |
| Mum hopes; the crowd claps; "Maybe next year" -> the raffle was the way out | s7, s11, s13, s27-s28 |
| Mrs. Pike's scream, which reads as terror and was joy -> her stiff look back -> she waves from the hill | s10, s12, s29 |
| Sandbags at every door, a tide line on every wall, SOLD, RIVER VIEW! -> the river in the kitchen | s4, s16-s17, s19-s21 |
| The gate and WINNERS ONLY -> the water stops at that gate | s6, s28 |
| "Nobody ever comes back down" -> the older streets are only chimneys now | s5-s6, s24-s25 |
| Her plum scarf and wicker basket in the square -> the same scarf and basket on the balcony | s8, s29 |

## Things I need you to know before you say yes

1. **Ten things in the picture are mine, not in the script.** Say no to any one and it goes:
   - Mum holds her hand out to a neighbour, who does not take it (s4);
   - a kid at school whispers the rule to him in the square (s4, the same shot);
   - the gate at the foot of the hill and its signs, HILL HOUSE (s5) and WINNERS ONLY (s6, back in s28 with the water at the gate's foot), a town child holding its bars (s6), and the gate swinging shut by itself;
   - the ticket passes Mum's empty coat pocket on its way to Mrs. Pike's basket (s8);
   - the estate board on their house: SOLD, RIVER VIEW! (s16-s17);
   - the boy at the kitchen window as the river comes over the bank (s19);
   - the street plate RIVER STREET on their gable with the water a hand's width under it, and two rows of bare chimneys further out (s25);
   - Mrs. Pike in a bright yellow dressing gown on the balcony, so she can be seen from the roof on a phone (s29-s30), and at the gate behind her kids, who hold the bars from the inside in yellow pyjamas (s28);
   - the roof has become a home by the end: a washing line between the chimneys, a kettle on a camping stove (s31);
   - the last shot: Mum pats her coat pocket one more time, then puts her arm round him (s33).
2. **Three shots need a hand with fingers** (s2 the thumb sliding off 42, s3 the hand closing, s8 the card carried to the basket and the hand opening over it). Our characters have block hands. I build one hand with fingers for these and show it to you first. In s1 he holds the card up in a block hand; after s9 he no longer has it.
3. **One water height.** After the flood the water stands at River Street's gutters and nowhere higher: River Street is the lowest street, the square stays dry, and the water stops at the bottom rail of the hill gate ([sets.md](sets.md)). In the kitchen it only rises: ankle, knee, then the gutters by dawn.
4. **Mrs. Pike's scream has to read both ways** (s10): terror the first time, joy on a second watch. On the hill road she only looks back and half lifts a hand (s12, seen from the square over Mum's shoulder: the road passes close to the square, with the stage out of the picture, so she is a third of the picture high); her first real wave is s29, where the plum scarf and the basket on the rail say who she is. Her face gets built and shown to you before that scene is filmed.
5. **Only Mum and the boy look new.** Everyone else, Mrs. Pike too, wears the same grey town rain cape. From the kitchen on, the boy is in pyjamas with his anorak over them and Mum is in her mustard coat over a nightdress.
6. **Raffle tickets are the only orange things in the town,** and his is the only one seen close. The raffle ball is white.
7. **To build and show you before their scenes are filmed:** the flood (water in the kitchen, and the whole street under water), the hill with the big house, Mrs. Pike's scream, the hand, two people sitting on the roof ridge (a test still), nine faces for the boy, eight for Mum and six for Mrs. Pike.
8. **Your town from Streetlight is reused for the river street and the square,** as you agreed. The hill, the big house, the gate, the kitchen and the roof are new.
9. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls. Ten things in this plan can only be settled by a still: the boy's face at the kitchen window, and whether the river over its bank reads through it (s19); Mum's moving mouth in profile (s24); Mrs. Pike's size on the hill road seen from the square (s12); the waving figure seen from the roof (s30); whether the pocket pats sit above the captions (s7, s33); whether his closing hand and the landing card do too (s3, s9); whether the card shows inside the basket with a level lens (s9); the card beside her cheek in the scream (s10); whether the river shows past the house (s16, s18); and two bodies sitting on the roof ridge.
10. **The reference clips were re-opened for this version.** A helper agent pulled the frames of all 22 clips and checked the old notes against them. Six notes were wrong and most of the rest gave the wrong length: three clips pull back and one stands still where the notes said push, and four hide a cut. The corrected notes are in `lab/os_clip_notes.json`, and every row's camera move goes the way its clip goes. Where ours is clearly bigger or smaller than the clip's, the row says so. I read the helper's written report; I did not look at the frames myself.
11. **Music: one song** (zaiyh 2026-12-26: "don't put two tracks"): the opening One More Second song, start to end. Every sound, shot by shot, and the four sounds the library lacks (the scream above all) are in [sounds.md](sounds.md).
12. **The reviewer agent has failed this plan five times on paper** (13, 18, 19, 10 and 16 faults). The fifth pass found 5 of the earlier 10 fully fixed and 16 faults left or new, ten of them blocking. The main ones: the plan was written before your more-movement rule of 2026-12-26; the ticket was hidden by his own back in the hook; his face turned away when he looked at the hill or the river; the family on the hill was too small to have a face; Mum's pocket was out of the frame or behind her body; the kitchen shot had its door behind the lens. All 16 are answered in this text. Two short shots became one ("We were new, but I knew the rule.", s4) and the kitchen line became two (s20 the water under the door, s21 the room). **No reviewer has read this text.** The reviewer cannot judge anything that moves.
13. **One pacing rule is not met, and I am not hiding it.** The stage rules ask for holds of 2 to 2.8 s on about four to six story-turning lines. This plan has three (s6 the gate, 2.02 s, s8 the drop, 2.03 s, and s33, 2.0 s of picture), and two more at 1.9 s. At 0.88 shots a second, every longer hold costs a cut somewhere else. Say which rule gives way, or accept it as it is.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s3 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
