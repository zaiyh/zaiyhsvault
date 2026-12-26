# Raffle: shot plan

Written 2026-12-25 for `plan_yes`; this is the fifth version (33 shots; the version sent to zaiyh that morning had 39).
Paper only: no camera has been placed, nothing is built and nothing has been filmed (Roblox Studio is in use by
another chat). Reads with [sets.md](sets.md), [cast.md](cast.md) and [sounds.md](sounds.md).
Seconds come from `words.json` (voice take 1, last word at 36.51 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 33 | 33 or more (0.9 a second of voice) | yes, with nothing to spare: 0.90 a second |
| picture | 37.3 s (the voice ends at 36.51 s), then 0.7 s of black | | |
| median shot | 1.03 s | 1.3 or less | yes |
| shortest / longest | 0.62 s (s30) / 2.02 s (s7) | 0.6 / 3.0 | yes |
| seconds 3 to 10 | s3 1.91 (it starts at 2.1 s), s4 0.80, s5 1.09, s6 1.90, s7 2.02 | 1.2 to 2.3 s, one shot per clause | partly: three of the five hold; s4 (Mum's hand) and s5 (the whisper) are a second each, one clause each |
| the last shot | s33, 2.0 s of picture on "haven't told Mum." (it runs 0.8 s past the last word), then 0.7 s of black; the script counts it as 2.68 s | | the pat, her arm round him and his head dropping each get their own beat |
| shots under 0.8 s | 7 of 33: s9 0.78, s15 0.69, s16 0.77, s19 0.70, s20 0.76, s22 0.70, s30 0.62 | most between 0.8 and 2.0 | they sit on "So I dropped it", "she said.", "Next year?", "Mum said.", "That night,", "Mum carried me", "from up there" |
| sizes | W 8 (24%), F 11 (33%), M 7 (21%), I 4 (12%), C 3 (9%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 3 points |
| camera strength | median move 14%; fast moves of 25%: s2 (the thumb), s9 (the card travels), s10 (the drop), s11 (the scream), s20 (the river comes over), s21 (the river in the kitchen), s22 (the piggyback wade), s23 (up onto the roof), s24 (the flooded street), s29 (Mrs. Pike waves; no roll) | median 12% or more; action 25% or more with roll | yes on paper; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes |
| hook | s1-s2, 2.1 s, one sentence, one place (the square). The board already reads 42 in the first frame, the same 42 is on the card beside his head near the lens, and the hill house is over the stage roof | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s3 (he hides it, 1.91), s6 (the climb to the big door, 1.90), s7 (the gate shuts, 2.02), s8 (Mum's pockets, 1.47), s13 (Mrs. Pike looks back, 1.55), s21 (the river in the kitchen, 1.48), s28 (the gate and the dry hill, 1.48), s33 (the last shot, 2.0) | holds of 2 s or more on the story-turning lines (6 to 10 in a one-minute video, so about 4 to 6 here) | eight holds; four of them reach 1.9 s or more |
| close-ups | 3: s11, s16, s32 | 3 to 5 | yes |
| each place opens on a wide | square s1, hill s6, river street s17, kitchen s20, roof s23; back on the roof s30 | every set | yes, with one declared exception: the return to the hill gate (s28) is a full shot, not a wide. A wide there made the two children too small to see |
| something to read | s1 and s2 (42), s6 (HILL HOUSE), s7 (WINNERS ONLY), s10 (42), s17-s18 (SOLD, RIVER VIEW!), s19 (KITCHEN), s25 (RIVER STREET), s28 (WINNERS ONLY) | one shot in four | yes: 10 of 33 |
| a new place or corner | square 0-5.9 s, hill 5.9-9.8, square 9.8-19.4, river street 19.4-22.1, kitchen 22.1-25.0, roof 25.0-29.9, the hill 29.9-32.7, roof 32.7-end | every 10-12 s; a new place only at a sentence end | yes, with three declared exceptions, each inside one sentence: "Mum carried me / up to the roof" (kitchen to roof), "The raffle picks / who gets the hill" (the look at what her arm points to), "Mrs. Pike waves / from up there" (the look back from the roof) |
| words covered | 121 of 121, in order | all | yes |

`plan_count.py` output, unedited:

```
33 shots, 38.0 s; median 1.03 s (<= 1.3), longest 2.68 s (<= 3)
mix % W 24 / F 33 / M 21 / I 12 / C 9  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s18', 1.03)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s. s18 is the SOLD, RIVER VIEW! board with Mum's hand
rapping it, 0.03 s over. It is the sign we have to read.

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| The ticket in his closed hand beside Mum's pocket -> Mum patting her empty pockets -> her hand on that pocket at the end | s3, s8, s9, s33 |
| Mum hopes; the crowd claps; "Maybe next year" -> the raffle was the way out | s8, s12, s14, s27-s28 |
| Mrs. Pike's scream, which reads as terror and was joy -> her stiff look back -> she waves from the hill | s11, s13, s29 |
| Sandbags at every door, a tide line on every wall, SOLD, RIVER VIEW! -> the river in the kitchen | s4, s17-s18, s20-s21 |
| The gate and WINNERS ONLY -> the water stops at that gate | s7, s28 |
| "Nobody ever comes back down" -> the older streets are only chimneys now | s6-s7, s24-s25 |
| Her plum scarf and wicker basket in the square -> the same scarf and basket on the balcony | s9-s10, s29 |

## Things I need you to know before you say yes

1. **Ten things in the picture are mine, not in the script.** Say no to any one and it goes:
   - Mum holds her hand out to a neighbour, who does not take it (s4);
   - a kid at school whispers the rule to him in the square (s5);
   - the gate at the foot of the hill and its signs, HILL HOUSE (s6) and WINNERS ONLY (s7, back in s28 with the water at the gate's foot), a town child holding its bars (s7), and the gate swinging shut by itself;
   - the ticket passes Mum's empty coat pocket on its way to Mrs. Pike's basket (s9);
   - the estate board on their house: SOLD, RIVER VIEW! (s17-s18);
   - the boy at the kitchen window as the river comes over the bank (s20);
   - the street plate RIVER STREET on their gable with the water a hand's width under it, and two rows of bare chimneys further out (s25);
   - Mrs. Pike in a bright yellow dressing gown and her kids in yellow pyjamas on the balcony, so they can be seen from the roof on a phone, and her kids at the gate bars from the inside (s28-s30);
   - the roof has become a home by the end: a washing line between the chimneys, a kettle on a camping stove (s31);
   - the last shot: Mum pats her coat pocket one more time, then puts her arm round him (s33).
2. **Four shots need a hand with fingers** (s2 the thumb sliding off 42, s3 the hand closing, s9 the card carried to the basket, s10 the hand opening over it). Our characters have block hands. I build one hand with fingers for these and show it to you first. In s1 he holds the card up in a block hand; after s10 he no longer has it.
3. **One water height.** After the flood the water stands at River Street's gutters and nowhere higher: River Street is the lowest street, the square stays dry, and the water stops at the bottom rail of the hill gate ([sets.md](sets.md)). In the kitchen it only rises: ankle, knee, then the gutters by dawn.
4. **Mrs. Pike's scream has to read both ways** (s11): terror the first time, joy on a second watch. On the hill road she only looks back and half lifts a hand (s13, seen from the square over Mum's shoulder: the road passes close behind the stage so she is a third of the picture high); her first real wave is s29, where the plum scarf and the basket on the rail say who she is. Her face gets built and shown to you before that scene is filmed.
5. **Only Mum and the boy look new.** Everyone else, Mrs. Pike too, wears the same grey town rain cape. From the kitchen on, the boy is in pyjamas with his anorak over them and Mum is in her mustard coat over a nightdress.
6. **Raffle tickets are the only orange things in the town,** and his is the only one seen close. The raffle ball is white.
7. **To build and show you before their scenes are filmed:** the flood (water in the kitchen, and the whole street under water), the hill with the big house, Mrs. Pike's scream, the hand, two people sitting on the roof ridge (a test still), nine faces for the boy, eight for Mum and six for Mrs. Pike.
8. **Your town from Streetlight is reused for the river street and the square,** as you agreed. The hill, the big house, the gate, the kitchen and the roof are new.
9. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls. Seven things in this plan can only be settled by a still: the boy's face at the kitchen window (s20); Mum's moving mouth in profile (s24); Mrs. Pike's size on the hill road seen from the square (s13); the waving figure seen from the roof (s30); whether both pocket pats sit above the captions (s8, s33); whether the river shows past the house and over its bank (s17, s19); and two bodies sitting on the roof ridge.
10. **The reference clips were re-opened for this version.** A helper agent pulled the frames of all 22 clips and checked the old notes against them. Six notes were wrong and most of the rest gave the wrong length: three clips pull back and one stands still where the notes said push, and four hide a cut. The corrected notes are in `lab/os_clip_notes.json`, and every row's camera move goes the way its clip goes (where a rule asks for more than the clip does, the row says the extra is ours; Mrs. Pike's wave pushes 25% where its clip pushes about 35%). I read the helper's written report; I did not look at the frames myself.
11. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "That night," at 22.05 s (s20). I have not heard them against this voice. Every sound, shot by shot, and the four sounds the library lacks (the scream above all) are in [sounds.md](sounds.md).
12. **The reviewer agent has failed this plan four times on paper** (13, 18, 19 and 10 faults). The fourth pass, on a 34-shot table, found 13 of the earlier 19 fully fixed and 10 faults left or new: a street plate that would have been under water, two views of the hill where the people were too small, a lens that could not look up at a balcony, pockets at the bottom edge of the frame, a gate shut by an arm with no body, and smaller ones. All 10 are answered in this text, and one more pair of short shots was merged (34 to 33). **No reviewer has read this text.** The reviewer cannot judge anything that moves.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s3 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
