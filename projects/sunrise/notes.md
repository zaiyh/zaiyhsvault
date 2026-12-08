# Sunrise ("The Kids Sing The Sun Up 🌅"): decisions

## Stage 1 (zaiyh, 2026-12-08)
Picked title 2 of 10. Trial for this video only (zaiyh decides after it is done whether they become lessons;
see lab/reports/gnomes_vs_steps-reference.md): rule and stakes in the first line with a visible meter (the sun on the
horizon: it rises only while the singing lasts and sinks back when it stops); a still camera by default (push on about
5 beats, shake about 4 times, whips only into reveals); a climax built on the hero's costly choice.
zaiyh: "let's make some new sets for this video".

## Stage 2 (approved by zaiyh, 2026-12-08)
script.txt: 403 words, about 2:05 at 188 wpm; script_check all ok except the "In this town," opener (kept, as mirror
and shadows). Cast in the script: Rusty (narrator, a girl), Wren (choir soloist, rival, joins her), Dad (keepsake
"The sun's a heavy sleeper"; earplugs callback), Mum (locks the roof hatch), the mayor, choir kids, bakers, brass band,
roosters, the town.

## Planned new sets (build at stage 4, after the cast)
1. Choir Hill: grassy hilltop, choir risers, town below, a movable sun with sky glow tied to its height (the meter).
2. Rooftops: her roof with chimney and roof hatch, neighbours' roofs, the hill in the distance.
3. Hill-town lane: steep narrow street, new house style, candlelit bakeries, milk bottles on doorsteps, roosters.
No kitchen / oldTown / fairSquare.

Next: stage 3, voice-over from zaiyh.

## Stage 4 (approved by zaiyh 2026-12-08, before the voice-over; zaiyh: "work on the new set and characters and props")
Approved as drawn (cast with the Blender hair, the three sets, the sun, the props). Cast in cast.json: rusty (hero, narrator: teal puffer, yellow scarf and wellies, copper bigCurls,
check pyjama legs, freckles, wide mouth), wren (maroon choir robe, white ruff, gold soloist sash, blonde highPony),
dad (oatmeal cardigan, blue check pyjamas, copper messy hair like Rusty, stubble, glasses; dadplugs = with orange
earplugs for the last line), mum (plum dressing gown, lilac check pyjamas, bun), mayor (navy frock coat with gold,
bowler, moustache, gold sash), choir1-3 (same robe and ruff), baker (chef coat, apron, beanie), bandsman (green band
coat, bandHat), rooster (new species). Sheets: sheet_main / sheet_support / sheet_extra / sheet_faces.json.
Engine added: rooster species (avatar/rooster.ts), gear ruff + earplugs, sets choirHill / rooftops / hillLane
(sets/sunriseTown.ts), the "sun" effect as the meter (vfx/sun.ts: keyed h 0..1, pink line, glow, warm key),
looks PREDAWN / DAWN_PINK / SUNRISE_GOLD. Test stills: out/sunrise_sets (not committed).
Blender hair: zaiyh said go; claude/serene-hawking-8ye7a9 merged here, sheet projects/sunrise/cast_blender_hair.png.
Props added to objects.ts: tuba, candle, loaf, milkBottle, milkBottleFrozen, choirFolder, padlock, alarmClock (trumpets:
the existing bandTrumpet). Set test: sets_test.jpg (7 stills: hill from behind with the sun at h 0.55, choir faces
predawn, roof facing the chimney and Choir Hill, roof at night with the hatch open, bakery with the baker, the stair
street up to the hill at sunrise, props); its story is sets_test_story.json (camera spots that work in each set).
Framing notes: the lane is 8 wide, so street cameras stay inside z -4..4; on the roof put the camera behind Rusty.

Next: stage 3, the voice-over from zaiyh (still to come); then stage 5, beats and storyboard.

## Voice-over (stage 3, approved by zaiyh 2026-12-08: the 1.12 version)
ElevenLabs "Adam - Radio Announcer" (eleven v4), file ElevenLabs_2026-12-08T17_35_50_Adam_-_Radio_Announcer_eleven_v4.mp3.
Raw: 148.3 s at 163 wpm, median pause 0.46 s, no long gaps, peak -1.3 dBFS, noise -78 dBFS; 403/403 words heard
("o'clock" interpolated). speed_up_voice 1.12 / 0.18 -> 115.4 s at 210 wpm, median pause 0.16 s (noise WARN is the
usual speed-up artefact). Option: 1.08 -> 119.9 s at 202 wpm. audio/ is gitignored: rebuild from the mp3 with
ffmpeg -ac 1 -ar 48000 -> narration_v1.wav, then speed_up_voice with words_v1.json (committed).
Cloud setup: Whisper model needs huggingface.co + us.aws.cdn.hf.co allowed and HF_HUB_DISABLE_XET=1.
Used: audio/narration.wav + words.json (1.12, 210 wpm). Next: stage 5, beats and storyboard.

## Stage 5 (2026-12-08, waiting on zaiyh's approval)
make_story.py -> story.json: 92 shots, mean 1.25 s; swing OK; spacing 0 FAIL (WARNs are the choir on the risers, arms out).
Storyboard sheet out/sunrise_storyboard.jpg (board 4), beat table beats.md. Storyboard scores: colour 61.3 (mean luma 68
vs 101: the predawn act is dark by design), detail 22.7 (sky-heavy hill shots).
Added for it: choir4-7 in cast.json (same robe and ruff, own faces and hair) so the risers are full; clips crow and slump
(rooster); crowd mood "sing"; choirHill setParams stone ([x, z]; this video uses (-9, -13)) and crowd lantern posts only
at the sides (both were in front of the climax cameras on board 1-2).
Board fixes worth keeping: a hidden sun is h -1 (h 0 showed in the gap under the far hills); a snap on a camera aimed at
the far horizon runs it forward by metres (no snap there); lane shots face characters along the street (x) so close-ups
stay inside z -4..4; choir close-ups dist 9.6, aimed 0.4 higher.
Next: zaiyh approves the board (or asks for changes), then stage 6 (sounds and mix: Warrior risers on the hook, "because
of me", "didn't come up", "cracked", "cleared"; Rusty's rusty-gate creak as her signature; the audio needs the mp3 again).

### Night shots brightened (zaiyh, storyboard approval, 2026-12-08)
- Board approved; zaiyh asked to brighten the night shots. All 49 PREDAWN shots now get `cine.exposure = 1.5`
  (NIGHT_EXPOSURE in make_story.py; PREDAWN's own exposure is 1.15). Dawn and gold shots unchanged.
- Board 5 scores: colour 61.3 -> 63.1 (mean luma 68 -> 72 vs target 101), detail 22.7 -> 24.9. Faces and robes read
  clearly at night, the sky stays dark purple, nothing blown out. Sheet: storyboard_v2.jpg.
- Next: stage 6 (sounds + mix) needs the ElevenLabs mp3 (audio/ is not in the repo); render 15%/85% stills for the
  travel shots (atfive hatch climb, climbroof, climbed, stepped) before the full render.
- Voice-over recovered (2026-12-08): the approved raw ElevenLabs mp3 is now kept at vo_in/sunrise_adam.mp3 (sha1 168aadc9,
  from the stage 3 chat). Rebuild: ffmpeg -i vo_in/sunrise_adam.mp3 -ac 1 -ar 48000 audio/narration_v1.wav, then
  scripts/speed_up_voice.py audio/narration_v1.wav words_v1.json audio/narration.wav words.json 1.12 0.18 (115.6 s;
  word timings identical to the committed words.json).

## Stage 6 (sounds and mix, v1, 2026-12-08)
- Sound block in make_story.py ("sound and music"), 87 sound events (76 sounds + 11 music-level changes). Music: zaiyh's
  "Fallen Down" cover (short Roblox story soundboard/knights_background.wav, looped, 7 dB under the voice).
- Warrior risers: hook (riser_05 gain 10, frame 0), "because of me", "didn't" (riser_11), "Never stop singing", "the weird
  part", "understood", "cracked" (riser_11, short tail), "Loud." (riser_14), "Up. Up. Up." -> peaks on "cleared" (riser_03).
- Rusty's signature lantern_creak on her voice beats + "cracked"; Dad's snore on both "heavy sleeper" lines and the earplugs.
- Music shape: drops to -4 on "didn't move", out on "Nothing.", soft under Wren, up for the brass and cut dead on "The sky
  stayed black", -8 for day three, OUT while she sings alone ("I opened my mouth"), back with the choir and full with the
  whole town, out again for the hush ("Nobody said a word" + rooster), back for the coda.
- Mix: public/audio/sunrise.wav 115.4 s, mean -12.0 dB, peak -1.5 dBFS. Animatic to listen: out/sunrise_animatic.mp4.
- Missing from the library (sfx_wanted.json, fetch only once zaiyh agrees): rooster_crow (the climax line "Then a rooster
  crowed" has no sound yet; "roosters wait for the first note" too), kids_choir (the singing), crowd_murmur (the town
  waiting), ice_crackle ("the milk froze").

### Stage 6 v2 (2026-12-08): downloads, Fallen Down, render on the PC
- zaiyh agreed to the downloads: rooster_crow (on "a rooster", lead 0.43), ice_crackle ("froze"), kids_choir ("High
  chant", a CC0 chant: quiet layer -16..-11 under the choir singing shots; zaiyh to judge by ear), crowd_murmur (indoor
  murmur, -14 under the town waiting). 96 sound events.
- Music: zaiyh "render it with Fallen Down". The PC's full original was not reachable, so the bed is built from the vault's
  cut: knights_background.wav whole, then its 27.3-72.4 s part again with a 1.5 s crossfade (the song's build lands on the
  climax), 2 s fade-out, 116 s. Mix 115.4 s, mean -12.0 dB, peak -1.5 dBFS.
- zaiyh: the cloud is too slow (about 2+ h); render on the PC. Steps (repo root, Git Bash; audio/ and final.json are not
  in git, so rebuild them):
  ```
  git fetch origin claude/bold-albattani-6q36p9 && git checkout claude/bold-albattani-6q36p9 && git pull
  mkdir -p projects/sunrise/audio public/audio
  ffmpeg -y -i projects/sunrise/vo_in/sunrise_adam.mp3 -ac 1 -ar 48000 projects/sunrise/audio/narration_v1.wav
  .venv/Scripts/python scripts/speed_up_voice.py projects/sunrise/audio/narration_v1.wav projects/sunrise/words_v1.json projects/sunrise/audio/narration.wav out/words_check.json 1.12 0.18
  ffmpeg -y -i "short Roblox story soundboard/knights_background.wav" -filter_complex "[0:a]atrim=0:72.4,asetpts=PTS-STARTPTS[a];[0:a]atrim=27.3:72.4,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=1.5:c1=tri:c2=tri,atrim=0:117,afade=t=out:st=115:d=2" -ac 1 -ar 48000 projects/sunrise/audio/music_fallen_down.wav
  .venv/Scripts/python projects/sunrise/make_story.py && npx tsx scripts/build-video.ts projects/sunrise
  .venv/Scripts/python scripts/mix_audio.py projects/sunrise/audio/narration.wav projects/sunrise/words.json public/audio/sunrise.wav --music projects/sunrise/audio/music_fallen_down.wav --sounds projects/sunrise/sounds.json --sfx-dir sfx
  npx remotion render src/index.ts Final out/sunrise.mp4 --props=projects/sunrise/final.json --gl=angle --crf=16 --concurrency=2 --timeout=180000
  ```
  Expect "115.37 s ... 85 sounds" from the mix and 3481 frames (116.03 s) from the build.

## Render fixes (PC renders v2-v5, 2026-12-08)
Rendered on the PC (about 4 min for 3,470 frames at concurrency 2; ffmpeg from .venv imageio_ffmpeg when it is not on PATH).
- Render 1 notes: the baker stood inside the BAKERY sign (now BAKL (-9.6, -2.4)); the lane rooster faced into the door at
  x -2 (now ROOL (-2.6, -1.8), yaw 50, both "roosters" and "gaveup"); the alarm clock stood on a doorstep milk bottle
  (now x 3.8); the 0:28 roof shots read empty (rooftops set: dormers, TV aerials, weathervanes, pigeons on the neighbours'
  roofs and a clock tower at (16, -58); trees tried and dropped, they blocked the view); hard music cuts to silence on
  "Nothing." and "The sky stayed black." sounded horrible (now dips to -12 over 0.8 s); the crowing rooster floated
  (the singing stone's box() had been pasted onto the end of a comment line in sunriseTown.ts, so the stone was never drawn).
  Also: "notallowed" camera swung to facing -40 so the oak canopy no longer covers the frame.
- Render 2 notes: Rusty's arms went through Wren in "tooloud" (Rusty now at z -1.4); the "complained" crowd's back row
  stood inside the downhill house fronts (area z now -0.6..2.4).
- Render 3: the Blender hair read as thin dark caps from the video's low angles (Wren's blonde came out brown). This video
  sets blenderHair: false (story.json -> build-video -> shotsFile schema -> CanvasHost skips loading it) and uses the
  engine's FlowHair until the Blender hair gets more volume and truer colours.
- An outside review (82/100) asked for more movement around 80-100 s and a faster ending: slow push-ins on "peeked"
  (0.15) and "slid" (0.12; 0.22 ran the camera into Rusty's hair, she is on its line), end hold 20 -> 9 frames (ends
  0.3 s after the last word). Final: out/sunrise_v5.mp4, 115.67 s.
- Lesson: never put a trailing comment on a line that a later edit may extend; twice here a comment swallowed code.

## Done (zaiyh, 2026-12-08): "this video is finished"
Final: out/sunrise_v5.mp4 on the PC, scored 59.1 (lab/reports/sunrise.md). No further changes unless zaiyh asks.
