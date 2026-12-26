# Stage 8: final recording, post, sound, V3

Ends with `v3_yes`: approval 3 of 3, the finished video. Needs the reviewer's PASS on the draft first (older videos: `v2_yes`); the
recording hook enforces it.

## Recording
- ONE final recording with `studio_rec.py` (frame by frame, ~1 s a frame; it runs unattended, applies each set's lift,
  and cannot drop or drift). Tell zaiyh the ETA before starting.
- DONE CORRECTLY BEFORE RECORDING (zaiyh 2026-12-14, Star Gap: 8 shots re-recorded after the final recording: "we
  shouldn't have to fix or re record it should be done correctly"). A recording starts only once the reviewer has
  FINISHED on stills of every shot AND every fault it found is fixed and re-checked on stills. Never start a recording
  with known faults planned for a re-record later. Never run the reviewer in parallel with a recording.
- Re-recording a range is for faults found WATCHING the recording that stills could not show (motion, pops), never
  the plan for faults the stills already showed.
- studio_vrec live recording is for drafts only (The Well: 10% frozen frames, 1.4 s drift, smeared textures).
- Faults after that: re-record only those frame ranges.
- Before it (and before the V2 draft's long recording: Streetlight found 27 late cuts only afterwards): `cut_scan.py` on
  frames f0-2..f0+9 of every shot (no polish) = 0 faults. After any change to shot times,
  re-record the WHOLE video (Star Gap: splices on off-by-one cuts left 6 one-frame flashes video_check never saw).
- Full Studio size (Star Gap: NVIDIA DSR 2.25x, viewport 2412x1185); frames saved q98 without chroma subsampling.

## Watch gate (before zaiyh gets it)
- `video_check.py` on the final frames: every line PASS (frozen <= 2%, no pops, motion >= 70% of Old Souls (aim for 100%), median
  shot <= 1.3 s, none over 3 s, running time <= 180 s).
- `look_check.py` PASS.
- I read 1-fps contact sheets of the WHOLE video (shot codes on them) plus the first and last frame of every shot.
  Stills passing is not a video passing.
- Any fault: fix, re-record that range, run the gate again.

## Post and sound
- `post_frames.py --k 0 --shutter 0` (no motion blur, no smoothing).
- Captions 'oldsouls'. Sound effects that fit. Music mix audible on a phone (350 Hz high-pass check).
- ONE SONG for the whole video (zaiyh 2026-12-26, Raffle: "don't put two tracks"). A second song only when he asks for it.
- Ending (zaiyh 2026-12-14: "hold the music shortly"): after the last word, hold the last shot ~2.5 s with the music
  fading out under it. Don't cut the music dead at the last word.

## V3
- Run the send check, record it in gates.json `"sent"`, send zaiyh the phone copy (HEVC, ~29 MB). The master stays in `out/`.
- THE FINAL COMES WITH (zaiyh 2026-12-25): title options, thumbnails, and full quality: master at CRF 10 from the graded frames, the
  30 MB phone copy made from it with a slow encoder and named as compressed, plus a way to get the master off the PC.
- SOUND ENCODE (2026-12-25): never ffmpeg's own `aac` (it adds short glitches); use libfdk_aac from Remotion's ffmpeg as in
  `projects/streetlight/studio/edit.sh`, and `scripts/sound_match.py <mix.wav> <master> <phone copy>` must PASS before sending.
- Sound-only notes: re-mix and copy the picture. Picture notes: re-record only those shots.
- After his yes: update `projects/<name>/notes.md`, `Vault/Videos.md`, `00 Start Here.md`, and add the video's lessons
  to `lab/lessons.md` and the stage files. Show zaiyh where the usage went.

## Checklist
- [ ] One studio_rec final recording
- [ ] video_check + look_check PASS on final frames
- [ ] Whole video read on 1-fps sheets
- [ ] post with no blur; captions; mix checked on phone
- [ ] Send check recorded; V3 sent

## From past videos (lessons.md line refs)
- Never risers, transition sounds or dings. (134)
- NO BUILD-UPS (zaiyh 2026-12-25, Streetlight): a layer that gets louder toward a hit is a riser whatever its file is called. One level per layer, no
  sound swelling into a cut or a pop. Opening effects soft: no hard click or snap standing out over the voice in the first 10 s. Measure the effects stem.
- Use zaiyh's labelled and meme sounds per `sfx/usage.md`: pops, whooshes, ambience layers. Many effects, matched to what's on screen (rain-liars went 17 -> 120). (351, 590, 385)
- The hero gets a signature sound on first appearance; it returns quietly only in the callback. (186, 525)
- Supporting characters' one-shot sounds ~-8 dB; a sound repeated 10+ times starts at -8. (158)
- Measure the reference's voice-to-music ratio first (approved `--bed-db 5`; `--bed-tilt` for a bassy bed). Peaks ~-1 dBFS. (743, 763, 188)
- Rebuild the mix whenever sounds.json is newer than the mixed wav. (311)
- Ask for the licence of every music track when it's added (Undertale "Fallen Down" = claim risk). (751, 782)
- Delivery: two-pass libx265 with `-tag:v hvc1`, sent in the chat (30 MB max); signed links failed on his phone. (753)

- EVERY CUT THAT LEAVES THE PC (lessons 2026-12-24, One More Second final vs Old Souls), an "as it is" cut included: assembled through the caption step; the effects table of the production plan is in the mix; stereo. Anything left out is named in the first lines of the send.
- MUSIC ON A PHONE (lessons 2026-12-24, One More Second final vs Old Souls): measure each track through a 350 Hz high-pass, as mixed, against the voice (ffmpeg volumedetect): 8 to 14 dB under the voice there. A bass-heavy track gets its lows cut (lowshelf), not only turned up. Write the numbers in the send.
