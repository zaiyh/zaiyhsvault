# Class Photo: shot plan

Written 2026-12-25 for `plan_yes`. Paper only: no camera has been placed, nothing is built and nothing has been filmed
(Roblox Studio is busy with Streetlight and Memory Shop). Reads with [sets.md](sets.md) and [cast.md](cast.md).
Seconds come from `words.json` (voice take 1, last word at 36.60 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 36 | 33 or more (0.9 a second of voice) | yes: 0.98 a second |
| picture | 36.60 s of voice, then 1.5 s of black | | |
| median shot | 0.98 s | 1.3 or less | yes |
| shortest / longest | 0.66 s (s25, s35) / 1.73 s (s27) | 0.6 / 3.0 | yes |
| the last shot | s36, 0.92 s of picture on "the whole chair.", then 1.5 s of black (the script counts it as 2.42 s) | | her head turns to the empty half before the black |
| shots under 0.8 s | 9 of 36 (6 under 0.75 s) | most between 0.8 and 2.0 | yes |
| sizes | W 8 (22%), F 11 (31%), M 7 (19%), I 7 (19%), C 3 (8%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 4 points |
| camera strength | median move 12%; fast moves of 25% with roll: s15 (the sidestep), s18 (the boy in the back row), s23 (the zip). s36 moves in 25% with no roll (the quiet last shot) | median 12% or more; action 25% or more with roll | yes on paper, with nothing to spare; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes |
| hook | s1-s2, 2.7 s, one sentence, one place (the photo by the door). He is the only one standing, and nobody looks at him | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s1 (the hook wide), s6 (the card), s27 (Miss Hale's look) | only story-turning lines | yes |
| close-ups | 3: s22, s27, s34 | 3 to 5 | yes |
| each place opens on a wide | classroom s1, window corner s9, hallway s12, classroom again s24, window corner again s28 (from outside) | every set | yes |
| something to read | s2 (CLASS FOUR), s6 (PLEASE DON'T COUNT US), s8 (name cards), s10 (JUNIE), s12 (OUR CLASSES), s14 and s19 (the year plates), s25 (JUNIE in the register), s33 (ME AND) | one shot in four | yes: 9 of 36 |
| a new place or corner | classroom 0-8.5 s, window corner 8.5-12.3, hallway 12.3-23.2, classroom from the front 23.2-27.4, window corner 27.4-end | every 10-12 s | yes |
| point-of-view shots | 1 (s23, the zip) | 2 or fewer | yes |
| words covered | 119 of 119, in order | all | yes |

`plan_count.py` output, unedited:

```
36 shots, 38.1 s; median 0.98 s (<= 1.3), longest 2.42 s (<= 3)
mix % W 22 / F 31 / M 19 / I 19 / C 8  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s2', 1.11), ('s11', 1.16), ('s33', 1.3)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s, whether or not a face is in it. s2 (the class photo) has
his face in profile at the edge, mouthing the number. s11 (the drawing) has Junie's face bent over it at the top edge.
s33 (her pencil writing ME AND) has no face and runs 1.3 s: it is the one shot that breaks the 1 s rule, because the
words have to be read as they are written.

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| He is the only one standing; nobody ever looks at him -> he has no desk, no peg, no name | s1, s3-s4, s8, s25-s26 |
| The navy coat zipped to the chin -> the red jumper under it | s1 onward, s23, s31 |
| "My little sister, who's in my class this year": she is exactly his size now -> he never got any older | s9-s10, s21 |
| Junie on half her chair -> he sits on the other half -> she keeps half for him when he is gone | s4, s9, s30-s31, s36 |
| Her drawing: two children holding hands, one in red -> ME AND, and no name | s11, s33 |
| PLEASE DON'T COUNT US, and Miss Hale never looking at him -> she always could | s5-s6, s27 |
| The open door beside the peg with no name -> he walks out of it | s8, s35 |

## Things I need you to know before you say yes

1. **He wears a navy coat zipped to the chin until the reveal.** If his red jumper showed from the first shot, the photo would give the twist away at 2 seconds. The coat is unzipped all the way on "Red jumper." (s23) and slides off his shoulders when he sits beside Junie (s31). This is the biggest thing I added: say no and I need another way to hide the jumper.
2. **Junie is exactly his size.** He calls her his little sister, and she is in his class and as tall as he is, because she grew and he did not. Both look about nine. Say no and she is drawn smaller, which is cuter but makes "in my class this year" harder to believe.
3. **The hallway has five class photos, five years.** The script says last year and the year before; I added three more so "every time" has something to show (s19: three frames side by side, the same boy in red in each, with the edges of two more). Not fifty years: Junie has to still be at the school.
4. **Seven more things in the picture are mine, not in the script.** Say no to any one and it goes:
   - his own hand covers the end of the back row in the first photo, so the boy in it is first seen in the hall (s2);
   - the card under the photo in Miss Hale's writing: PLEASE DON'T COUNT US (s6);
   - twenty named coat pegs with coats and one bare peg, between the open door and the photo (s8);
   - Junie is drawing two children holding hands, one in a red jumper (s11), and later writes ME AND under them and cannot finish (s33). That shot sits on "She doesn't know why she does that", so the line covers the drawing as well as the chair;
   - the register has one empty ruled line with a rubbed-out smudge, right above JUNIE, and the pen jumps over it to tick her name (s25, 0.66 s: one jump, one tick);
   - **Miss Hale can see him.** On "She always has." she turns her head straight to him for one beat, sadly, then closes the register (s27). It makes her rule a kindness;
   - **the last shot: Junie does not slide over.** She has the whole chair and still sits on half of it, and turns her head to the empty half as the camera moves in (s36). The other ending is that she slowly moves to the middle. I think staying is the one people will comment on.
5. **"Tomorrow" is not explained by anything in the picture.** I had a PHOTO DAY TOMORROW banner in the hall and took it out: this year's photo is already on the wall, so a photo day tomorrow made no sense. The line stands on its own: he counted, so he goes.
6. **Red is used for nothing else in the school.** Uniforms are grey, walls cream, his coat navy. The only red is the jumper, in the photos, in her drawing and under his coat.
7. **Two children on one chair has to be tested first** (s30-s31). Our characters are wide and blocky: I make the seat three studs wide and send you a test still before that scene is staged.
8. **To build and show you before their scenes are filmed:** this year's class photo and the five in the hall (real pictures of the built cast on the school steps, with the same boy in the same pose in each), Junie's drawing in two stages, the register page, twelve faces for the boy, two for Junie, two for Miss Hale. In this year's photo (s1-s8) the end of the back row is never in view: his body, his hand or the edge of the picture covers it.
9. **Twenty-one children are on screen in the classroom wides.** That is the heaviest cast of the three videos; I will tell you the recording time before the first scene.
10. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls.
11. **The reference clip notes** are the ones written from the frames for the One More Second and Streetlight plans. I did not re-open the clips for this plan.
12. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "I looked down." at 21.30 s (s22). I have not heard them against this voice. Every sound, shot by shot, and the two sounds the library lacks (a coat zip, a chair scraping) are in [sounds.md](sounds.md).
13. **The reviewer agent read this plan on paper twice and failed it both times.** First pass, 18 faults (the twist given away at 8 s by him walking to the bare peg, twelve photos nobody could read in a second, the last shot pulling away from the empty half-seat, a "no reflection" idea Roblox cannot show). Second pass, on the rewritten table, 14 more (the photo above the card showing the red jumper at 6 s, the door wall's order, a photo-day banner that contradicted the photo on the wall, the register doing too much in 0.66 s). All 32 are fixed in this table. I did not run a third pass. It cannot judge anything that moves.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s4 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
