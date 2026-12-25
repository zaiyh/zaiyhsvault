# Class Photo (`class-photo`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 119 words = 0:35, draft 3 adds the stake "Count it, and the extra one has to go" and the last line "Tomorrow, she gets the whole chair". Title offered first: "Don't Count The Class Photo 📸".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the lunch tray clue is replaced by his little sister Junie being in his class this year and sitting on half her chair; roll call kept.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 440 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/dGNko7nynGNLNXJ95KP4). Raw 46.8 s, 152 wpm (long tagged pauses),
  119/119 words, none interpolated.
- `slow_section.py raw.wav words_v1.json narration.wav words.json 94 118 1.22 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "Junie sat down by the window" to the end. First try (section from
  "At roll call", speed 1.2) gave 187 wpm and 38.5 s: too slow, so the section was shortened.
- voice_check PASS: speech ends 36.60 s, 197 wpm (217 before the section, 163 in it), median pause 0.29 s, one 1.13 s
  gap before "Junie" (kept: the breath before the ending). Closing line 2.56 s raw and 2.56 s timed (not rushed).
  Pitch 121.2 Hz raw -> 145.5 Hz.
- listen.py on the timed file: every word found; differences are spellings only (twenty-one/21, Miss/Ms). It "heard"
  a stray "so" at 28.8 s: that stretch measures as silence after "window." fades, nothing spoken.
- Nobody has listened to it. `audio/class-photo/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.

## Shot plan on paper (2026-12-25), sent for `plan_yes`
- `shots.md` (36 shots; built from `studio/mkplan.py` + `studio/shots_head.md`, timed by `scripts/plan_count.py --write`),
  `sets.md`, `cast.md`, and the phone page `Class Photo shot plan.html` (`scripts/plan_page.py class-photo`, settings in
  `studio/page.json`). Nothing is built in Studio.
- Count: 36 shots = 0.98 a second of voice, median 0.98 s, longest 1.73 s, W 22 / F 31 / M 19 / I 19 / C 8, 119/119 words.
  The last shot (s36) is 0.92 s of picture on "the whole chair.", then 1.5 s of black. One detail shot with no face
  runs 1.3 s (s33, ME AND being written).
- Reviewer agent (qa-reviewer) on paper: FAIL twice. Pass 1, 18 faults; pass 2 on the rewritten table, 14 more. All 32
  fixed; no third pass. Dropped on its advice: "no reflection, no shadow" (Roblox cannot show a missing reflection),
  twelve hall photos (now five), a PHOTO DAY TOMORROW banner (this year's photo already hangs).
- Mine, flagged to zaiyh in shots.md: the navy coat hiding the red jumper until s23; Junie exactly his size; five hall
  photos = five years; his hand hiding the back-row end (s2); the card PLEASE DON'T COUNT US (s6); the bare peg
  between the door and the photo (s8); Junie's drawing and ME AND (s11, s33); the empty register line (s25); Miss Hale
  can see him (s27); Junie does not slide over (s36).
- Room layout, fixed: the wall opposite the windows holds, from the front: open door, bare peg, class photo with card,
  twenty named pegs. In this year's photo the end of the back row is never in view before the hall.
- Not done: music pick, reference clips not re-opened, the 10 fps hook sheet and the six-frame comparison (need Studio),
  the two-on-one-chair test still.
- Hours: both shot plans (Raffle and Class Photo) took about 0.45 h together against 0.5 h each.
