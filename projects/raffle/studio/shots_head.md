# Raffle: shot plan

Written 2026-12-25 for `plan_yes`; this is the fourth version (34 shots; the version sent to zaiyh that morning had 39).
Paper only: no camera has been placed, nothing is built and nothing has been filmed (Roblox Studio is in use by
another chat). Reads with [sets.md](sets.md), [cast.md](cast.md) and [sounds.md](sounds.md).
Seconds come from `words.json` (voice take 1, last word at 36.51 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 34 | 33 or more (0.9 a second of voice) | yes: 0.93 a second |
| picture | 37.3 s (the voice ends at 36.51 s), then 0.7 s of black | | |
| median shot | 1.02 s | 1.3 or less | yes |
| shortest / longest | 0.62 s (s31) / 2.02 s (s8) | 0.6 / 3.0 | yes |
| seconds 3 to 10 | s3 1.08, s4 0.82, s5 0.80, s6 1.09, s7 1.90, s8 2.02 | 1.2 to 2.3 s, one shot per clause | partly: the two hill shots hold; s3 to s6 are still about a second each, one per clause |
| the last shot | s34, 2.0 s of picture on "haven't told Mum." (it runs 0.8 s past the last word), then 0.7 s of black; the script counts it as 2.68 s | | the pat, her arm round him and his head dropping each get their own beat |
| shots under 0.8 s | 7 of 34: s10 0.78, s16 0.69, s17 0.77, s20 0.70, s21 0.76, s23 0.70, s31 0.62 | most between 0.8 and 2.0 | they sit on "she said.", "Next year?", "Mum said.", "That night,", "Mum carried me", "from up there" |
| sizes | W 9 (26%), F 11 (32%), M 7 (21%), I 4 (12%), C 3 (9%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 3 points |
| camera strength | median move 14%; fast moves of 25%: s2, s4 (the hand), s11 (the drop), s12 (the scream), s21 (the river comes over), s23 (the piggyback wade), s24 (up onto the roof), s25 (the flooded street), s29 (the gate; no roll, it is a held shot) | median 12% or more; action 25% or more with roll | yes on paper; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes |
| hook | s1-s2, 2.1 s, one sentence, one place (the square). The board already reads 42 in the first frame, the same 42 is on the card beside his head near the lens, and the hill house is over the stage roof | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s7 (the climb to the big door, 1.90), s8 (the gate shuts, 2.02), s9 (Mum's pockets, 1.47), s14 (Mrs. Pike looks back, 1.55), s22 (the river in the kitchen, 1.48), s29 (the gate and the dry hill, 1.48), s34 (the last shot, 2.0) | holds of 2 s or more on the story-turning lines (6 to 10 in a one-minute video) | seven holds; three of them reach 1.9 s or more. With 0.9 shots a second there is no room for more |
| close-ups | 3: s12, s17, s33 | 3 to 5 | yes |
| each place opens on a wide | square s1, hill s7, river street s18, kitchen s21, roof s24; back at the hill s29, back on the roof s31 | every set | yes |
| something to read | s1 and s2 (42), s7 (HILL HOUSE), s8 (WINNERS ONLY), s11 (42), s18-s19 (SOLD, RIVER VIEW!), s20 (KITCHEN), s26 (RIVER STREET), s29 (WINNERS ONLY) | one shot in four | yes: 10 of 34 |
| a new place or corner | square 0-5.9 s, hill 5.9-9.8, square 9.8-19.4, river street 19.4-22.1, kitchen 22.1-25.0, roof 25.0-29.8, the hill 29.8-32.7, roof 32.7-end | every 10-12 s; a new place only at a sentence end | yes, with two declared exceptions: "Mum carried me / up to the roof" goes from the kitchen to the roof inside one sentence, and "Mrs. Pike waves / from up there" is the look from the roof at what the line names |
| words covered | 121 of 121, in order | all | yes |

`plan_count.py` output, unedited:

```
34 shots, 38.0 s; median 1.02 s (<= 1.3), longest 2.68 s (<= 3)
mix % W 26 / F 32 / M 21 / I 12 / C 9  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s19', 1.03)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s. s19 is the SOLD, RIVER VIEW! board with Mum's hand
rapping it, 0.03 s over. It is the sign we have to read.

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| The ticket in his closed hand beside Mum's pocket -> Mum patting her empty pockets -> her hand on that pocket at the end | s4, s9, s34 |
| Mum hopes; the crowd claps; "Maybe next year" -> the raffle was the way out | s9, s13, s15, s28-s29 |
| Mrs. Pike's scream, which reads as terror and was joy -> her stiff look back -> she waves from the hill | s12, s14, s30 |
| Sandbags at every door, a tide line on every wall, SOLD, RIVER VIEW! -> the river in the kitchen | s5, s18-s19, s21-s22 |
| The gate and WINNERS ONLY -> the water stops at that gate | s8, s29 |
| "Nobody ever comes back down" -> the older streets are only chimneys now | s7-s8, s25-s26 |
| Her plum scarf and wicker basket in the square -> the same scarf and basket on the balcony | s10-s11, s30 |

## Things I need you to know before you say yes

1. **Nine things in the picture are mine, not in the script.** Say no to any one and it goes:
   - Mum holds her hand out to a neighbour, who does not take it (s5);
   - a kid at school whispers the rule to him in the square (s6);
   - the gate at the foot of the hill and its signs, HILL HOUSE (s7) and WINNERS ONLY (s8, back in s29 with the water at the gate's foot), and a town child holding its bars (s8);
   - the estate board on their house: SOLD, RIVER VIEW! (s18-s19);
   - the boy at the kitchen window as the river comes over the bank (s21);
   - the street plate RIVER STREET on their gable with the water a hand's width under it, and two rows of bare chimneys further out (s26);
   - Mrs. Pike in a bright yellow dressing gown and her kids in yellow pyjamas on the balcony, so they can be seen from the roof on a phone (s29-s31);
   - the roof has become a home by the end: a washing line between the chimneys, a kettle on a camping stove (s32);
   - the last shot: Mum pats her coat pocket one more time, then puts her arm round him (s34).
2. **Three shots need a hand with fingers** (s2 the thumb sliding off 42, s4 the hand closing, s11 the hand opening over the basket). Our characters have block hands. I build one hand with fingers for these and show it to you first. In every other shot he holds the ticket flat under a block hand against his stomach.
3. **One water height.** After the flood the water stands at River Street's gutters and nowhere higher: River Street is the lowest street, the square stays dry, and the water stops at the bottom rail of the hill gate ([sets.md](sets.md)). In the kitchen it only rises: ankle, knee, then the gutters by dawn.
4. **Mrs. Pike's scream has to read both ways** (s12): terror the first time, joy on a second watch. On the hill road she only looks back and half lifts a hand (s14, seen from the square over Mum's shoulder); her first real wave is s30, where the plum scarf and the basket on the rail say who she is. Her face gets built and shown to you before that scene is filmed.
5. **Only Mum and the boy look new.** Everyone else, Mrs. Pike too, wears the same grey town rain cape. From the kitchen on, the boy is in pyjamas with his anorak over them and Mum is in her mustard coat over a nightdress.
6. **Raffle tickets are the only orange things in the town,** and his is the only one seen close. The raffle ball is white.
7. **To build and show you before their scenes are filmed:** the flood (water in the kitchen, and the whole street under water), the hill with the big house, Mrs. Pike's scream, the hand, two people sitting on the roof ridge (a test still), nine faces for the boy, eight for Mum and six for Mrs. Pike.
8. **Your town from Streetlight is reused for the river street and the square,** as you agreed. The hill, the big house, the gate, the kitchen and the roof are new.
9. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls. Three things in this plan can only be settled by a still: whether the boy's face at the kitchen window (s21), Mum's moving mouth in profile (s25) and the two kids on the balcony (s29) are big enough to read.
10. **The reference clips were re-opened for this version.** A helper agent pulled the frames of all 22 clips and checked the old notes against them. Six notes were wrong and most of the rest gave the wrong length: three clips pull back and one stands still where the notes said push, and four hide a cut. The corrected notes are in `lab/os_clip_notes.json`, and every row's camera move now agrees with its clip (where a rule asks for more than the clip does, the row says the extra is ours). I read the helper's written report; I did not look at the frames myself.
11. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "That night," at 22.05 s (s21). I have not heard them against this voice. Every sound, shot by shot, and the four sounds the library lacks (the scream above all) are in [sounds.md](sounds.md).
12. **The reviewer agent failed this plan three times on paper** (13, 18 and 19 faults). This version answers all 50, and merges five pairs of very short shots (39 to 34). A fourth pass is being run on this text; its result is added here before the plan goes back to zaiyh. The reviewer cannot judge anything that moves.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s4 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
