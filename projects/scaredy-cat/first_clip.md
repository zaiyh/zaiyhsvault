# First clip, s1-s13: cameras against an Old Souls opening (2026-12-31)

Reference: the first 19 s of `reference videos/old-souls.mp4` (o1-o16, cuts found by eye) and `os-skins`. Ours: old lens (rough cut 2) against new lens,
every third frame of all 13 shots, eight in a row beside the reference. Pictures are in `out/scaredy-cat/clip/` only: no reference frame goes in the repo.

**What theirs does, measured on the 14 readable shots:** 77% plain zooms, 15% slides, 15% rise or drop, middle speed 13.4% of the frame a second. Looks down from a high
three-quarter on a diagonal; something near is cut by the frame edge (crib rail, table, chair); the person low in the frame with a place behind; the size or the side changes
at every cut; one light or effect on most lines. Frame by frame their first shot whips in for
about 6 frames (77% of the frame a second, rolled) and then settles at 6%; after that every shot moves at one even speed, 4% to 37%, never easing in or out.
Ours ran 31% (s1), 43% (s3) and 31% (s5) before this was measured. Now s1 whips in for 7 frames and settles, and s1-s10 run from 8% to 35%. **What it does not have:** a day outside, a lens low on the ground, or a crowd. Those are ours.

| shot | what theirs does better | what ours changes | verdict |
|---|---|---|---|
| s1 | frame 0 is rolled and levels out, so the first second moves (o1) | rolled start that whips in and settles in 7 frames, high over the flowers. The neighbour now walks toward us instead of away | tuned |
| s2 | near rail between us and the person, seen from above (o5, o6) | high inside the garden: pickets and the dog's back pass near the lens, his face is clear, houses fill the top; it follows him as he jumps back (slide left, the card said right). Two lenses lost: today's (his arm hid his face) and a low one (a third of the frame was sky) | new wins |
| s3 | person low, light climbing (o4) | kept boots to eyes; the letters start beside him, so his mouth is clear while the frost climbs | tuned |
| s4 | looks down on the burst, which fills the picture with light and pieces (o4, o6, o10) | from above, dog, hat and girl on one side, him on the other; 170 chips, a short flash, he turns to us laughing; arc right with a pull on the burst. A low lens lost (empty sky) | new wins |
| s5 | an object crosses near the lens, then the face (o13) | from his side: starts low by the can, the wasp comes in huge past the lens, the lens rises and swings round to his crossed eyes | new wins (version 2) |
| s6 | the thing in front is bigger than the person (o11) | slow pull, 15% a second instead of 25%; the big flowers sit beside and under the lens, so nothing sweeps across him; sprinkler over him | new wins (version 2) |
| s7 | high three-quarter, face off centre, a place behind (o2, o13) | from above, sliding along the arm from the bird to his face, flowers near, street and bus behind. A low lens lost (half the frame was sky) | new wins |
| s8 | over somebody's shoulder to the people who matter (o7) | the lens stands beside his frozen arm; the boy is now the short-haired one (K5, the man's son in s9), so three faces, the fish and the sag all read | new wins (version 2) |
| s9 | diagonal rows that lead away (o1) | longer lens from further back and higher: the fence is a thin strip, and four capes in four colours can be counted down the row | new wins (version 2) |
| s10 | the big thing near, the small person beside it, seen from above (o13) | starts high and drops to the dog's face as she pats it, the dog nearer than her. A low lens lost (empty sky) | new wins |
| s11 | background change behind the head (o15) | kept today's low lens; the house in shade is lit; both stay inside the frame | tuned |
| s12 | - (no action shot in theirs) | lens down at the water, wave in front, shark right over it, Wren small on the beach | tuned |
| s13 | high three-quarter on someone lying down (o2, o3) | he faces us asleep, cheek on the mane; the pull uncovers Wren stiff behind the bars | new wins |

## Checks, no waiver used (2026-12-31)
- **s1-s13 `record.py --check-only`, 16:39:** size, camera, people, rigs PASS; flicker PASS on STREET, SEA and ZOO (was 34, 13 and 8 pairs). s2, s4, s7 and s10 got higher lenses after that.
- **s1-s10 recorded 17:03 (439 frames) with those lenses:** the same five PASS. Speeds in % of the frame a second: s1 8, s2 15, s3 35, s4 16, s5 19, s6 25, s7 19, s8 9, s9 15, s10 20.
- **After recording:** 0 frozen frames, none over 8% burnt white. `video_check` FAIL: 16 jumps, all at the whip-in (s1), the dog's leap (s2), the ice burst (s4) and the fast pull through
  the flowers (s6), and a middle shot length of 1.32 s against about 0.8. `flicker_check` LOOK.
- **`look_check --day` FAIL:** brightness 1.01x, black 8.2 against 8.1 and burnt white pass; sharpness 3.43x and detail 2.27x are over the limit. Old Souls is a small compressed copy and ours are raw
  1080p frames of grass, flowers and paving. Not softened to get a pass.
- **s11-s13 are not recorded:** 576 frames is over the 450 allowed before zaiyh's yes to a first clip.

### Version 2 (17:37): s5, s6, s8, s9 redone, the other six locked
- `record.py` PASS on s1-s10, then again on s5 and s6, no waiver. Speeds: s5 7 to 12 (the ruler finds it hard to read), s6 15, s8 8, s9 9.
- `video_check` FAIL: 7 jumps, was 16, all in the locked s1, s2 and s4; middle shot length 1.32 s. Frozen 0, burnt white PASS.
- `look_check --day` FAIL: sharpness 3.58x, detail 2.29x; brightness 0.94x, black 9.1 against 8.1 and burnt white pass.
- `flicker_check` LOOK: sheet opened. The biggest mark, the house wall in s5, was looked at six frames in a row: the boards slide past, nothing blinks.
- Clip: `out/scaredy-cat/clip/scaredy-cat first clip s1-s10 v2.mp4`; frames in `rec3`.

### s4: "fix the hat on the dog" (zaiyh, after version 2; recorded 18:05)
- The hat hung at a fixed spot in the world and was as wide as the dog. Now it is 56% of that size and fixed to the dog's own mesh, front tipped 20 degrees down to the brow, brim just over the collar.
- Measured on exact collision copies: 0 contacts at 8 moments, drift from the head under .001 studs, smallest gap under the brim .06.
- She holds it by the brim and lets go at .34 s; it lands at .5 s. Her hand cannot reach the head: 3.2 studs away, arm 1.7, the dog's body between.
- `record.py` PASS on s4, no waiver. Only the hat and its shadow changed in the picture. No other shot has a hat on the dog.

**Still behind theirs:** a warm light or an effect on nearly every line; ours is plain daylight.

## Changed from the card
- s4, s8, s9: people stand somewhere else (see the table). s8 the lens arcs right, not left, so his frozen arm stays at the edge. s9 the hooks hang nearer the door, so nobody walks through the hydrangea.
- s6: a sprinkler, not on the card.
- s2, s4, s7, s10: higher than first drawn. Beside theirs, the biggest thing we lost on was the top third of the frame: empty blue sky at eye level, a place in theirs. s7 comes out wider than its M.

## Light
The recorder darkened the picture on 12-30 (brightness 36-38 against 51 by day in Old Souls) because of its own default polish, made for indoor rooms. With `REC_POLISH=0` the
recording is the same as the stills (55). Every run here used that.
