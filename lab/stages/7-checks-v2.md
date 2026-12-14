# Stage 7: checks, storyboard, V2 draft cut

Ends with `storyboard_sent`, `reviewer_run`, then `v2_yes`. Numbers first, then eyes.

## 1. Pass-through scan
`scripts/roblox/overlap_check.py <Shots.lua> --step 3` over the whole timeline.
- Zero FIX lines at depth >= 5 for anything in view (far background people matter less).
- ZERO "LENS" lines: the camera is never inside or against a part, first to last frame of every move.
- Every "no face in view" range is an insert its line names, <= 1 s, or it gets re-shot.

## 2. Framing sheet + storyboard
- First, middle and last frame of every shot (`studio_rec.py --frames`), then `look_check.py` on it. Every measure PASS.
- `shot_mix.luau` + `shot_mix.py`: the REAL on-camera sizes hit the mix, every set opens with a wide, no shot closer
  than its paper size. (Star Gap V2: paper said 18% wides, the camera gave 9%.)
- Send zaiyh the storyboard + shot list -> fill `storyboard_sent`.

## 3. Reviewer
- Run it as a general-purpose agent told to read `.claude/agents/qa-reviewer.md` AND `lab/MASTER-PROMPT.md` + the
  stage files. It checks the shot list, the framing sheet and the numbers: framing vs Old Souls, readable faces, an
  action in every shot, does the shot fit its line, repeated setups. Fill `reviewer_run`.
- Later rounds see ONLY the changed shots. At most 3 rounds; then fix what's left myself.
- Check a claim cheaply before spending a fix round on it (the Well's "see-through" sleeve was solid).
- First video with the reviewer: calibrate it once with real Old Souls frames mixed in. If it fails Old Souls it is too
  harsh; if it can't tell them apart, don't trust it on picture quality.

## 4. V2 draft cut
- Record the whole video fast and small (studio_vrec is fine for a draft; no `--tiles`), with the voice and music.
- `video_check.py <dir> --cuts <starts.txt>`: motion, shot length, pops, running time (its frozen line only counts on
  final frames). Fails are design faults: fix the shot list, not the grade.
- Read the 1-fps contact sheets myself. Run the send check. Send zaiyh the phone copy.
- The final recording starts only after his yes -> `v2_yes` holds his words.

## Checklist
- [ ] overlap_check: zero LENS, no pass-through in view
- [ ] Framing sheet look_check PASS; shot_mix PASS on real sizes
- [ ] Storyboard sent; reviewer run (<= 3 rounds)
- [ ] V2 video_check PASS; sheets read; send check recorded

## From past videos (lessons.md line refs)
- After a patch, verify the changed line actually saved before recording. (369)
- Regenerate sheets/storyboards after the last edit: stale frames misled a review. (485)
- Prove a shot steady by measuring per-region frame change over the whole shot, never by eye on a few frames. (732, 740)
- After any change that resizes things, re-check every shot that frames them. (588)
- After retiming, list each shot's action range: only forward, no moment shown twice; check voice sync on every line. (745, 749)
- Reviewer scores vary ~4 points between runs: compare item by item, not totals. (367)
- Keep all frames until zaiyh says final; fixes re-render only changed shots. (729)
