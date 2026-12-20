# Eyes Down: notes

Started 2026-12-19 11:25. Length target ~2:00 after the speed-up (205 wpm) -> 5.5 h budget (MASTER-PROMPT 5b).

## zaiyh's musts (from idea.txt)
- Walk down the street to school every morning (the street is the recurring landmark).
- Everything repeats: the teacher's lesson, the students' actions, the lunch, the conversations.
- Everyone acts weird toward him when he asks about it.
- The revelation, then he looks up at the sun; the sun smiles; the world breaks.
- Very cinematic, side characters, talking faces, highly detailed.

## Script (pass 3, sent for script_yes)
- 425 words = 2:04 at 205 wpm. script_check: median 7, longest 18, short 28%, quotes 10, no shared five-word runs.
- Twist type: false villain (the creepy town is scared, not hostile; the sun is the watcher). One-line mechanism:
  "It likes this day. Do it right, and it stays happy." What the sun is stays unexplained (to confirm with zaiyh).
- Plants -> payoffs: orange (hook -> "I let it roll"), "Eyes down" (Mom -> lunch lady -> nobody looks up -> he looks up),
  sun lesson 93 million miles (-> last line), coffee at 9:14 (-> the test), empty desk (-> "He looked up"),
  window shadow (-> "The sun hadn't moved"), Nate's cow joke laugh (-> he doesn't laugh, stares at the floor).
- Must-show on screen: people walking eyes-down in every street wide; the shadow line across Eli's desk in every
  classroom shot; the sun always in the same spot of the street wides.

## zaiyh's answers (2026-12-19 11:40), script_yes
- Title: Keep Your Eyes Down ☀️ (my pick, not objected). Script unchanged (425 words).
- THE SUN: "a scary toothy grin, kind of menacing, otherworldly horror type of smile" (NOT my cute-creepy pick).
- What the sun is: left open, "I want people to argue."
- Music: he finds the track and adds it later (mix with a placeholder bed until then).
- Voice: "the same exact settings as Shield Summon" (Adam premade pNInz6obpgDQGcFmaJgB, eleven_v4, 1 take, flow
  nYWs2cOWLGuCjc90eJTZ, VOICE_PITCH_ST=3.5, slow_section speed 1.2 keep 0.35, reveal section speed 1.0 keep 0.6, 1.5 s tail).
- References: Old Souls is the quality bar, BUT this is a sunny bright video: pick DAYTIME Old Souls clips for
  light/colour; never copy his night grade.
- Budget: "as quick as possible without losing any quality." Cut time with reuse + parallel prep, not quality.
- Unanswered questions -> my picks stand: Eli catalog avatar (hoodie, backpack), cast as listed, new American
  suburban school reusing Back Row desks/props, 3 sets (street world, classroom, cafeteria), same bright morning
  every day, Eli's fate open, no on-screen day counter.

## Prep while script is with zaiyh
- Sets (proposed): street (whole suburban block: Eli's porch, corner grocery + the orange man, crosswalk, school front,
  yard, behind the gym), classroom, cafeteria. Ending VFX (smiling sun, sky cracking, falling sky pieces, street split)
  is new: build and test it first in the sets stage.

## Voice (2026-12-19 12:05)
- ElevenLabs Adam premade pNInz6obpgDQGcFmaJgB, eleven_v4, 1 take, flow nYWs2cOWLGuCjc90eJTZ node WTTrR4otkU0oMJPBp2jA, direction tags on emotional lines (prompt in the flow). raw 155.4 s / 164 wpm, 425/425 aligned (nine fourteen interpolated).
- VOICE_PITCH_ST=3.5 + `slow_section.py raw words_v1.json narration_pre.wav words_pre.json 348 424 1.2 0.35 1.0 0.6` (section = 'I stopped dead' .. end, 160 wpm) + 0.5 s added before 'Mrs. Kemp was wrong.' (1.1 s breath) + 1.5 s tail.
- Result 203 wpm, 127.5 s file, voice_check no problems. Pitch (numpy autocorr): raw 140.8 Hz -> 164.9 Hz (Shield final reads 180.5 on the same measure: calmer delivery, same settings). audio/eyes-down/ (gitignored); words.json committed. Listen copy: eyes-down_voice_203wpm.mp3.

## zaiyh's answers (2026-12-19 ~14:35)
- plan_yes: shots.md v1 approved as is.
- Look gate: daytime targets judged by eye (measure targets from daytime Old Souls clips only; never push to his night numbers; dark faces must stay readable).
- Storyboard after V1, per the stages.
- Eli is the recurring main character from now on (spec to assets/main_character/).

## Street light (zaiyh 2026-12-19 ~15:12)
Shown `out/eyes-down/street_light_before_after.jpg` (current vs exposure 0.7 / ambient +20%): "it looks good" -> keep the
CURRENT street light. V1 recorded with it (`out/eyes-down/v1`). Break taken; handoff in NEXT-SESSION.md.
- zaiyh 2026-12-20 ~07:00 ("if you think these changes are better go ahead and do em"): (1) suburb trim (DoorTrim,
  Column, Beam, CornerBoard) painted: Wood -> SmoothPlastic in library/sets/suburb/build.luau and live (96 parts); the
  Wood grain behind Mom made detail 1.68x. (2) shot_mix's W >= 20% is judged over the whole video, not the 8-shot V1
  slice (its paper has one W). Also: s5 lens yaw 65 -> 38 and Mom's collar arms 92 -> 76 deg (they crossed her face).
