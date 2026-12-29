---
name: edit-and-sound
description: Edits, times, captions, mixes and exports Roblox story videos - timed reel, cut rhythm, holds, music choice and rights, sound effects, phone loudness, final encode. Use in stages 3 and 9 or when pacing drags or rushes, music is quiet, effects annoy, or the export glitches. Not for games.
---

# Edit and sound

**Job:** the cut carries the feeling, and the sound works on a phone.

## Principles
1. Feeling first, then story, then rhythm, then where the eye is.
2. Fast is a tool. A held picture after a run of quick ones is what people remember.
3. The eye should not have to search after a cut.
4. Voice first, one song under it, effects that belong to things on screen.
5. Nothing swells into a cut.

## Method
1. **Timed reel in stage 3:** drawings or grey boxes under the real voice. Fix order and pace there.
2. Start shots on word starts, on the 30 fps grid. Reference median is about 1.07 s, half between 0.75 and 1.57. Plan by the sentence, not to hit it.
3. Mark the 6-10 lines that turn the story. Give those time. Cut others tighter to pay for it.
4. For each cut note where the eye is before and after. Far apart twice in a row: move one.
5. Watch once muted, once with eyes on the captions, once as a stranger. Write the second you would leave.
6. Captions: one white word, hard switch, one spot, clear of faces.
7. **Music:** one song. Write title, source, licence and proof before using it. Unknown licence is not used. A Short over a minute with an active claim can
   be blocked everywhere.
8. **Effects:** from `sfx/`, matched to a visible thing. No risers, transition whooshes, dings or hard clicks near the start. Repeated sounds sit about 8 dB lower.
9. **Mix:** voice clear, music 8-14 dB under it through a 350 Hz high-pass, peaks near -1 dBFS. Cut lows on a bass-heavy track instead of turning it up.
10. **Ending (zaiyh, 2026-12-28):** cut right when it is over. **The file ends as the last word goes quiet** (about 0.1 s after its timestamp), caption still on. zaiyh 2026-12-29: "Last word it keeps my retention higher". The last picture is up before the last line ends
    and its action happens under those words. No hold, no music fade, no end card after it: that dead second is where people swipe.
11. **Export:** Remotion with PNG frames, bt709, CRF 10 master; libfdk_aac, never ffmpeg's own aac. Phone copy up to 30 MB from the master, tagged hvc1, named as
    compressed. `sound_match.py` on both.

## Examples
| | Entry or video | Why |
|---|---|---|
| Works | R08 | the last second is still after a fast video |
| Works | R10 | darkest moment sits right before the brightest |
| Works | R15 | a held lens because a person crosses |
| Works, ours | R43 | trip, catch, smirk: three clear cuts |
| Failed | Star Gap V3 opening | cuts so quick it became a slideshow |
| Failed | Royals | risers and transition sounds |
| Failed | Streetlight | swelling layers, clicks, encoder glitches, quiet music on a phone |
| Failed | Raffle | "don't put two tracks" |

## Limits
I cannot hear. I measure and read waveforms and transcripts. Say that in every send, and name what a person should listen for.

## When it goes wrong
Drags: remove a shot, do not speed all. Rushed: cut words or hold the turning line. Music lost: measure on the phone filter. Glitch in the phone copy only: encoder.

## Done when
Three watches done with notes fixed; licences written; phone mix measured; `sound_match` passes on master and phone copy; one file reviewed end to end.
**Tools:** `scripts/phone_mix_check.py`, `sound_match.py`, `listen.py`, `post_frames.py`, `src/remotion`.
