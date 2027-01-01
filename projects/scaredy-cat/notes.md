# Scaredy-Cat: notes

## Voice take 1 (2026-12-30)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 1828 credits. Flow iaxu7yo4n6O86nyOiyGP. Raw 191.3 s, 569 words.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 457 489 1.1 0.35 1.0 0.5` (slow part = "And then I got it" to "And Wren laughed."). 1.2 gave 223 wpm, too fast.
- Voice files stay out of git (`audio/scaredy-cat/`).

## The whole video, start to finish (2026-12-30 19:25 to 2027-01-01)
zaiyh on the finished draft: "Alright, draft 3 is good enough for a final. However, we still have more improvement for the next video. Please log everything done in here. Obviously at the end, but it's an improvement for the better, but we're not there or close yet."

**What was made:** 107 shots, 4999 frames, 166.6 s, script version 24, one song, one-word captions.

| Stage | When (commit times) | What happened |
|---|---|---|
| Script | 12-30 19:25-20:43 | 24 versions, many reader tests; zaiyh ended it: "I think we are on a wild goose chase tbh" |
| Look, voice, plan, sets | 12-30 20:44-22:00 | all sets built and shots staged before any picture was judged in motion; the opening was nearly all close-ups, the first mittens were rejected |
| New workflow | overnight to 12-31 05:42 | shot cards, rough cut, briefs, `record.py` |
| Rough cut | 12-31 05:42-08:32, version 2 at 15:55 | then animals, railway, contact and new angles on finished stills: 7 hours of rework |
| First clip | 12-31 16:12-20:44 | five versions; cameras accepted at 3, movement at 5 ("The movements look miles better") |
| Bridge | 12-31 20:44-01-01 01:36 | three versions; the laughing school stood still, then was flat |
| The rest | 01-01 01:25-04:45 | acting, effects and recording of about 80 shots |
| Drafts | 01-01 04:48, 07:10, 08:36 | three; 2 fixed the wrong thing ("loop") |

Hours by the clock: about 37 from start to draft 3, nights included. Worked hours were not measured; either way far over the budget of about 6.
**Biggest waste:** finding out how good a place, an animal or a walk must look AFTER it had been copied into many shots: angles on about 47 shots, sliding feet, the school twice, props in three rounds.

**What got better** (zaiyh's words): movement on planted feet ("miles better"), backgrounds ("The backgrounds are nice"), sets ("the quality of our sets are a lot better").
**What is still behind:** props, set layout, effects, sunny shots that look clean and flat, cameras ("it still looks like Old Souls has better").

## For the next video, in this order
(By stage, with the tools and traps: `workflow/start-kit.md`.)
1. **One finished shot per place before that place is used again.** Real props, side light, one effect with a cause, real acting, filmed, beside a reference of the same kind. Only then the other shots there. My proposal; not tried yet.
2. **Daylight is planned like night:** sun from the side, one bright patch, darker edges, something overhead, something near the lens (`set-building` step 8). Our sunny shots were the weakest.
3. **Footprints from the first stage on** (`plant`, `tread`, `walk` in `studio/acting.luau`), never `at()` alone for a standing person.
4. **Props and effects are on the card before the rough cut,** not added at the draft.
5. **Script: two or three versions, then zaiyh reads.** Reader tests did not settle it.
6. **An unclear word from zaiyh is measured or asked before anything is changed** ("loop").

## Known faults in the final (not fixed: a yes on the draft locks it)
- s34: the boat's wake looks like dashes. s94-s96: sleepers flash past. s95, s96: white icicles by his feet. Some dust is large near the lens.
- s5 and s95: the camera does not do the move on its card. `look_check` and `video_check` fail.
- s99 and s102: the small writing on the worksheets and the tag is made up by me (the tag says WREN + ME).
