# The shorts template (approved by zaiyh, 2026-12-04)

Every new short starts from this. Reference videos: Cars v2 (`renders/cars_v2.mp4`, commit bbf47cb, zaiyh's favourite)
and Mirror draft 16 (`renders/mirror_draft16.mp4`), both on branch `renders/shadows-draft1`. The engine that made them
is on `claude/cars-recut` (Mirror's mirrors/shadows/stairs plus video 5's car driving, fluid motion and idle life).

## Opening and retention (zaiyh, 2026-12-07: the focus of the next video)
From ChatGPT's review of pig-pet v7 (hook 6, retention 7; `lab/reports/pig-pet_v7_chatgpt.md`). zaiyh: do all of it;
the length is decided per video (no forced 50-60 s cut). Check every point at the script stage and again on the storyboard.
**Opening (goal 9/10)**
- The first line states the premise as a contrast, and the hero's odd thing is on screen by 2-3 s (shape of it, pig-pet
  terms: "In this town, brave kids get wolves... but I got THIS. A tiny pink pig!"). Frame 0 stays an event (template rules below).
- The hero's odd thing gets a signature sound on every reveal (pig-pet v8: `pig_oink` 0 + `bell_pop` -4).
- Someone who has never seen the channel must want the next 5 s: no setup before the premise.
- Four-beat opening (pig-pet v8 review): premise 0-2 s, contrast 2-4 s, the hero's odd thing by 3-4 s, a true curiosity
  line at 6-8 s; the first story development by 8-10 s. The coda pays off the opening and adds nothing new.
**Retention (goal 9/10)**
- Story shape: setup (what everyone else gets) -> problem (what the hero got, what they want, what stops them) -> a
  surprise around the middle -> higher stakes -> payoff that answers the opening's question and stays about the hero's thing.
- An open question every 5-8 s in the script ("But there was one problem...", "Grandma had one rule.").
- **Good/bad swing** (zaiyh, 2026-12-07, from a retention study): the feeling flips between good and bad at least every
  6 s. Plan it in the script (a win, then a catch; a loss, then a glimmer) and show it on faces. `k.write` prints a
  `feelings:` row (+ good, - bad, . neutral) and a CHECK for each stretch over 6 s; fix every CHECK before the storyboard.
  New faces for it: good excited, relieved, hopeful, touched, triumphant, mischief; bad terrified, panicked, heartbroken,
  betrayed, jealous, confused (`GOOD`/`BAD` in `scripts/story_kit.py`).
- A visual change every 2-4 s (cut, snap zoom, reaction close-up, reveal); fast cuts in the action, a slightly longer
  hold where the viewer must understand something.
- No repeated shots: each place, framing and prop (the cake) appears again only if it moves the story.
- Bigger surprises: a reacting face in close-up with a snap zoom and an impact sound; wides to open a place, tight on the moment.
- The ending connects back to the opening.
**Captions and sound**
- Key words in a colour and slightly larger as spoken (approved); keep captions in sync, off faces, no awkward breaks.
- Narration always on top; small impacts on surprises; no long stretch without a sound change; peaks at -1 dBFS (mix_audio.py does it).

**Updated 2026-12-06 (zaiyh): pig-pet v7 is the template now, the blueprint for every short going forward** (replaces
Final Circle v6). `out/pig-pet_v7.mp4`, phone copy `renders/pig-pet_v7.mp4` on `renders/shadows-draft1` (276bff4),
generator `projects/pig-pet/make_story.py` at commit fb2e43c; start a new project's generator from it. What it adds:
- **Frame 0 is an event with the voice already running**: no cold open; the hook line's image on frame 0 (the cake
  bulging and shaking as the pet bursts out), POP_OUT burst, snap zoom and `IMPACT(0, 0.3)`.
- **Every spoken line is a close-up on the speaker** (`close_on`, `talk=True`), and surprises cut to a close-up of the
  reacting face; no shot holds over about 2.2 s (split long lines into a wide and a reaction close-up).
- **Close-ups never have another actor on the camera's line** and never sit in shade without a `FACEKEY`.
- **Detailed hero props** (`birthdayCake` in objects.ts), story props placed clear of the set's own furniture, and
  anything tied to a prop vanishes with it.
- **Sound**: 160 sounds: Warrior risers on the hype words, the user's pack for the edit, fetched story-world sounds on
  every on-screen action (yips, oinks, chomps, howls, siren, hose), and a music bed zaiyh picks, 7 dB under the voice
  (pig-pet: `undertale-fallen_down_but_more_comforting.wav`). No `--lead`.
- **The ending lands on the payoff** (never cut away from the punchline to loop).
- Quality review of v3: 72.8 (report `lab/reports/pig-pet.md`); v7 added the outside review's fixes.
Everything below still holds where pig-pet did not change it.

**Updated 2026-12-06, pig-pet (zaiyh): no silent cold open any more** (swipe retention dropped): the voice starts on
frame 0 over the hook line in picture, and every spoken line is a close-up on the speaker. See the top of `lab/lessons.md`.

**Earlier, 2026-12-06 (zaiyh): Final Circle v6 was the template** (replaced v3; now replaced by pig-pet v7 above).
`out/final-circle_shorts_v6.mp4`, commit 8f8ada4, generator `projects/final-circle/make_story.py`. On top of v3 it has:
frame 0 already moving (v5), a 0.8 s cold open on the video's best shot before the first word (`coldOpen` in
`k.write`, mix with `--lead 0.8`), captions one word at a time like Old Souls (since 2026-12-09; was 3-word phrases), and every two-shot checked at
9:16 (versus line-up facing camera). Every short is
1080x1920 (9:16) full screen, and its first 4 s follow the hook rules at the top of `lab/lessons.md`: frame 0 a lit face
already in motion (snap zoom from frame 0, the character mid-action; vidIQ flagged Final Circle's static opening),
the hook line's payoff word on the biggest image, both rivals' faces at once in a versus line-up, snap + shake + pop
on the key words. Where this file disagrees, those win.
vidIQ, 2026-12-06: frame 1 is a visual event (the story's tension in picture, the video's best shot, before any
narration), and the video ends within 5-8 s of the payoff or loops back to frame 1.

## Pace
- Voice at about 270 words a minute, pitch +4 (zaiyh, 2026-12-08, from the "Stitched Together" reference: 271 wpm,
  pauses 0.16 s): run `scripts/speed_up_voice.py <raw.wav> <words_v1.json> <natural.wav> <words.json> 1.55 0.264` on
  every raw ElevenLabs read (choose the speed so the printed wpm is about 270; keep = 0.17 x speed), or
  `scripts/slow_section.py` when a reveal should stay slower, then `scripts/pitch_voice.py <natural.wav> <narration.wav>`
  (+4 semitones, -1 dB; timing unchanged). Both re-time or keep words.json, so captions, shots and sounds follow.
- A new shot about every 1.5 s. Split any two-sentence shot into two angles (reaction close-up, over-the-shoulder,
  tighter push).

## Sound
- A Warrior SFX riser (`sfx/warrior_risers`, each under 6 s) on the hook at gain 10 with a small camera shake on its
  peak (`IMPACT(peak_frame, 0.3)`), then one on every hype moment (the rule breaks, the twist, the chase, the last
  line), peaking on the cue word (lead = `peak_s` from `peaks.json`), each file used once if possible.
- Kid reactions where they fit: a "Yeah!" (`yeah_kid`) on wins, a soft "hi" (`whisper_hi`) on a greeting or a sheepish moment.
- Pop-out punches on big reveals: a small shake (0.3-0.35) plus a pop on the word.
- Mix as Mirror and Cars: no music unless zaiyh gives a track, bed 7 dB under the voice.

## Look
- Never light a room with an outdoor look (DAY_FAIR). Rooms use INTERIOR_SUNBEAM (or a night/candle look) with
  practicals: a window sun shaft (spot with the "window" gobo), a warm lamp, and a rim light on the characters
  (see ROOM_LIGHTS and SUNBEAM_POST in projects/mirror/make_story.py: exposure 1.4, vignette 0.22, so nothing goes
  a third black). Lookoverrides replace whole keys: give a full "post" block.
- Outdoors: haze (fog density about 0.006) and walking townspeople behind the action.
- Depth of field on close shots (`cine.dof`, aperture about 0.002).
- Fluid motion and idle breathing are on by default in the merged engine; keep them.

## Rules (zaiyh)
- No clipping: nothing drives or walks through anything; space traffic and crowds out. Overlap is fine only when the
  plot calls for it (allow it in touch_ok.json for that shot and say why).
- No bare walls or sky behind anyone indoors (dress walls with paper, skirting and framed pictures, including the
  missing front wall that cameras and mirrors can see). Sky is fine outdoors.
- Characters face the way they move.
- One still per shot checked for dark, empty or bare frames before rendering; render on zaiyh's PC; give an ETA.

## Build and deliver (the exact steps used for Cars v2, studio folder)
1. Voice: keep the raw ElevenLabs file in `projects/<name>/vo_in/`; convert it to `audio/narration_v1.wav` (mono
   48 kHz); `python scripts/align.py projects/<name>/audio/narration_v1.wav projects/<name>/script.txt projects/<name>/words_v1.json`;
   then `python scripts/speed_up_voice.py projects/<name>/audio/narration_v1.wav projects/<name>/words_v1.json
   projects/<name>/audio/narration_natural.wav projects/<name>/words.json 1.55 0.264` (it calls `ffmpeg`: put the
   imageio_ffmpeg binary on PATH as ffmpeg.exe) and `python scripts/pitch_voice.py projects/<name>/audio/narration_natural.wav
   projects/<name>/audio/narration.wav`. Liars-blue: 176.7 s -> 105.3 s, 257 wpm with a slower reveal (slow_section.py).
   (Cars used the old 1.12 / 0.18: 93.0 s -> 71.3 s, 206 wpm.)
2. Sounds go in one block after the shots (see "re-cut" at the end of projects/cars/make_story.py): drop the old
   synthesized risers (riser, riser_fear, riser_burst), `add_sfx("hook", ...)` with the Warrior risers by word,
   `IMPACT(41, 0.3)` on the hook, `yeah_kid` gain -2/-3, `whisper_hi` gain 7 duck 9, `punch(shot, word, a, pop)` about
   five times.
3. `python projects/<name>/make_story.py && npx tsx scripts/build-video.ts projects/<name>`, then
   `npx tsx scripts/collide_check.ts projects/<name>/final.json --allow projects/<name>/touch_ok.json`.
4. `python scripts/mix_audio.py projects/<name>/audio/narration.wav projects/<name>/words.json public/audio/<name>.wav
   --sounds projects/<name>/sounds.json --sfx-dir sfx`.
5. `npx remotion render src/index.ts Final out/<name>.mp4 --props=projects/<name>/final.json --gl=angle --crf=16
   --concurrency=2` (about 1-1.5 min on zaiyh's PC), mux the wav in (aac 192k) as `out/<name>_vN.mp4`, phone copy
   720 wide at crf 24 pushed as `renders/<name>_vN.mp4` on `renders/shadows-draft1` and sent to zaiyh straight away.
   Keep every earlier render.
