# Notes

- 2026-12-29 idea: from sin-eaters. zaiyh wanted something people rarely do, only if that kind of story does well, and nothing that reads as reused content.
- Holes left open for comments: does Dad take the bite; why he hid it in a house with a pie-eater; who gives a nine-year-old this job; why nobody arrests Mr. Finch.
- Hole closed: the boy's bite is what made Dad forget, so Dad whistles the next morning.
- Drafts and search results: `workflow/story-ideas-2026-12-29.md`.

## Voice take 1 (2026-12-29)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 562 credits. Flow 1nVYtnGcA2dfH4RLzs5Q. Raw 60.8 s, 168 of 168 words found.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 117 167 1.25 0.35 1.05 0.5` (slow part = "There was a little red collar" to the end).
- voice_check PASS: 48.0 s, 213 wpm. listen.py: every word found. Nobody has listened to it by ear. `audio/pie/` stays out of git.

## To fix in the plan before anything is built
- Lens heading and place in every row (stage 6 rule from zaiyh's Monster Dad note, 2026-12-29). 21 of 35 shots are in the kitchen: use all four sides.
- Wides are 6% of the time (target about 25). s29 is 3.3 s on the real voice (limit 3).

## Props (2026-12-29, Blender only, none in Studio yet)
- `scripts/blender/props/pie_kit.py`: pie_whole, pie_cut, pie_slice, pie_slice_bit, pie_tin. One pie, really cut; all share one origin, the gap faces -Y. pie_whole at a small scale is Miss Bell's.
- `scripts/blender/props/biscuit_kit.py`: biscuit and duck (`--parts`, with pivots for legs, head, ears, jaw, tail, wings), biscuit_collar, big_fork.
- `scripts/blender/props/piehouse_kit.py`: mint_fridge and vault_door (`--parts`, doors and wheel turn), money_sack, gold_watch (fits an R6 arm end), dog_bowl, pie_card_blank, pie_card_finch.
- `projects/pie/studio/grey.py`: grey stills of the risky shots, with the tested camera and body places.
- Build into `out/pie/props/<x>` and copy, so `library/props/_sheet.png` is not overwritten while other chats use it.
- The car can be `library/props/oms_car` (already made for One More Second), in another colour with one cracked headlight.

## Timed reel (2026-12-29)
- Frames: `studio/reel.py` (Blender, 3 a shot, 3 runs side by side), then `scripts/reel.py pie --sheet`. Voice only: the effects track is silence until sounds are chosen. `scripts/reel.py` now reads codes like s29b.
- Found by the reel: the note's words in s18 must sit above the caption line; in s16 the fridge (7.9) needs the boy on something 3.5 high; in s30 the boy stays at the edge or he hides Dad.
- Left for the real build, no more grey rounds: s16 raised arm covers part of his face; s35 Dad's back needs a shoulder and gripping arm; s33 gap sits at the side of the plate.
- Ending: cut as the last word goes quiet, 0.12 s after its timestamp (47.85 s). zaiyh: "No I want the vid to end at the last cut", "Last word it keeps my retention higher".
