# Raffle: sounds and music on paper

Written 2026-12-25 from the shot plan ([shots.md](shots.md)), before anything is built. Times are shot starts from the
plan; each sound is re-timed to the real action once its scene is staged, then goes into `sounds.json` for
`scripts/mix_audio.py`. Nothing here has been listened to in place. Sound names are files in `sfx/` (`sfx/usage.md`).

## Music (proposed, zaiyh to confirm)
- The two One More Second songs, as zaiyh chose for Streetlight on 2026-12-24 ("use the same soundtrack from the last
  video made"): `audio/one-more-second/music_upbeat_beginning.m4a`, then `music_sad_ending.m4a`.
- Swap at 22.05 s, on "That night," (s25), with the 1 s crossfade the mixer does. 22 s of the first song, 14 s of the second.
- After the last word the second song fades under the 1.5 s of black.
- Phone check at the final: each song 8 to 14 dB under the voice through a 350 Hz high-pass (stage 8).

## Sounds, shot by shot
| shot | from (s) | what happens | sound | note |
|---|---|---|---|---|
| s1-s6 | 0.00 | the town square, raffle day | `town_crowd` for 5.8 s | quiet bed |
| s1 | 0.00 | the raffle drum turns, the board flips to 42 | `wheel_spin`, then `click` on the flip | |
| s2-s4 | 1.16 | the ticket shakes, the fist closes | `heartbeat` for 2.8 s | low, under the voice |
| s4 | 3.14 | fist shuts on the card | `crunch` | very quiet |
| s7-s10 | 5.85 | the hill road | `wind_soft` for 3.9 s | the square drops out: the hill is quiet |
| s7 | 5.85 | the family climbs | `step_1`, `step_3`, `step_5` | |
| s8 | 6.58 | the big door opens | `door_creak` | |
| s9 | 7.75 | the gate shuts, the latch drops | `metal_clatter`, then `key_lock` | the loudest sound of the first ten seconds |
| s11-s21 | 9.78 | back in the square | `town_crowd` for 9.6 s | |
| s13 | 12.03 | the hand opens, the ticket falls | `whoosh_quick`, `pop_soft` as it lands | |
| s15 | 13.27 | Mrs. Pike screams | **missing: one woman's scream, about 1 s**; `crowd_gasp` under it | the crowd bed cuts out on the scream |
| s16 | 14.25 | her kids cry, the crowd claps slowly | **missing: two children crying; slow clapping** | `crowd_cheer` is the wrong sound: this clap is polite and slow |
| s18 | 15.99 | the Pikes climb | `wind_soft` for 0.9 s, `step_2`, `step_4` | |
| s20 | 17.91 | Mum and Boy walk home | `step_1`, `step_6` | |
| s22-s24 | 19.37 | River Street, the river behind the fence | `sea_rush` for 2.7 s, `forest_birds` under it | quiet: it is still a nice afternoon |
| s23 | 20.32 | Mum raps the SOLD board | `book_thud` twice | |
| s25 | 22.05 | the river comes over the bank | `sea_rush` rising, `wind_gust` | the music swaps here |
| s26 | 22.81 | water across the kitchen tiles | `water_splash` | |
| s27 | 23.40 | Mum wades in | `splash` | |
| s28 | 24.29 | she wades for the stairs with him on her back | `water_splash` twice | |
| s29 | 24.99 | up through the skylight | `ship_creak` | the skylight hinge |
| s30-s39 | 26.26 | the flooded street, the roof | `waves` to the end, `wind_soft` under it | fades out under the black |
| s31 | 27.34 | the floating chair knocks the sign post | `book_thud` | quiet |
| s34 | 29.84 | water at the gate | `drip` twice | |
| s35 | 31.32 | morning on the hill | `forest_birds` for 1.3 s | faint: birds only on the hill side |
| s37 | 33.28 | Mum waves with a teaspoon in her hand | **missing: a spoon on a mug** | optional |
| s39 | 35.32 | she pats her empty pocket | `pop_soft` | very quiet, on the pat |

## Missing sounds (to make or find before the first scene)
1. One woman's scream, about 1 s (s15). The story turns on this sound: it has to read as terror, not as joy.
2. Two small children crying (s16).
3. Slow, polite clapping from a small crowd (s16).
4. A spoon on a mug (s37), optional.

Not used, by zaiyh's rule in `sfx/usage.md`: risers, the transition sound, dings.
