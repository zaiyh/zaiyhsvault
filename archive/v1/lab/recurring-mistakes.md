# Recurring mistakes: what zaiyh keeps having to catch

The 1,400 lines of `lab/lessons.md`, boiled down to the kinds of mistake that came back (2026-12-26). The session brief prints the
rows of the next stage; the reviewer checks every row. A new rejection makes a row stronger; it only adds a row when none fits.
"Caught by": **gate** = a hook stops it; **script** = a check I run; **eyes** = the reviewer and I must look.

| Stage | Mistake | Where it happened | Do this | Caught by |
|---|---|---|---|---|
| 0 | Skipping steps, or working with the hooks off | Class Photo, One More Second, Star Gap | session brief at the top of the chat, or run it by hand; checklist posted first | gate |
| 0 | Hours far over the promise | Star Gap, One More Second 42 h, Streetlight 30 h | layout and one sample right before building many; measure seconds per frame before giving a time | eyes |
| 1 | An ending or last line that doesn't connect | Streetlight | the last line answers the first; read it as a stranger | eyes |
| 3 | A set, not a world: tight streets, no land, empty, houses out of line | Streetlight x4, One More Second, Royals | layout from Old Souls in numbers, seen from above and at eye level, before dressing | eyes |
| 3 | Bland props and plain shapes | Back Row shoes, Shield Summon weapons, One More Second, Streetlight rooms | close still beside an Old Souls prop: silhouette part, second material, stepped edges | eyes (detail pages) |
| 3 | Grain, smear, ragged edges | Star Gap, Memory Shop V1 | clean smooth materials, no blur; look at the 100% crops. No number we have catches this | eyes (detail pages) |
| 3 | Walls that flicker | Shield Summon x2, Streetlight | `ZF_ROOT=<this set> zfight_fix.py`; flicker_check on the recording | gate |
| 4 | Hair: scalp showing, add-on hair, two colours, over the eyes | Memory Shop, Shield Summon x3, Eyes Down, Back Row | head-size stills from front, back, side and above, for every person, extras too | eyes (detail pages) |
| 4 | Faces boring, faint, or not matching the moment | Back Row x2, One More Second | a bold face per beat, checked in a recorded close-up against the plan row | eyes |
| 4 | A walk or run that slides or has no weight | One More Second, The Well | 8 frames in a row beside an Old Souls walk before any shot uses it | eyes (motion pages) |
| 4 | Sizes wrong, things sideways or coming off bodies, squashed seats | Back Row x3, Eyes Down, Shield Summon | measure beside a person; look from the shot's own lens on a posed body | script + eyes |
| 5 | Hands stop short of what they hold, a body hangs over its seat or bike, a hug hides both faces | Memory Shop first stills: 34 of 58 shots | an arm that is only AIMED does not arrive: bring the body to the thing (`hold()` in Memory Shop's rest_body.lua), then measure every hand (`reach_check.py`) before the reviewer sees it | script + eyes |
| 5 | The first frame shows the edge of the set (grass, wall ends) before the push moves in | Memory Shop s6 | look at frame 1 of every shot, not only the middle | eyes |
| 5 | No wides, shots closer than the plan | One More Second (0 wides) | paper size is binding; shot_mix on each scene as it is staged | gate |
| 5 | Not enough movement | The Well 31%, Back Row 52%, Memory Shop V1 86% | whole body + a second thing + the world, moving on frame 1; aim for 100% of Old Souls, never by zooming | script + eyes |
| 5 | An approved shot changes because the set around it was built later | Memory Shop s5 (the new town showed through the window) | record approved shots with only what stood there when he said yes; run approved_check.py on every new set of stills | script (approved_check) |
| 5 | See-through things vanish behind a window (names off the jars) | Memory Shop s11 | Roblox "Glass" hides anything transparent behind it: panes the lens looks through are SmoothPlastic at 0.9+ | eyes |
| 5 | A face that never loaded keeps the last one (Mum in tears at breakfast) | Memory Shop s32, s34 | check that the face name exists in FACES before using it; look at every face at full size | eyes |
| 7 | An approved shot changed and I said it had not | Memory Shop (a leftover bike hung across shot 1) | approved_check against the clip he said yes to; checks clean up after themselves | gate |
| 7 | A check passed on the wrong thing | flicker scan on another set, look_check averaged over sets | the result names what was measured: read it | script |
| 7 | Something over the lens, blank frames, late cuts | Eyes Down, Shield Summon (731 frames), Streetlight (27 cuts) | cut_scan, then first, middle and last frame of every shot before the long recording | script + eyes |
| 8 | Build-ups, hard clicks, quiet music, glitched sound | Streetlight x3, One More Second | level layers, soft openings; phone_mix_check and sound_match; say plainly that I cannot hear it | gate + zaiyh's ears |
| 8 | Sent knowing it was off, or without the full file, titles or thumbnail | Star Gap, Streetlight | say what is unverified; the final goes with everything stage 8 lists | gate + eyes |
