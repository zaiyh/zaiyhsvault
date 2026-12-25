# Class Photo: sounds and music on paper

Written 2026-12-25 from the shot plan ([shots.md](shots.md)), before anything is built. Times are shot starts from the
plan; each sound is re-timed to the real action once its scene is staged, then goes into `sounds.json` for
`scripts/mix_audio.py`. Nothing here has been listened to in place. Sound names are files in `sfx/` (`sfx/usage.md`).

## Music (proposed, zaiyh to confirm)
- The two One More Second songs, as zaiyh chose for Streetlight on 2026-12-24 ("use the same soundtrack from the last
  video made"): `audio/one-more-second/music_upbeat_beginning.m4a`, then `music_sad_ending.m4a`.
- Swap at 21.30 s, on "I looked down." (s22), with the 1 s crossfade the mixer does. 21 s of the first song, 15 s of the second.
- After the last word the second song fades under the 1.5 s of black.
- Phone check at the final: each song 8 to 14 dB under the voice through a 350 Hz high-pass (stage 8).

## Sounds, shot by shot
| shot | from (s) | what happens | sound | note |
|---|---|---|---|---|
| s1-s8 | 0.00 | the classroom, everyone writing | `room_tone` for 8.5 s, `marker_write` very low | no chatter: heads are down |
| s1-s2 | 0.30 | his hand taps along the glass, counting | `click` five times, the last at 2.3 s | the taps are the rhythm of the opening |
| s3 | 2.74 | he points along the desks | `whoosh_quick` | |
| s5 | 4.46 | Miss Hale gets up and walks to the photo wall | **missing: a chair scraping back**, then `step_2`, `step_4` | |
| s6 | 5.18 | she taps the card | `click` twice | |
| s8 | 7.33 | the open door, the empty corridor | `school_hall` for 1.2 s | faint, from outside the room |
| s9 | 8.49 | he hurries to Junie's desk | `tiny_feet` | |
| s10-s11 | 9.87 | she picks the red crayon and colours | `marker_write` for 2.4 s | |
| s12-s21 | 12.31 | the hallway | `school_hall` for 9 s | quiet and empty: a long echo, no children |
| s12 | 12.31 | he runs in and slows | `footsteps_hall` for 1 s | |
| s13 | 13.36 | he rubs the dust off the glass | `whoosh_quick` | stands in for a sleeve on glass |
| s14 | 14.12 | he counts the faces | `click` three times | the same taps as the opening |
| s15 | 15.46 | fast sidestep to the next frame | `whoosh_short` | on the fast camera move |
| s16 | 16.37 | his hand lands on the last face | `click` | |
| s18 | 17.88 | the boy in the back row | `whoosh_air` | on the fast camera move; the hall bed drops out here |
| s19-s21 | 18.57 | three photos, the same boy | `heartbeat` for 2.7 s | low |
| s22 | 21.30 | he looks down | nothing | the music swaps here; one beat of quiet |
| s23 | 22.28 | the zip comes down, red wool | **missing: a coat zip** | the loudest sound in the video |
| s24-s27 | 23.22 | roll call | `room_tone` for 4.2 s | |
| s24 | 23.22 | hands go up along a row | `pop_soft`, `pop_c`, `pop_soft` | one per hand |
| s25 | 24.18 | the pen jumps the empty line and ticks JUNIE | `marker_write` cut to 0.2 s | |
| s27 | 25.67 | Miss Hale looks at him, then closes the register | `book_thud` at about 27.0 s | soft |
| s28-s36 | 27.40 | the window corner | `forest_birds` to the end | very faint, through the glass |
| s28 | 27.40 | Junie hops onto her chair | `step_3` | |
| s29 | 28.22 | she lays the drawing flat | `page_turn` | |
| s31 | 30.74 | he sits; his coat slides off | `pop_soft_in` | very quiet |
| s33 | 32.76 | she writes ME AND, the pencil stops | `marker_write` for 1 s, stopping dead | |
| s35 | 35.04 | he steps back into the doorway | `step_5` | the last sound he makes |
| s36 | 35.70 | Junie alone on half her chair | birds only, fading under the black | |

## Missing sounds (to make or find before the first scene)
1. A coat zip pulled down in one go (s23).
2. A wooden chair scraping back (s5).

Not used, by zaiyh's rule in `sfx/usage.md`: risers, the transition sound, dings.
