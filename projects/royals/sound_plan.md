# royals sound plan (draft 1, 2026-12-10; awaiting zaiyh)

**zaiyh, 2026-12-10: remove the risers.** Every riser below (riser, riser_fear, riser_burst, warrior_risers) is out of the mix; the hits, booms and layers stay. **Also no dings** (bell_pop, magic_shimmer: zaiyh, 2026-12-10).

Shot numbers are the rough board's (beats.md, timed to the sped-up voice-over, 2:29). Sounds come from `sfx/` (usage.md);
zaiyh's notes: "wild SFX + impact frames, Warrior risers" and a big, emotional ending walk. Effects sit under the voice
(-10 to -14 dB for world sounds, pack sounds at their usage.md levels). The pack's rules hold: vary the pops, risers END
on the cut they lead into, `transition` on a change of place or time.

## Background layers (world sound, each runs for its scenes)
| Scenes (shots) | Layer | Level |
|---|---|---|
| Courtyard, classroom, roof (2, 6-9, 14-17, 25-39, 47-57) | `school_hall` far under; `wind_soft` on the roof | -20 / -18 |
| Gray streets (3, 10, 12-13, 40, 72-74) | `room_tone` (a quiet street) | -18 |
| The hut at night (18-24, 41-46) | `wind_soft` | -18 |
| Kitchen (47-52) | `pan_sizzle` once, then `school_hall` | -16 |
| Bell tower night (59-68) | `wind_soft`, `lantern_creak` on Lina's lantern | -18 |
| Hut fire (75-90) | `fire` | -12, up to -8 on "Our hut was burning" |
| Rage (91-98) | `electric_crackle` under the aura, `fire` cut dead on "The fire around me just went out" (98) | off |
| City road (99-106) | `wind_soft` only: the walk is quiet so the booms land | -20 |

## Moments
| Shot | Line | Sound |
|---|---|---|
| 1 | In my kingdom, a crystal decides | `riser` ending on "it cracked" (4) |
| 4 | When I touched it, it cracked. | `crystal_crack` + `telescope_clang`, impact frame |
| 9 | Never outshine the royals. | `riser_01` (warrior) short, `camera_shutter` on the push-in |
| 12 | Then they're never seen again. | `riser_fear` tail, cut dead on the cut |
| 13 | My name is Ren. | `transition` |
| 17 | He calls me Gray Boy. | `pop_c` |
| 26 | Then Aldric called my mom a beggar. | music drops out (`bed` -99), one `crowd_gasp` |
| 27-36 | the duel | as the fight test: `sword_shing`, `whoosh_quick`/`whoosh_air` on the moves, `telescope_clang` + `cannon_fire` on the clash, `fire_whoosh` + `thunder` -14 under the gold fire, `magic_shimmer` on the aura; warrior riser into "One hit" (31) |
| 33 | Nobody clapped. | silence: everything off for the line, `wind_soft` only |
| 37 | It felt amazing. | `riser_burst` ending on "I was the strongest kid" (39) |
| 41 | Mom's hands were gray again. | `transition`, music down |
| 43 | She coughed | `cough` |
| 45 | the royals burned our house down | `fire` swell, `riser_fear` from 44 |
| 47 | Then came Lina. | `bell_pop`, music back warm |
| 50 | She saved me the biggest bowl | `pop_soft` |
| 54 | On day thirty, she made one. | `magic_shimmer` |
| 56 | the pigeons flew off | `wings_flutter`, `kids_laugh` short |
| 57 | a blue ribbon on my wrist | `pop_soft_in` |
| 59 | a note in her locker | `click` (locker), `camera_shutter` on the handwriting (60) |
| 62 | I never wrote it. | `riser_fear` building to 63 |
| 63 | At midnight, the bell tower fell. | `wood_collapse` + `thud_pile` + `thunder` (the crash), impact frame |
| 67 | A gold thread. | `magic_shimmer` low |
| 70 | So I stopped. | music off, `clock_tick` under 70-72 (the year passing) |
| 73 | I walked home with a cake. | `transition`, music back light |
| 76 | A royal crest was nailed to the gate. | `telescope_clang` (the nail) |
| 77 | The cake hit the mud. | `splat` |
| 79 | A thin gray light | `magic_shimmer`, `riser_fear` 79-82 |
| 84 | Gold isn't born. It's taken. | `camera_shutter`, music cut (`bed` -99) |
| 85-90 | It drains them ... Her spark was getting loud. | a warrior riser (long) under the reveals, ending on "It cracked" (90) |
| 90 | It cracked. | `crystal_crack`, impact frame |
| 92 | Never show them all of it. | `heartbeat`, twice |
| 95 | Dad's ring split in half. | `crystal_crack` + `metal_clatter` |
| 96 | Everything went white. | `cannon_fire` + `thunder` + `riser_burst` peak, white impact frame |
| 97 | Not gray. Not gold. White. | `magic_shimmer` on each word |
| 98 | The fire around me just went out. | everything off, `hiss` (the fire dying) |
| 103-105 | Boom. ... Boom. ... Boom. | `boom_deep` on each "Boom" (+ `thunder` under the last), a `riser` into each |
| 106-107 | They told us ... whose light it was. | music back for the last line, fade out on the crystal |

## Music
zaiyh (2026-12-10): "Fallen Down" (the full cover, ../../../undertale-fallen_down_but_more_comforting.wav from the vault), 7 dB under the voice; the bed cues in make_sounds.py cut it on the bell tower, "Gold isn't born" and bring it back for the walk and the last line.

## Fetched for royals (2026-12-10, CC0, credits in sfx/credits.json)
cough, wings_flutter, wood_collapse, electric_crackle, boom_deep, fire_whoosh, heartbeat, crystal_crack (listed in sfx/usage.md).

- 2026-12-10 (zaiyh): no transition sound either (all 8 removed). Hook: music 6 dB down and the wind at -26 until shot 4, so "Extraordinary." isn't cut off; the mixer dips the music 5 dB under speech with a slow 0.6 s return.
- 2026-12-10 (zaiyh): the music is NOT cut for the fight; it plays on through shots 26-37.
