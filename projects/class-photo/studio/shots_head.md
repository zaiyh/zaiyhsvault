# Class Photo: shot plan

Written 2026-12-25 for `plan_yes`; this is the sixth version, of 2026-12-26 (33 shots; the first version sent to zaiyh had 36).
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
| the last shot | s33, 1.7 s of picture on "the whole chair." (it runs 0.8 s past the last word), then 0.7 s of black; the script counts it as 2.42 s | | her legs slow, her shoulders and head turn to the empty half, she leans toward it, and she sits back on her own half, each on its own beat |
| shots under 0.8 s | 6 of 33: s10 0.76, s13 0.71, s15 0.69, s17 0.79, s22 0.66, s32 0.66 | most between 0.8 and 2.0 | they sit on "in the hall.", "twenty-one.", "in the back row", "Red jumper,", "Miss Hale skipped", "she gets" |
| sizes | W 8 (24%), F 10 (30%), M 6 (18%), I 6 (18%), C 3 (9%) | 25 / 30 / 20 / 15 / 10 | yes: every size within 3 points |
| camera strength | median move 12%; fast moves of 25% with roll: s12 (three fast steps past the lens), s15 (the boy in the back row), s16 (the row of red jumpers, a pull: the clip pulls 12%, the rest is ours), s20 (the zip). s33 moves in 25% with no roll (the quiet last shot). No move was made bigger for this version | median 12% or more; action 25% or more with roll | yes on paper, with nothing to spare; the camera kit caps roll at 1.5 degrees; measured again after recording |
| longest run of one setup | 1 | 2 | yes. s11 to s14 are four full-body shots in a row in the hall, each from a different side: front-on from the far end, side-on from across the corridor as he passes, low and 45 degrees from the wall, from behind |
| hook | s1-s2, 2.7 s, one sentence, one place (the photo by the door). He is the only one standing, and nobody looks at him | one sentence, one place, moving at frame 0 | yes |
| held shots (1.4 s or more) | s1 (the hook, 1.63), s3 (twenty desks, 1.71), s4 (the card, 2.12), s5 (the open door, 1.91), s24 (Miss Hale's look, 1.73), s33 (the last shot, 1.7) | holds of 2 to 2.8 s on the story-turning lines | **NOT MET, and declared:** six holds, only one of them over 2 s. At 0.90 shots a second there is no room: a longer hold means merging two shots, and the cut rate then falls under 0.9. zaiyh's call (point 15) |
| movement (zaiyh's rule of 2026-12-26) | every row names a whole-body move for its main person that is already under way on the first frame (step, turn, lean, hop, twist), a second mover, and something moving in the world (leaf shadows, the curtain, coats swaying on their pegs, the hall lamps swinging) | all three in every shot, and not from bigger zooms | yes on paper. In the hall he is alone, so the second mover there is the swinging lamps and the photo he carries, and in s9 another class crossing the far end. Measured after recording: video_check motion at least 100% of Old Souls |
| close-ups | 3: s19, s24, s31 | 3 to 5 | yes |
| each place opens on a wide | classroom s1, window corner s6, hallway s9, classroom again s21, window corner again s25 (from outside) | every set | yes |
| something to read | s2 (CLASS FOUR), s4 (PLEASE DON'T COUNT US), s5 (name cards on the pegs), s7 (JUNIE), s9 (OUR CLASSES), s11 and s16 (the year plates), s22 (JUNIE in the register), s30 (ME AND) | one shot in four | yes: 9 of 33 |
| a new place or corner | classroom 0-8.5 s, window corner 8.5-12.3, hallway 12.3-23.2, classroom from the front 23.2-27.4, window corner 27.4-end | every 10-12 s; a new place only at a sentence end | yes |
| point-of-view shots | none (the zip is shot level, from in front, and the drawing stands on a board: the camera kit cannot look down) | 2 or fewer | yes |
| words covered | 119 of 119, in order | all | yes |

`plan_count.py` output, unedited:

```
33 shots, 38.1 s; median 1.03 s (<= 1.3), longest 2.42 s (<= 3)
mix % W 24 / F 30 / M 18 / I 18 / C 9  (target ~25/30/20/15/10)
over 3 s: none
no-face inserts over 1 s: [('s8', 1.16), ('s30', 1.3)]
same setup 3 in a row: none
```

The "no-face inserts" line lists every detail shot over 1 s, whether or not a face is in it. Both have one: s8 (the
drawing) and s30 (her pencil writing ME AND) have Junie's face above the top of the board. The detail shots without
a whole face are all under a second: s15 (the boy in the photo, 0.69 s), s20 (the zip, 0.94 s, his chin and open
mouth at the top edge) and s22 (the register, 0.66 s). s18 (the two photos, 0.91 s) has his profile at its edge.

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
3. **Junie is exactly his size.** He calls her his little sister, and she is in his class and as tall as he is, because she grew and he did not. In s7 she hops down from her chair to reach her crayons, and for a beat the two of them stand either side of it, heads level. It is a full shot now, so the same height shows from head to foot. Say no and she is drawn smaller, which is cuter but makes "in my class this year" harder to believe.
4. **The hallway has five class photos, five years.** The script says last year and the year before; I added three more so "every time" has something to show. On "in the back row" (s15) his hands lift the photo he stopped at off its hook. On "every time" (s16) he walks up the hall with it toward the camera, past the others: the same boy in red at the near end of each, and the oldest one slides in large at the edge of the picture. On "never any older" (s18) he swings the photo he carried up against the wall, over the lower half of the yellowed oldest one, so the two red jumpers sit one right above the other with his own profile beside them. The photos are 2.4 studs wide now (they were 2), so the boy in red is big enough to read. Not fifty years: Junie has to still be at the school.
5. **Eight more things in the picture are mine, not in the script.** Say no to any one and it goes:
   - the card beside the photo in Miss Hale's writing: PLEASE DON'T COUNT US (s4). She stands beside the card, on the side away from the photo, and taps its edge, so no part of her covers the words. The glare hides the boy in the photo, so she does not have to stand in front of it;
   - twenty named coat pegs with coats and one bare peg, between the open door and the photo (s5); his coat ends up on it (s21);
   - Junie is drawing two children holding hands, one in a red jumper (s8), and later writes ME AND under them and cannot finish (s30). Her drawing stands on a small board leaning on her crayon tin: our camera cannot look down at a desk, so a drawing lying flat could not be read. That shot sits on "She doesn't know why she does that", so the line covers the drawing as well as the chair;
   - the register has one empty ruled line with a rubbed-out smudge, right above JUNIE, and the pen jumps over it on the word "skipped" (s22, 0.66 s: one jump, one tick);
   - **Miss Hale can see him.** On "She always has." she turns back and looks straight at him for one beat, sadly, then closes the register (s24). It makes her rule a kindness;
   - on "she gets" he slides off the chair and takes one step back from it, with the open door bright behind him (s32). He does not walk out on screen;
   - **the last shot: Junie does not slide over.** She has the whole chair and still sits on half of it. She turns to the empty half, leans toward it, and sits back where she was as the camera moves in (s33). The other ending is that she slowly moves to the middle. I think staying is the one people will comment on;
   - another class crosses the far end of the hall in a line (s9), and the hall has hanging lamps that sway in every shot there. He is alone in the hall, and your rule of today asks for a second mover and a moving world in every shot.
6. **"Tomorrow" is not explained by anything in the picture.** The line stands on its own: he counted, so he goes.
7. **Red is used for nothing else in the school.** Uniforms are grey, walls cream, his coat navy. The only red is the jumper, in the photos, in her drawing and under his coat.
8. **Two children on one chair has to be tested first** (s27-s28). Two child bodies side by side are 3.0 studs and the seat is 3.5, but with the bodies touching there is no room for an arm between them. So while they share the chair (s28-s31) each one's inner arm is made invisible and the two shoulders cover the join. I send you a test still before that scene is staged.
9. **To build and show you before their scenes are filmed:** this year's class photo and the five in the hall (real pictures of the built cast on the school steps, with the same boy in the same pose in each), Junie's drawing in two stages, the register page, twelve faces for the boy, three for Junie, two for Miss Hale.
10. **Twenty-one children are on screen in the classroom wides.** That is the heaviest cast of the three videos; I will tell you the recording time before the first scene.
11. **Nothing is built.** No set, cast or look has been checked in Studio. The first thing you get when Studio is free is one look still per set beside Old Souls. Nine things in this plan can only be settled by a still:
    - whether the glare bar hides the face and the jumper cleanly;
    - whether two children fit the chair with their inner arms hidden (s28-s31);
    - how many red jumpers read along the wall (s16);
    - how his block arms carry a photo (s16) and hold it to the wall, and whether the lower red jumper clears the captions (s18);
    - whether his raised hand sits in Miss Hale's close-up (s24);
    - whether his block hand on the zip leaves the red showing (s20);
    - whether ME AND reads above the captions (s30);
    - whether Junie shows through the window glass and over the sill (s25);
    - whether the empty half of the seat reads (s27, s33).
12. **The reference clips were re-opened on 2026-12-25.** A helper agent pulled the frames of all 22 clips and checked the old notes against them. Six notes were wrong and most of the rest gave the wrong length: three clips pull back and one stands still where the notes said push, and four hide a cut. The corrected notes are in `lab/os_clip_notes.json`. Where a rule asks for more than the clip does, the row says the extra is ours. Where a row pushes clearly less than its clip, the row says that too: the clip is copied for its framing and staging, and your rule of today says the added movement must not come from bigger zooms. I read the helper's written report; I did not look at the frames myself.
13. **Music is proposed, not chosen.** The same two songs you picked for Streetlight (the One More Second pair), swapping on "I looked down." at 21.30 s (s19). I have not heard them against this voice. Every sound, shot by shot, and the one sound the library lacks (a coat zip) are in [sounds.md](sounds.md).
14. **The reviewer agent has failed this plan five times on paper** (18, 14, 19, 12 and 18 faults). The fifth pass found 5 of the earlier 12 fully fixed and 18 faults left or new, nine of them blocking. The main ones: the plan was written before your more-movement rule of 2026-12-26; two photos held one under the other did not fit the picture with his shoulder in it; his whole figure could not be seen through the window past Junie; the drawing board stood between the lens and him; with two bodies touching, their inner arms sat inside each other; Miss Hale's arm covered the card she taps; the boy in the photos was too small to read along the wall. All 18 are answered in this text. **No reviewer has read this text.** The reviewer cannot judge anything that moves.
15. **One pacing rule is not met, and I am not hiding it.** The stage rules ask for holds of 2 to 2.8 s on the story-turning lines. This plan has one (s4, 2.12 s) and the last shot. At exactly 0.90 shots a second, every longer hold costs a cut somewhere else and drops the cut rate under the other rule. Say which rule gives way, or accept it as it is.

## Not in this plan yet
- The 10 fps sheet of our first 3.4 s beside Old Souls' first 3.4 s (stage 5 pacing box): made once s1-s4 are staged.
- Six planned frames beside six Old Souls frames (stage 5 "compare before sending"): made from the gate stills once the look passes.
- The sounds are on paper in [sounds.md](sounds.md); they are timed to the real action when each scene is staged.
