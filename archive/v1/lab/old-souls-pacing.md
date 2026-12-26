# Old Souls pacing: how long shots last and where they cut (measured 2026-12-14)

Measured on 4 Old Souls videos (old-souls, ghost, hexed, skins) and on Star Gap V3, with whisper word timings.
Scripts: `scripts/roblox/pacing.py out.json video...` (cuts + words), `scripts/roblox/pacing_report.py out.json`.
Data: `lab/pacing.json`. Why: zaiyh said V3's cuts were too quick, worst at the start ("a slideshow").

## His numbers
- Shot length median 0.92-1.12 s (p25 0.6-0.76, p75 1.2-1.55), max 2.4-3.9. 4-5 words per shot, ~2 shots per sentence.
- 82-90% of cuts land within 0.12 s of a word START. 32-50% at sentence ends; the rest mid-sentence.
- Inside one sentence the cuts stay on the SAME place/subject (a jump cut closer, or a new angle on the same action).
  A new place comes only at a sentence end. 0.2-0.5 s cuts exist only as jump-cut bursts on ONE subject (3 at most).
- Holds of 2-2.8 s sit on the story-turning lines, spread through the whole video.
- The ending does NOT slow down: his last 15% median is 1.0-1.3 s (V3: 1.62 s, it drags).
- Our voice is 205 wpm vs his 260-270: his 4-5 words per shot = about 1.2-1.4 s per shot for us.

## The hook (the first 3 s above all)
- 0-3 s: one complete sentence ending ~3.0-3.4 s. 1-3 shots, all in ONE place, camera moving, motion or VFX on screen
  from frame 0. (Old Souls: nursery, crane + push, souls glowing. Ghost: one maze path, jump-cut push down it.
  Hexed: the bridge, magic beams whipping.)
- 3-10 s SLOWS DOWN: 1.2-2.3 s shots, one per clause, each showing exactly the thing said. Lists ~0.8 s per item.
- V3's mistake: 5 unrelated stills in 3.5 s, then 0.95 s cuts through 3-10 s.

## Rules for every shot list
1. Group shots by sentence. Same place/subject inside a sentence; change place only at a sentence end.
2. Cuts on word starts.
3. Shot lengths 0.8-2.0 s. Under 0.6 s only as a jump-cut burst on one subject.
4. Hold 2-2.8 s on the 6-10 story-turning lines.
5. Last third back to ~1.0-1.3 s median; only the final 2-3 lines hold long.
6. Before recording: a 10 fps sheet of our first 3.4 s next to his
   (`ffmpeg -vf fps=10,scale=108:192,tile=17x2`), sent to zaiyh.
