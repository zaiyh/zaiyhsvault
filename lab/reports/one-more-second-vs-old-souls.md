# One More Second (final, 2026-12-24) vs Old Souls

zaiyh, 2026-12-24: "This is the final. This video's done. Compare this whole entire video with old souls, see what you
did wrong, make lessons on that."

Measured on the shipped video (`renders/one-more-second/One More Second - with music, full quality 2026-12-24.mp4`,
83.2 s) and its 2,463 recorded frames: video_check and look_check on the whole video, shot_mix on the real cameras,
a camera tracker on every shot (same tool as `out/ref/os_cam.json`), voice and music levels with ffmpeg. Looked at:
one middle frame of each of the 59 shots beside the Old Souls shot sheet (`out/ref/os_mids_0.jpg`). Not done: nobody on
my side watched or heard it play; zaiyh did.

| | Old Souls | One More Second | |
|---|---|---|---|
| length | 171.9 s | 83.2 s | |
| shots | 139 | 59 | |
| shot length, mean / median | 1.23 / 1.07 s | 1.36-1.39 / 1.23-1.40 s | slower; gate is <= 1.3 s |
| wide / full / waist / close / insert | 25 / 30 / 20 / 10 / 15 % | 0 / 31 / 61 / 3 / 5 % | FAIL |
| shots closer than their paper size | - | 25 of 59 | FAIL |
| shots that push in / pull out | 67 / 14 % | 76 / 12 % | same habit |
| size of the push or pull (median / p75 / p90) | 12.5 / 27 / 40 % | 7.7 / 16 / 28 % | about 0.6x |
| pan, frame widths | 0.09 / 0.15 / 0.29 | 0.06 / 0.10 / 0.17 | about 0.6x |
| camera speed | 4.9 / 7.3 / 12.2 | 3.5 / 4.6 / 6.9 | about 0.7x, no fast shots |
| roll, degrees | 0.7 / 1.6 / 5.1 | 0.4 / 0.75 / 1.4 | no roll shots |
| near-static shots | 11 % | 6 of 59 (s14 s39 s44 s52 s55 s56) | ok |
| motion inside shots | 5.53 | 5.38 (97 %) | PASS |
| frozen frames | 1.9 % | 0.0 % | PASS |
| whole-frame jumps inside a shot | 0 | 30 (s8 s16 s25 s28 s29 s34 s36 s40 s42 s44 s47) | FAIL |
| sharpness | 1.00 | 0.82x | FAIL (band 0.85-1.15) |
| detail / brightness / black share | 1 / 1 / 18.0 % | 0.98x / 1.08x / 18.1 % | PASS on the average |
| black share per set, graded by eye | 18 % | entry 12 %, hall 33 %, storage 41 % | hall and storage FAIL |
| captions | one white word, every word | none | MISSING |
| voice pace / median pause | ~205 wpm / ~0.3 s | 204 wpm / 0.31 s | matches |
| music under the voice on a phone speaker | clearly audible | song 1: 10 dB under the voice; song 2: 26 dB under (near silent), lifted to 17 dB under in the last copy | song 2 FAIL in the first music cut |
| channels | stereo | mono until the last copy | fixed in the last copy |
| sound effects | fit every action | rewind only (3 places); no click, bell, brakes, steps | MISSING |

## What is wrong next to Old Souls, by how much it shows

1. **No wide shots, almost no inserts.** Old Souls opens every place with the place and cuts away to objects (rocket,
   poster, clock, sign) about one shot in six. Ours is a face or a chest in 64 % of shots; three shots are the back of
   a head filling the frame; people are cut off by the frame edge. The paper plan had the wides; the cameras were
   pulled in while staging.
2. **No captions.** Every Old Souls frame carries one white word. Ours went out with none, because the "as it is" cut
   was joined straight from the recorded frames and never went through the caption step.
3. **Crushed, hard picture.** Hair and dark clothes are flat black shapes and the colours are pushed; Old Souls is
   softer and warm with shading left in the darks. The whole-video average hides it (black 18.1 % vs 18.0 %); per set
   the hall is 33 % and the storage room 41 % black. Sharpness 0.82x.
4. **The camera moves less.** Same habit (push in), about 0.6x the size and 0.7x the speed, and no roll or whip
   shots at all, so the action beats (the car, the catch, the Man) are filmed like the talking beats.
5. **30 whole-frame jumps inside shots** against 0. The ones I looked at are a fast pan, a head turn and a face swap
   happening in one or two frames: movement with no in-between frames.
6. **Sound is thin.** One effect in the whole video; the second song was near silent on a phone; mono.
7. **Cuts are a quarter slower** (median 1.40 s by the shot list, 1.07 s in Old Souls). The approved plan was already
   that slow.
8. **Four sets** (street, school, house, the Man's room) against a new set for almost every beat in Old Souls.
   Not measured further.

Reported by zaiyh and not located by me: "glitching things in the background", "some of the animations are clunky".

## How it was made, against the rulebook

- 42 hours from the first commit to the final; the budget in MASTER-PROMPT 5b is about 4 hours for one minute.
- Gates never passed: look gate, storyboard sent, reviewer run, V2 yes, V3 yes. It shipped on zaiyh's "good enough to
  pass for now... this video needs to get out" and "This is the final."
- Latest checks: overlap PASS, tech PASS, video_check FAIL, shot_mix FAIL, look_check FAIL, tune_check FAIL.

Lessons: top of `lab/lessons.md`, 2026-12-24 "One More Second final vs Old Souls".
