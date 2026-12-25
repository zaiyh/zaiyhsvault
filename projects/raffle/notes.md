# Raffle (`raffle`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 121 words = 0:35. Title offered first: "Never Win The Town Raffle 🎟️".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the boy is new in town (why he misreads the rule); he drops the winning ticket in Mrs. Pike's basket instead of swapping tickets; the river takes one street a year instead of one flood; he ends on the roof having not told Mum, instead of holding her ticket.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 425 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/BUjjLkgbaAnJD3Y6Xvup). Raw 43.5 s, 167 wpm, 121/121 words
  ("River view," interpolated by align.py: the model hears one word, "riverview").
- `slow_section.py raw.wav words_v1.json narration.wav words.json 92 120 1.18 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "It takes one street a year" to the end.
- voice_check PASS: speech ends 36.51 s, 200 wpm (219 before the section, 170 in it), median pause 0.30 s.
  Pitch 118.5 Hz raw -> 142.9 Hz (Memory Shop 145.5, Streetlight 140, Old Souls ~186).
- listen.py on the timed file: every word found; differences are spellings only (mum/mom). It also "heard" a stray
  "1" after the last word: the level there is the tail of "Mum." fading into silence, nothing spoken.
- Nobody has listened to it. `audio/raffle/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.

## Shot plan on paper (2026-12-25), sent for `plan_yes`
- `shots.md` (39 shots; built from `studio/mkplan.py` + `studio/shots_head.md`, timed by `scripts/plan_count.py --write`),
  `sets.md`, `cast.md`, and the phone page `Raffle shot plan.html` (`scripts/plan_page.py raffle`, settings in
  `studio/page.json`). Nothing is built in Studio.
- Count: 39 shots = 1.07 a second of voice, median 0.90 s, longest 1.48 s, W 26 / F 26 / M 23 / I 18 / C 8, 121/121 words.
  The last shot (s39) is 1.18 s of picture on "haven't told Mum.", then 1.5 s of black.
- Reviewer agent (qa-reviewer) on paper: FAIL twice. Pass 1, 13 faults; pass 2 on the rewritten table, 18 more, mostly
  rows that no longer agreed after the rewrite. All 31 fixed; no third pass. What it taught: write for R6 from the
  start (no fingers, no eye movement, no kneeling, no child on a hip: head turns, face swaps, a hand prop for inserts),
  and after rewriting rows re-read the neighbours (water level, costume, who is where).
- Mine, flagged to zaiyh in shots.md: WELCOME leaflet (s5), kid whispering the rule (s6), gate + HILL HOUSE / WINNERS
  ONLY + child at the gate (s7-s10, s34), SOLD RIVER VIEW! board (s22-s23), his face at the lit window (s25), RIVER
  STREET sign in the flood (s31), yellow dressing gown and pyjamas on the hill (s34-s36), the roof as a home (s37), Mum
  pats her pocket (s39). Also: a hand prop with fingers for s2, s4, s13; Mrs. Pike in the town cape with a plum scarf.
- Not done: music pick (promised with the plan, not listened to), reference clips not re-opened, the 10 fps hook sheet
  and the six-frame comparison (both need Studio).
- Hours: both shot plans (Raffle and Class Photo) took about 0.45 h together against 0.5 h each.
