# Streetlight: notes

## Decisions
- 2026-12-24 zaiyh picked the idea ("Yeah let's do streetlight") and gave one must: it starts with "In this town".
  That keeps a rule opener the script skill normally bans; here the rule is itself the threat and the cost lands in
  the second sentence. His must wins.
- Length, music and other musts were asked once and not answered. Assumed until he says otherwise: about 1:15-1:30,
  two-song structure with the swap on the turning line, Old Souls as the only reference.
- Script draft 1 sent 2026-12-24 (293 words = 1:26 at 205 wpm). Waiting for `script_yes`.
- 2026-12-24 zaiyh on draft 1: "Pls follow the master prompt but I don't want a long video". Draft 2 cut to
  224 words = 1:06 (the ~1 min column, about 4 h). Cut: the baker (rule shown on a stranger), "Moved where?",
  the teacher and best friend switches, "The lights don't warn you. They pick.", "I light the lamps now."
  Waiting for `script_yes` on draft 2.
- 2026-12-24 zaiyh: "Check everything". Draft 3 (229 words = 1:07) fixes two holes the check found:
  (1) the last line asked "who turned it off" though the switch had just dropped by itself on screen, so the
  answer was "nobody"; the false fix is now "our light came on, then next door's went out" (shows the rule, the boy
  nearly kills the neighbours) and the last lines point at the ladder: "But his ladder was on our post that night.
  And I still don't know why." (2) the baker is back (11 words) so the rule is shown on a stranger and
  "gone by sunrise" is planted before Mr. Pike pays it off.
  Checked and fine: no overlap with the old Lanterns video (different premise), no reused names or five-word runs,
  title rules, gates.json valid, session hook reports streetlight as the live video, both One More Second songs are
  in `audio/one-more-second/` (music_upbeat_beginning.m4a, music_sad_ending.m4a).
  Not checkable before the voice exists: real read time and how lines sound aloud.
- 2026-12-24 zaiyh asked for the script compared with the Old Souls script and its retention devices used.
  See `script-vs-old-souls.md`. Draft 4 (240 words = 1:10) adds: "It doesn't say which one.", "Bed, love.",
  Pop and Click, and a turn after the twist ("One a month, son. You pick now.") with the last line
  "And now I pick who dies next." Waiting for `script_yes` on draft 4. Draft 3 is commit b4479621.
- 2026-12-24 zaiyh on draft 4: "I like this a lot better." NOT counted as `script_yes`; asked him for a plain yes.
- ANIMATION MUST (zaiyh 2026-12-24): "The animation shouldn't rely exclusively on narration and moving cameras."
  His seven beats and the acting for every other line are in `animation-direction.md`; each of his seven gets its own
  shot row and storyboard still.
- 2026-12-24 zaiyh rewrote two places (draft 5). Ending, his words: "Mum packed my lunch the next day too. That
  night, another streetlight went out. And somehow, I already knew which switch to pull." Switch line, his words:
  "Then I saw a switch covered in dust. It was the only one without a name." and "Visually, make it noticeably older
  than the others. This should feel like something that was never supposed to be touched." (a look MUST for the prop).
  My one change to fit his ending: Pike's "One a month, son. You pick now." became "You pick now, son.", because a
  light going out the very next night contradicts "one a month". The ladder-on-our-post last line is gone.
- `script_yes` 2026-12-24 16:24 (his words in gates.json). Final script 239 words. The script stage took 3.4 h on
  the clock against 0.5 h planned: five drafts on his notes. The 4 h plan restarts from here.
- zaiyh 2026-12-24, during the voice stage: "when doing everything, reread the master prompt. And please focus
  heavily on the animation and the views." Reread MASTER-PROMPT and the stage file at the start of every stage.
  "The views" is read as the camera views (wides, world, shot mix); ask if he meant view count.
- MUSIC (zaiyh 2026-12-24): "For the soundtrack use the same soundtrack from the last video made". That is the
  One More Second music: its two songs, swap on the turning line. Swap point proposed: "I pulled it."
- Open question proposed for the comments: who turned the boy's switch off (did Mr. Pike set it up?). It carries
  zaiyh's "was the boy right to move it". Needs his yes.

## Story in 3 sentences
A boy's streetlight goes out, which means his mum dies by sunrise. In the lamplighter's shed he learns a dark light
cannot be relit, only moved to another house. He moves it to the one switch with no name: the lamplighter's own, who
had waited sixty years for someone to do it and hands him the ladder.

## Plants and payoffs
- Mum packing tomorrow's lunch -> "Mum's lunchbox" at the choice -> "packed my lunch the next day too".
- Ladder on our post, shed door open (he never does either) -> he set it up -> "who turned it off".
- "gone by sunrise" (the baker) -> Mr. Pike gone by sunrise.
- The switch with no name, just dust -> his own.

## Hour plan (sent 2026-12-24 13:00)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard stills 0.5 h,
recording 1.25 h (1 h per minute), final 0.5 h. Total 4.75 h. At 1:26 the recording line is 1.4 h, total 4.9 h.

## Time spent
- Stage 0 + script draft 1: 13:00-13:25 (0.4 h of the 0.5 h line; voice still to do).

## Voice take 1 (2026-12-24)
- Adam - Dominant, Firm (premade pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 822 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/52LwpY0WlmUzXkiKprTU). One voice reads every line, Mum and Mr. Pike too.
- Raw 82.5 s / 174 wpm, 239/239 words aligned (interpolated: streetlight x2, lamplighter: the model hears two words).
- `slow_section.py raw.wav words_v1.json narration.wav words.json 181 238 1.14 0.35 1.0 0.6` with VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Section = "Down the street" to the end, 178 wpm.
- Result: 70.2 s, 206 wpm, median pause 0.31 s, voice_check no problems. Pitch 115.1 Hz raw -> 140.4 Hz
  (One More Second 152 Hz, Old Souls ~186 Hz). `audio/streetlight/narration.wav` (gitignored); words.json here.
- Chopped-word check: `listen.py` could not run (its small.en model is not on this PC and downloads are off), so the
  timed file was re-transcribed with align.py's model instead. Every word was found except "Pop.", which it heard in
  the raw read but not after timing: that word needs zaiyh's ear. Nobody has listened to this file.
- First word starts at 0.30 s, not on frame 0: trim in the mix.

## Studio (2026-12-24)
- Studio was closed; opened by its exe on place 3newwwww (know-how line 131). `REC_STUDIO=93e260a4-ed8b-45d7-a6b9-956bb2e04901`
  until the next restart. The place took about 4 minutes to load before the bridge connected.
- `library/sets/lamp_lane/build.luau` -> `workspace.SetLampLane` at (52000, 0, 0), about 4,100 instances: 16 terraced
  houses (odd numbers left, even right; the boy at 7, dinner family at 5, the baby at 9), one streetlight per house
  (`Lamps.Lamp_<n>`: Glow, Pool, Moths), the dead bakery corner, the lamplighter's works and Mr. Pike's cottage closing
  the far end, a hill of lit houses, a clock tower, notice board with the rule, bunting, chimney smoke, moths.
  Run: `run_set.py library/sets/lamp_lane/build.luau 300`.
- `studio/SLMoods.lua`: seven moods (lane, kitchen, shed, dinner, dawn, morning, lastnight). First values, not tuned.
- `studio/peek.py`: viewport grab for me only (no polish, no gate). Its stills are NOT sendable: the send check wants
  look numbers on recorded stills with the cast in them.
- Not built yet: the three interiors (kitchen in 7, dining room in 5, the switch wall in the works), the cast, the
  hero props (lunchbox, ladder, switch wall, the nameless switch), the people and animals of the living world.

## 2026-12-24 16:57: street rebuilt after zaiyh rejected the first build
- His words: "the streets are way too close. I don't like that build at all." "the street is like super small. You got to make it bigger... the houses are too close. There's no type of like landscape to it. It's just houses... Please watch Old Souls for how they did their layout from cities, streets." "Don't recycle sets unless the plot calls for it too. Let's try to be creative and different in our builds." "If you don't think old source has enough reference to how streets were built, please let me know."
- Reference is enough for layout: the channel's Hexed video (valley town). Numbers and the v1/v2 table: `layout-vs-old-souls.md`.
- Lamp Lane v2 is in Studio (SetLampLane at 52000, ground y 2): terrain.luau, build.luau, landscape.luau in that order. Layout sheet beside Old Souls sent 16:57 ("Lamp Lane v2 layout vs Old Souls.jpg"); waiting for his word on the layout before dressing further.
- NOT done: interiors.luau still has v1 positions (never run in Studio); houses need more shape; old town dark from above; no cast, movers, grade or look numbers.
- Studio id this session: 93e260a4-ed8b-45d7-a6b9-956bb2e04901 (changes when Studio restarts).
