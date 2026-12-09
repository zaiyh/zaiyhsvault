# Liars Turn Blue Here ðŸ”µ: decisions

## Stage 1 (zaiyh, 2026-12-08)
Picked title 1 of 10. This is the first video under the mystery rules (`skills/blocky-3d-story-video/references/story-rules.md`) and the reference short "Stitched Together" (technique only).

## Stage 2
The spine is in `spine.md`. zaiyh asked for the script straight away (2026-12-08), so the draft follows the spine as written, with the tape version. The neighbour's-window variant was not chosen.
- Draft 1 is in `script.txt`: 439 words, about 140 s at 188 wpm (about 2 min 5 s after `speed_up_voice` at 1.12x). script_check passes, with nothing copied.
- The opening was reordered: Grandma comes first, then the rule (lesson from sneezes v3).
- Draft 2 (zaiyh's notes, 2026-12-08), 450 words, about 144 s at 188 wpm, script_check clean:
  1. The TVs get a visible clue: a tiny blue drop stamped on the back of every gift TV. The hatch hides behind it, and the mayor's own TV has none (that sets up the trap).
  2. The humiliation leads into the investigation: while the class laughs, the narrator spots the blue drop in the screen's corner.
  3. The goo reveal is the big visual sequence (see stage 5 below).
  4. The ending is a plan, not a jump. The mayor's office window "glows till midnight" is planted at about 12 %. The narrator works out that he watches himself on a TV with no drop, so gives him one. The window glowing till midnight returns as the trap springing.
- **APPROVED by zaiyh (2026-12-08): draft 2 is the final script.** Next is stage 3: zaiyh records it and the file is saved as
  `projects/liars-blue/audio/narration.wav`. Then align, run voice_check, and run speed_up_voice at 1.12x (lessons, mirror).

## Stage 5 must-haves (zaiyh, from the draft 1 notes)
The goo reveal is a major visual sequence, not one shot. It covers "At lunch, I unscrewed the back" to "At the bottom, my school" (about 9 s):
1. Close on the screwdriver turning in the blue drop, with each screw dropping.
2. The panel comes off. A hidden hatch behind the drop. Slow push in, and the class noise fades to silence.
3. Blue goo creeps around the glass tub, lit from inside, so blue light spills on the narrator's face.
4. The camera finds the list taped to the tub, a slow tilt down the names.
5. Rack focus onto "Grandma" halfway down, with a freeze-beat on the narrator's face.
6. Tilt down to the last line, "my school", and a whip back to the narrator's blue hands. The realization lands. Riser peak here (Warrior riser, per lessons).

## Voice-over (stage 3, waiting for zaiyh's approval)
ElevenLabs "Jarnathan - Confident and Versatile" (eleven v4), raw 176.7 s at 153 wpm, median pause 0.49 s, peak -0.4 dBFS,
no clipping, noise -72.5 dBFS. Raw mp3 kept in `vo_in/jarnathan_v4.mp3` (git-ignored) -> `audio/narration_v1.wav` (mono 48 kHz)
+ `words_v1.json` (raw). speed_up_voice 1.12 / 0.18 -> `audio/narration.wav` + `words.json` (used): 133.8 s at 202 wpm,
median pause 0.16 s, voice_check "no problems found". The aligner interpolated "Elm Row" (~0:37, 0.33 s each, plausible).
Audio files are git-ignored: rebuild them from the mp3 with the commands above (align needs HF_HUB_DISABLE_XET=1 in the cloud).
- **Reveal slowed (zaiyh, 2026-12-08: "move slower on the reveal").** `scripts/slow_section.py` (new) re-made the voice from
  the raw read: words 310-346 ("At lunch, I unscrewed the back" to "my school.") at 1.0x with pauses capped at 0.4 s, the
  rest at 1.12 / 0.18. Reveal 90.55-105.11 s = 14.6 s at 152 wpm (was 11.4 s at about 190 wpm); whole voice 138.1 s at
  196 wpm; voice_check clean. The all-fast version is kept as `audio/narration_fast.wav` + `words_fast.json`.
  Stage 5: the goo sequence now has about 14.6 s, not 9 s.
  Rebuild: `python scripts/slow_section.py audio/narration_v1.wav words_v1.json audio/narration.wav words.json 310 346`.
- **Pace from the reference (zaiyh, 2026-12-08: "take the voice speed from this video", Stitched Together).** zaiyh
  uploaded the reference's audio (173.5 s). Measured with faster-whisper: 781 words, **271 wpm**, median pause 0.16 s
  (p90 0.24, max 0.46), median word 0.180 s. Matched with `slow_section.py ... 310 346 1.55 0.264 1.24 0.496`:
  outside the reveal 269 wpm, median pause 0.17 s, median word 0.181 s; reveal (68.28-80.43 s, 12.2 s) at 183 wpm,
  still slower than the rest as zaiyh asked. Whole voice 105.3 s (1:45), 257 wpm. voice_check's pace WARN is against
  the old 188 target, which zaiyh's choice overrides; everything else ok.
  Files: `audio/narration.wav` + `words.json` (used); `narration_112.wav` + `words_112.json` (the 1.12x version with
  the slow reveal) and `narration_fast.wav` + `words_fast.json` (all 1.12x) kept for comparison.
- **Pitch +4 semitones (zaiyh picked it from natural / +2 / +4, 2026-12-08).** Same timing, so `words.json` is unchanged:
  `ffmpeg -i audio/narration_natural.wav -af "asetrate=48000*1.25992,aresample=48000,atempo=1/1.25992" -ac 1 audio/narration.wav` (plus `,volume=-1dB` at the end of the filter: the shift peaked at 0 dBFS).
  The natural-pitch version is kept as `audio/narration_natural.wav`.
- **STAGE 3 APPROVED by zaiyh (2026-12-08):** `audio/narration.wav` (1.55x reference pace, slower reveal, pitch +4) +
  `words.json`, 105.3 s. Next: stage 4 (cast and character sheets).
- Voice settings made the studio default (zaiyh, 2026-12-08): lessons, TEMPLATE "Pace", voice_check (270 / 0.17) and the new `scripts/pitch_voice.py`, which re-made `audio/narration.wav` (peak -1.2 dBFS, voice_check "no problems found").

## Cast (stage 4, APPROVED by zaiyh 2026-12-08)
Sheets: `sheet_main.json` / `sheet_blue.json` / `sheet_faces.json` -> out/liars-blue_cast.png, out/liars-blue_faces.png.
- **me** (narrator, the fixer, "Blueberry"): green work jacket over a white tee, sleeves rolled up (forearms show, so
  "my hands went blue" reads: avatars have no hands), grey cargo trousers, white sneakers, backwards cap, yellow
  goggles on the forehead, tool belt, freckles. Green is nobody else's colour and is far from the story's blue.
- **grandma**: light pink skin (so "pink" vs blue reads), lavender sweater, plum skirt, pink slippers, white wispy
  bun, gold glasses. Different from gnomes' Grandma (green floral dress, crown braid).
- **mayor**: maroon suit, gold tie and gold sash, slicked-back black hair, the widest smile. Not a drop of blue.
- **otto** (the classmate who points): black-and-white striped tee, blond messy hair, dark shorts, high-tops.
  (Draft 1 had a red tee, which clashed with the mayor's red suit.)
- **teacher**: mustard plaid, brown skirt, red-brown bob, black glasses.
- Blue versions: me_blue, grandma_blue (#4a7ae0), mayor_blue / mayor_bluer / mayor_bluest (three shades for "Blue.
  Bluer. Bluest.").
- Rendering in the cloud: Remotion cannot download its browser here; pass
  `--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`.

Engine work this script needs (none of it exists yet):
1. **Blue spreading on skin**: a per-shot skin colour change over time (pink -> blue fade) and partial patches
   (nose, then ears, then all; "one little patch"). Full-blue cast variants cover only the fully blue shots.
2. **TV with a live screen**: the old prize TV (no off switch), the classroom TV and the gift TVs, with the mayor
   talking on the screen; a tiny blue drop stamped on the back and in the screen's corner.
3. **The goo reveal pieces**: a back panel with screws that come out, a screwdriver, a hidden hatch, a glass tub of
   glowing blue goo (lights the narrator's face), and a taped list of names that the camera can read.
4. **Small props**: tape recorder, a plug and cord pulled out, a bow-wrapped TV, a radio, the kid's drawing, a
   podium for the debate, the mayor's town banner, the mayor's office window glowing at night.
5. **A blueberry person** for the rules intro ("turns you into a blueberry until morning").
Sets that exist: classroom, livingRoom, cityStreet / townStreet, park. A mayor's office and a debate stage are new or
restyled sets (grandmaRoom was in three videos, so Grandma's room should be livingRoom restyled).

## Stage 4 engine work (2026-12-08, local session)
Done and checked on test stills (scratch project, not kept) and for determinism (concurrency 1 vs 4 identical):
1. Blue spreading on skin: actor `blue` {nose, ears, face, arms, color}. Nose -> ears -> all works for Grandma; arms
   then face for "my hands went blue. Then my face".
2. TV with a live screen: effect `tv`. The mayor stands at the studio (x 400) with `talk`; every TV shows him live.
   Blue drop on the back and in the screen's corner; the mayor's own TV gets `drop: false`.
3. Goo reveal: `open` keys 0-3 (four screws back out, panel off, hatch swings open), `inside: true` (glowing goo tub,
   blue light on the face behind the TV, taped list of 41 names readable in close-up: "Grandma Rosa Bell" is line 21,
   "Elm Street School, Room 4" is last). Screwdriver object spins about its shaft for the close-up.
4. Small props: tapeRecorder, plug (pull it with `keys`), radio, drawing, podium, townBanner, bow-wrapped TV (`bow`).
5. Blueberry person: object `blueberry`.
Sets (done, one test still each, checked by eye):
- `parlour` (new, Grandma's room): rose dotted wallpaper, round green rug, her wingback chair (`chairAt` [x, z, yaw], seat
  at 2.0 so `sit` lands; checked), side table + lamp, grandfather clock, lace curtains. No built-in TV: use effect `tv`.
- `mayorOffice` (new): maroon/gold stripes over dark panelling, red carpet, big desk with nameplate, banker's lamp,
  flags, tall curtained window. Night is lit by the lamp and a warm fill.
- `townSquare` (new): cobbles, the town hall (columns, steps, clock tower); the big window over the door is his office
  (`officeLit` at night), Elm Row houses down both sides (`tvGlow`: blue TV light in their windows), `stage` for the
  debate. Put the banner and podiums on with objects.
- `classroom` (used twice before): new `board` lines ("ASSEMBLY TODAY!"), new wall/floor/accent colours, TV on a cart.
  This is a re-dress more than the "hefty change" the originality rule asks for; say so at the storyboard.
- Last tweak not re-rendered: the office window light and the desk lamp were moved back a little (hot spots).
Voice files: the cloud session still has them all and asked zaiyh there: push only the ElevenLabs mp3 (rebuild here) or all wavs.

## Stage 5 storyboard (2026-12-08, local session; waiting for zaiyh's approval)
`make_story.py` (pig-pet v7 pattern, scripts/story_kit.py): 83 shots, mean 1.27 s (target 1.65; TEMPLATE asks about 1.5),
swing OK (a flip at least every 6 s), clipping check clear. Sheet `out/liars-blue_storyboard.jpg`, beat table `beats.md`.
Board scores: colour 77.6, detail 35.8 (edge density 5.0 % vs target 13.6 %; close-ups dominate).
- Reveal (68.3-80.4 s) as zaiyh listed: screwdriver at the drop with the screws backing out; the panel off and a slow
  push in; the hatch opening and goo light on the narrator's blue face; the narrator's reaction over the shoulder; a
  tilt down the list; rack focus onto "Grandma Rosa Bell" (line 21); tilt to "Elm Street School"; whip back to the
  narrator's blue hands. Not done: the freeze-beat on the narrator's face at "Grandma" (the 0.7 s word has the list).
- Fixes made after comparing boards: Grandma's sitting close-ups (camera at head height, 15 to -30 deg off her TV line);
  a front wall for the classroom (cameras on the narrator look +z at the missing wall); a key light from the camera
  side (FKN) for faces looking +z; no bloom on the white list (DIM_POST); Otto moved so his close-ups face the board;
  the Elm Row gift shot moved off the fences; drop-sticker close-ups aimed at the sticker.
- Second pass (zaiyh: "fix what you need to fix"): 33 is now a wide of the narrator sliding the recorder under her chair
  (the camera had stood behind the TV); 68 is wider and lit (his TV's bare back); 62 pulled back to the blue face and
  arm; the classroom front wall (props FRONTWALL: posters, notice board, door; an earlier edit had silently missed) now
  shows in every classroom shot. Board scores: colour 76.2, detail 35.8.
- Voice (2026-12-08): zaiyh sent the finished voice (sped up, pitch +4) as an mp3: `vo_in/liars-blue_voice_pitch_4.mp3`
  -> `audio/narration.wav` (mono 48 kHz, 105.3 s, both git-ignored). voice_check: no problems (257 wpm, pauses 0.17 s,
  peak -0.3 dBFS). Its length matches words.json (last word ends 105.10 s); the aligner was not re-run.
- Sounds are not placed yet (stage 6); the story's audio is `audio/liars-blue.wav`, made at stage 6 from the voice.

## Stage 6 sounds (2026-12-08, storyboard approved by zaiyh)
- Sound block in make_story.py: 138 sounds + 9 music-level (bed) changes. Warrior risers on the hook (riser_05 +10) and
  every shock (drop stamped, turning blue asleep, ears blue, the TV behind the snoring, face blue, goo, Grandma's line,
  'my school' with short-tail riser_11, walked out blue). Signature 'someone turns blue' sound = bell_pop (nose/ears/all,
  hands, face, the mayor blue/bluer/bluest; louder each time). Music = the Undertale cover (zaiyh's pick in gnomes),
  cut dead on 'Click!' (back on Grandma waking), cut on 'But I wasn't looking' (back low at the unscrew), cut on 'my
  school' (back on 'Grandma was never the liar'). kids_laugh on the classroom laugh and on 'Bluest'; yay on 'the right one'.
- Mix: public/audio/liars-blue.wav (105.1 s, bed 7 dB under the voice).
- Asked zaiyh before downloading sfx_wanted.json (tv hum, goo squelch, sizzle, crowd gasp, radio dial, screwdriver,
  town murmur); until then night_market stands in for the town bustle and wheel_spin for the screwdriver.
- Downloads (zaiyh OK'd): kept goo_squelch (inside, goo), pan_sizzle (pancakes), crowd_gasp (Bluer, Bluest), radio_tune
  (radio). Rejected: 'screwdriver' (a person saying the word) and 'tv_hum' (CB-radio blips); town_murmur search got 403.
  wheel_spin and night_market stay as stand-ins. Remix: 141 sounds.
- Smoother mix (zaiyh: 'more smooth and less clippy'): mix_audio.py now limits instead of bending the wave (tanh on
  the effects bus and a soft clip on the master both crackled): 132k samples (2.75 s) had been bent, flattened runs
  28,263 -> 204. One-shots get 3 ms / 25 ms fades. Music cuts on 'Click!' and 'my school' soften from 0.02 to 0.12 s.
- Ending slowed (zaiyh after watching v1: 'that ending was just too rushed'): scripts/add_pauses.py put silence in the
  voice (+0.3 s before 'Not one!', +0.3 before 'Bluest.', +0.8 after it, +0.5 before 'In this town', +0.6 before
  'Finally'); originals kept as audio/narration_raw.wav + words_raw.json. endHoldFrames 32 -> 75, and the music now plays
  under the hold and fades (mix_audio --tail 2.5). Video 106.2 -> 110.1 s.
  Mix: mix_audio.py ... --tail 2.5 (must match endHoldFrames / 30).

## Art direction (2026-12-08)
- zaiyh's visual reference for the world: the short 'old souls' (2:52), upload path
  C:\Users\isaia\.claude\uploads\bfde8f34-7b44-49d5-8e02-d4abb17d7574\3867dc01-old-souls-720-ytshorts.savetube.me.mp4
  (private; a visual guide only, never copied). Frame sheets in out/ref/.
- art-bible.md (Grandma Blueberry): reference analysis, town, Grandma's house, town hall/office, classroom/TV, colour
  script (colour-script.svg), light and camera rules, clue placement, key moments, Blender build order.
  Core rule: saturated blue belongs only to the mayor.

## Blender engine status (2026-12-08)
- New way of working: Blender is the video engine. Characters = the user's Roblox R6 dummy (assets/roblox/dummy) built by
  scripts/blender/world/r6.py; faces = Roblox face-kit decals (assets/roblox/faces/map.json); hair = real Roblox hair,
  placed by r6.fit_hair (Studio's way, worked out from the user's worn export) with its own texture. Cast approved by the user ("this is fun").
- Hair check: out/blender/hair_fit_check.png (front, three-quarter, side, back), scene out/blender/cast_hair_check.blend.
- Storyboard: scripts/blender/storyboard.py (one frame per shot, per set; run per set, see scratchpad sb_all.ps1 pattern:
  blender -b -P scripts/blender/storyboard.py -- out/liars-blue_bboard 25 projects/liars-blue <set> [hatch];
  sets: mayorOffice, parlour, townSquare, classroom, classroom hatch). Sheet: scripts/board_sheet.py -> out/blender/liars-blue_storyboard.jpg.
- First rough board sent. To fix next: town-square close-ups (19-20, 76-80) shot from behind the stage/podium;
  hatch scene (54-62) camera stuck behind the class TV; empty frames 33, 44-46 (mayor should be ON the class TV screen), 53 (close-up of the blue drop);
  some close-ups crop the head top; vary angles (over-the-shoulder, low/high) like the reference. Re-render with the new hair.
- **Hair fitted in Roblox Studio (2026-12-09, zaiyh: "hair doesn't fit"; fit_hair's guesses put the mayor's hair high and
  back, the teacher's over her eyes).** Place zzz, folder Workspace.HairFit: one copy of the R6 Rig per character, each hair
  wrapped in an Accessory (Handle + HairAttachment) and worn with Humanoid:AddAccessory (otto's MessyHairstyleAccessory has
  its own HairAttachment, so it is exact; grandma/mayor/teacher were fitted by eye by moving the HairAttachment). Keep the rigs
  ANCHORED: unanchored, the heads drifted 0.45 studs up and every judgement was off. The loose->worn move
  (Head.CFrame:ToObjectSpace(worn handle * loose handle^-1)) is baked into `<hair>_worn.obj` (+ "# head 0 0 0") by
  `scripts/roblox/wear_obj.py`; cast.json points at those files, and r6.roblox_hair places them like twists_worn (no fit_hair).
  Check: out/blender/hair_studio_front.png / _back.png. Otto's fringe covers the top of his eyes: that is the accessory itself.
- **Storyboard v2 (2026-12-09):** storyboard.py now tries the shot's angle (varied: 3/4 left/right, high, low), then the nearest
  angle whose line of sight to the face and chest is clear (ray casts), so no camera sits inside the podium, the class TV or
  Grandma's chair; wides frame the actors (rising over barriers); the mayor is rendered live in a studio at x 400 and put on
  the class TV and Grandma's TV (shots 13-16, 21, 30, 37-40, 44-46); 53 = the drop in the screen corner; the hatch shots
  55-61 have their own close-ups (hatch, goo, list, Grandma's line, last line). Town-square podiums lowered to the R6 cast's
  chest (they hid the mouths). Still to look at: 17/18/63/73 are the same empty hall wide; the mayor's office TV has no feed.
- **Extras (2026-12-09, zaiyh: "no extras at all"):** storyboard.py restages story.json's `crowds` per Blender set: classmates in
  the empty desk chairs, the debate audience in three rows behind the barriers, townsfolk walking the square's sides. Random
  outfits (no saturated blue), simple blocky hair (crowd rule), faces from the crowd's mood. Seeded by shot id, so stable.
- **Faces (zaiyh, 2026-12-09):** the kit faces read too goofy for the story: rebuild them with Face Kit 2, BUT keep the mayor's
  comic faces in the debate ending (76-80: smug grin, eye-roll, shocked, fuming): "those are awesome".
- Still open: blue-nose overlay on kit faces; glasses for grandma; Face Kit 2 (separated face parts, Documents/roblox blendeer/face kittt2.obj) for special/comedy faces.
- Roblox Studio is connected as an MCP server (Roblox_Studio, Studio's built-in StudioMCP via %LOCALAPPDATA%\Roblox\mcp.bat);
  scripts/roblox/AttachHair.server.lua wears a hair with Humanoid:AddAccessory. Never sign in to Roblox for the user.
- **Face Kit 2 faces (2026-12-09):** scripts/roblox/make_kit_faces.py builds 47 story faces (one eyes part + one mouth part each, eyes 14 px lower for this cast's fringes) into assets/roblox/faces/kit2; r6.face_decal uses them for everyone whose cast entry has no `faceSet: comic` (mayor and his blue variants keep the comic decals). Sheet: out/blender/liars-blue_kit_faces.png. Grandma's and Otto's fringes still cover their eyes in some shots (the hair meshes).
- **Stage 6 (2026-12-09):** sounds and mix unchanged from 2026-12-08 (public/audio/liars-blue.wav, sounds.json committed).
  zaiyh: build a Blender renderer, camera work "on the quality of" the old souls reference; render on the PC.
  Camera study: lab/camera-old-souls.md. Renderer: scripts/blender/render_video.py (moves end on the approved board
  framing; talk/blink faces from scripts/roblox/make_anim_faces.py; poses, blue fades, walking, live TV feed), whole
  video: `powershell -File scripts/blender/render_all.ps1 -Name liars-blue` -> out/liars-blue_blender.mp4 (Remotion
  BlenderFinal adds the same captions and mix).
- **Stage 5 APPROVED (2026-12-09):** zaiyh approved the Blender storyboard (commit ba0ec40: Studio-fitted hair, extras, Face Kit 2 faces, comic mayor). Next: stage 6, the project file (sound effects first; sounds.json already has zaiyh's own edits).
- **Mayor's hair refit in Studio (2026-12-09, zaiyh: 'fix the mayor's hair', 'use Roblox Studio'):** seen from the side in
  Workspace.HairFit.Fit_mayor the swept-back hair sat high and forward (back of the head bare). HairAttachment moved
  +0.1 y, -0.15 z (hair 0.1 down, 0.15 back; previous value in its PrevPosition attribute), handle re-placed as
  AddAccessory does. The same move is baked into assets/roblox/hair/mayor/sweptback_worn.obj (no cast.json offset).
