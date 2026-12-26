# Class Photo: shot plan

Written 2026-12-25 for `plan_yes`; this is the fifth version (33 shots; the version sent to zaiyh that morning had 36).
Paper only: no camera has been placed, nothing is built and nothing has been filmed (Roblox Studio is in use by
another chat). Reads with [sets.md](sets.md), [cast.md](cast.md) and [sounds.md](sounds.md).
Seconds come from `words.json` (voice take 1, last word at 36.60 s). If the voice changes, re-time with
`scripts/plan_count.py`. The table rows live in `studio/mkplan.py` (edit there, rebuild, recount).

## Count on paper

| | this plan | target | ok? |
|---|---|---|---|
| shots | 33 | 33 or more (0.9 a second of voice) | yes, with nothing to spare: 0.90 a second |
| picture | 37.4 s (the voice ends at 36.60 s), then 0.7 s of black | | |
| median shot | 1.03 s | 1.3 or less | yes |
| shortest / longest | 0.66 s (s22, s32) / 2.12 s (s4) | 0.6 / 3.0 | yes |
| seconds 3 to 10 | s3 1.71, s4 2.12, s5 1.91, s6 1.38 | 1.2 to 2.3 s, one shot per clause | yes |
| the last shot | s33, 1.7 s of picture on "the whole chair." (it runs 0.8 s past the last word), then 0.7 s of black; the script counts it as 2.42 s | | her legs stop, her head turns to the empty half, and she stays where she is, each on its own beat |
| shots under 0.8 s | 6 of 33: s10 0.76, s13 0.71, s15 0.69, s17 0.79, s22 0.66, s32 0.66 | most between 0.8 and 2.0 | they sit on "in the hall.", "twenty-one.", "in the back row", "Red jumper,", "Miss Hale skipped", "she gets" |
| sizes | W 8 (24%), F 9 (27%), M 7 (21%), I 6 (18%), C 3 (9%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 3 points |
| camera strength | median move 12%; fast moves of 25% with roll: s12 (the sidestep), s15 (the boy in the back row), s16 (the row of red jumpers, a pull: the clip pulls 12%, the rest is ours), s20 (the zip). s33 moves in 25% with no roll (the quiet last shot) | median 12% or more; action 25% or more with roll | yes on paper, with nothing to spare; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes. s11 to s14 are four full-body shots in a row in the hall, each from a different side: profile from the classroom end, ahead of him from the far end, across the corridor, from behind |
| hook | s1-s2, 2.7 s, one sentence, one place (the photo by the door). He is the only one standing, and nobody looks at him | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s1 (the hook, 1.63), s3 (twenty desks, 1.71), s4 (the card, 2.12), s5 (the open door, 1.91), s24 (Miss Hale's look, 1.73), s33 (the last shot, 1.7) | holds of 2 s or more on the story-turning lines (6 to 10 in a one-minute video) | six holds, one of them over 2 s. With 0.90 shots a second there is no room for more |
| close-ups | 3: s19, s24, s31 | 3 to 5 | yes |
| each place opens on a wide | classroom s1, window corner s6, hallway s9, classroom again s21, window corner again s25 (from outside) | every set | yes |
| something to read | s2 (CLASS FOUR), s4 (PLEASE DON'T COUNT US), s5 (name cards on the pegs), s7 (JUNIE), s9 (OUR CLASSES), s11 and s16 (the year plates), s22 (JUNIE in the register), s30 (ME AND) | one shot in four | yes: 9 of 33 |
| a new place or corner | classroom 0-8.5 s, window corner 8.5-12.3, hallway 12.3-23.2, classroom from the front 23.2-27.4, window corner 27.4-end | every 10-12 s; a new place only at a sentence end | yes |
| point-of-view shots | none (the zip is shot level, from in front, and the drawing stands on a board: the camera kit cannot look down) | 2 or fewer | yes |
| words covered | 119 of 119, in order | all | yes |

`plan_count.py` output, unedited:

```
33 shots, 38.1 s; median 1.03 s (<= 1.3), longest 2.42 s (<= 3)
mix % W 24 / F 27 / M 21 / I 18 / C 9  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s2', 1.11), ('s8', 1.16), ('s30', 1.3)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s, whether or not a face is in it. All three have one: s2
(the class photo) has his face in profile at the edge, mouthing the number; s8 (the drawing) and s30 (her pencil
writing ME AND) both have Junie's face bent over the paper at the top edge. The two detail shots with no face are both
under a second: s15 (the boy in the photo, 0.69 s) and s20 (the zip, 0.94 s).

## The story's plants, and where they are

| plant and payoff | shots |
|---|---|
| He is the only one standing; nobody ever looks at him -> he has no desk, no peg, no name | s1, s3, s5, s22-s23 |
| The navy coat zipped to the chin -> the red jumper under it -> the coat on the peg that never had a name | s1 onward, s20, s21 |
| "My little sister, who's in my class this year": she is exactly his size now -> he never got any older | s6-s7, s18 |
| Junie on half her chair -> he sits on the other half -> she keeps half for him when he is gone | s3, s6, s27-s28, s33 |
| Her drawing: two children holding hands, one in red -> ME AND, and no name | s8, s30 |
| PLEASE DON'T COUNT US, and Miss Hale never looking at him -> she always could | s4, s24 |
| The open door beside the peg with no name -> the bright door behind him as he steps away from the chair | s5, s32 |
| A bar of glare on the same corner of every photo -> the glare goes, and there he is | s1-s14, s15-s16 |

## Things I need you to know before you say yes

1. **He wears a navy coat zipped to the chin until the reveal.** If his red jumper showed from the first shot, the photo would give the twist away at 2 seconds. He unzips it on "Red jumper." (s20), and at roll call it hangs on the bare peg by the door (s21); from there to the end he is in the red jumper. This is the biggest thing I added: say no and I need another way to hide the jumper.
2. **The boy in the photos is hidden by glare until "in the back row".** A white bar of sun lies across the back-row end of every photo's glass, in the classroom and in the hall, so no shot shows him early. On "in the back row" (s15) a cloud crosses, the glare goes, and he is there. It is a rule for the whole video ([sets.md](sets.md)).
3. **Junie is exactly his size.** He calls her his little sister, and she is in his class and as tall as he is, because she grew and he did not. In s7 she stands up to reach her crayons and for a beat their heads are level. Say no and she is drawn smaller, which is cuter but makes "in my class this year" harder to believe.
4. **The hallway has five class photos, five years.** The script says last year and the year before; I added three more so "every time" has something to show. s16 looks along the wall: the same boy in red at the near end of each frame, a quarter of the photo high, three in a line, then a fourth and a fifth. On "never any older" (s18) he has lifted last year's photo off its hook and holds it right under the yellowed oldest one, so the two red jumpers sit one above the other. Not fifty years: Junie has to still be at the school.
5. **Seven more things in the picture are mine, not in the script.** Say no to any one and it goes:
   - the card beside the photo in Miss Hale's writing: PLEASE DON'T COUNT US (s4). She stands in front of the photo to tap it, so her body covers the picture;
   - twenty named coat pegs with coats and one bare peg, between the open door and the photo (s5); his coat ends up on it (s21);
   - Junie is drawing two children holding hands, one in a red jumper (s8), and later writes ME AND under them and cannot finish (s30). Her drawing stands on a small board leaning on her crayon tin: our camera cannot look down at a desk, so a drawing lying flat could not be read. That shot sits on "She doesn't know why she does that", so the line covers the drawing as well as the chair;
   - the register has one empty ruled line with a rubbed-out smudge, right above JUNIE, and the pen jumps over it on the word "skipped" (s22, 0.66 s: one jump, one tick);
   - **Miss Hale can see him.** On "She always has." she turns her head straight to him for one beat, sadly, then closes the register (s24). It makes her rule a kindness;
   - on "she gets" he is up off the chair and one step back from it, with the open door bright behind him (s32). He does not walk out on screen;
   - **the last shot: Junie does not slide over.** She has the whole chair and still sits on half of it, and turns her head to the empty half as the camera moves in (s33). The other ending is that she slowly moves to the middle. I think staying is the one people will comment on.
6. **"Tomorrow" is not explained by anything in the picture.** The line stands on its own: he counted, so he goes.
7. **Red is used for nothing else in the school.** Uniforms are grey, walls cream, his coat navy. The only red is the jumper, in the photos, in her drawing and under his coat.
8. **Two children on one chair has to be tested first** (s27-s28). Two child bodies side by side are 3.0 studs and the seat is 3.5, but with their arms they are wider than the seat. So her inner arm lies forward on the desk, his goes back behind her, and their outer arms hang past the seat. I send you a test still before that scene is staged.
9. **To build and show you before their scenes are filmed:** this year's class photo and the five in the hall (real pictures of the built cast on the school steps, with the same boy in the same pose in each), Junie's drawing in two stages, the register page, twelve faces for the boy, three for Junie, two for Miss Hale.
10. **Twenty-one children are on screen in the classroom wides.** That is the heaviest cast of the three videos; I will tell you the recording time before the first scene.
11. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls. Six things in this plan can only be settled by a still: whether the glare bar hides the face and the jumper cleanly, whether two children fit the chair, whether the red jumpers read in the line of photos (s16, three frames against five), whether two photos one above the other fit the picture (s18), whether his raised sleeve sits in Miss Hale's close-up (s24), and whether his block hand on the zip leaves the red showing (s20).
12. **The reference clips were re-opened for this version.** A helper agent pulled the frames of all 22 clips and checked the old notes against them. Six notes were wrong and most of the rest gave the wrong length: three clips pull back and one stands still where the notes said push, and four hide a cut. The corrected notes are in `lab/os_clip_notes.json`, and every row's camera move now agrees with its clip (where a rule asks for more than the clip does, the row says the extra is ours). I read the helper's written report; I did not look at the frames myself.
13. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "I looked down." at 21.30 s (s19). I have not heard them against this voice. Every sound, shot by shot, and the two sounds the library lacks (a coat zip, a chair scraping) are in [sounds.md](sounds.md).
14. **The reviewer agent has failed this plan four times on paper** (18, 14, 19 and 12 faults). The fourth pass, on the 33-shot table, found 11 of the earlier 19 fully fixed and 12 faults left or new: two children are wider than the seat once their arms are counted, a drawing lying flat cannot be read by a camera that cannot look down, his face could not be seen in three hall shots where he faced the wall, and smaller ones. All 12 are answered in this text. **No reviewer has read this text.** The reviewer cannot judge anything that moves.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s4 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
