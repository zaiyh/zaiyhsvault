# Stage 7: checks, storyboard, draft cut

Ends with `storyboard_sent`, `reviewer_run` and the reviewer's PASS on the draft. Numbers first, then eyes. **zaiyh is not asked here**
(three approvals, 2026-12-26). Videos started before that day still send him the V2 draft and wait for `v2_yes`.

## 1. Pass-through scan
`scripts/roblox/overlap_check.py <Shots.lua> --step 3` over the whole timeline.
- Zero FIX lines at depth >= 5 for anything in view (far background people matter less).
- ZERO "LENS" lines: the camera is never inside or against a part, first to last frame of every move.
- Every "no face in view" range is an insert its line names, <= 1 s, or it gets re-shot.

## 2. Framing sheet + storyboard
- First, middle and last frame of every shot (`studio_rec.py --frames`), then `look_check.py` on it. Every measure PASS.
- `shot_mix.luau` + `shot_mix.py`: the REAL on-camera sizes hit the mix, every set opens with a wide, no shot closer
  than its paper size. (Star Gap V2: paper said 18% wides, the camera gave 9%.)
- Send zaiyh the storyboard + shot list -> fill `storyboard_sent`. Don't wait for an answer; a note from him is fixed before the long
  recording.
- Billboard images (BillboardGui faces, signs, the sun) come out turned 90 deg: the recorder rolls the camera for 9:16.
  Set ImageLabel.Rotation to cancel the roll and confirm each one upright on the storyboard (Eyes Down sun, 2026-12-20).

## 3. Reviewer
- Run it as a general-purpose agent told to read `.claude/agents/qa-reviewer.md` AND `lab/MASTER-PROMPT.md` + the
  stage files. It checks the shot list, the framing sheet and the numbers: framing vs Old Souls, readable faces, an
  action in every shot, does the shot fit its line, repeated setups. Fill `reviewer_run`.
- Later rounds see ONLY the changed shots. At most 3 rounds; then fix what's left myself.
- Check a claim cheaply before spending a fix round on it (the Well's "see-through" sleeve was solid).
- DONE CORRECTLY BEFORE RECORDING (zaiyh 2026-12-14, Star Gap: 8 shots re-recorded after the final recording: "we
  shouldn't have to fix or re record it should be done correctly"). A recording starts only once the reviewer has
  FINISHED on stills of every shot AND every fault it found is fixed and re-checked on stills. Never start a recording
  with known faults planned for a re-record later. Never run the reviewer in parallel with a recording.
- First video with the reviewer: calibrate it once with real Old Souls frames mixed in. If it fails Old Souls it is too
  harsh; if it can't tell them apart, don't trust it on picture quality.

## 4. Draft cut
- Record the whole video with `studio_rec.py` (frame by frame on the DSR viewport, no `--tiles`), with the voice and
  music. NOT studio_vrec (Back Row 2026-12-15: 57 white sync-flash frames, 18.7% frozen; The Well: 10% frozen).
- Before recording: Studio in front, nothing full-screen over it (Roblox Player, NVIDIA panel), 3 test frames looked at
  (Shield Summon 2026-12-18: 731 blank frames). The recorder stops on a blank frame.
- `video_check.py <dir> --cuts <starts.txt>`: motion, shot length, pops, running time (its frozen line only counts on
  final frames). Fails are design faults: fix the shot list, not the grade.
- Read the motion pages of the whole draft myself (`review_sheet.py`), then the reviewer judges that exact file (`review_record.py`).
  The final recording starts only on its PASS, with every Critical and Major fixed (the recording hook checks it).
- Older videos: run the send check, send zaiyh the phone copy; the final starts only after his yes -> `v2_yes` holds his words.

## Checklist
- [ ] overlap_check: zero LENS, no pass-through in view
- [ ] Framing sheet look_check PASS; shot_mix PASS on real sizes
- [ ] Storyboard sent; reviewer run (<= 3 rounds)
- [ ] Draft video_check PASS; motion pages read; reviewer PASS on the draft

## Gate plan (to build after Star Gap V3; the hook enforces it, not memory)
- `scripts/hooks/rec_gate.py`: studio_rec.py (any run over 450 frames) is blocked unless, all NEWER than Shots.lua:
  shot_mix PASS, look_check on the current framing sheet logged, overlap_check 0 LENS / 0 FIX in view, and gates.json
  `reviewer_clear` = the reviewer finished on stills of every shot with 0 open faults (each fixed and re-checked).
- The hook refuses while a reviewer run is still open (no reviewer in parallel with a recording).
- build_shots.py fails on a person shot with a hand-placed camera and no written reason.
- A time budget per stage is posted at the start; say at once when a stage runs over.

## From past videos (lessons.md line refs)
- After a patch, verify the changed line actually saved before recording. (369)
- Regenerate sheets/storyboards after the last edit: stale frames misled a review. (485)
- Prove a shot steady by measuring per-region frame change over the whole shot, never by eye on a few frames. (732, 740)
- After any change that resizes things, re-check every shot that frames them. (588)
- After retiming, list each shot's action range: only forward, no moment shown twice; check voice sync on every line. (745, 749)
- Reviewer scores vary ~4 points between runs: compare item by item, not totals. (367)
- Keep all frames until zaiyh says final; fixes re-render only changed shots. (729)

- Z-fighting (zaiyh 2026-12-19, Shield Summon cell back wall; again 2026-12-25 Streetlight: "please make sure that
  some of the walls are not glitching"): before recording run `scripts/roblox/zfight_fix.py projects/<video>`. It runs
  `zfight_scan.luau` until that passes: every pair of block parts whose faces share a plane (within 0.003) and overlap
  in the open is moved 0.04 apart. Two parts of the SAME colour and material still flicker when the material has a
  pattern (brick, planks, slate): Streetlight had 1,665 such pairs (house walls running through each other at the
  corners, garden-wall corners) that a scan looking only for different looks passed. After recording run
  `scripts/roblox/flicker_check.py <frames> --cuts <starts.txt>` and look at its sheet (people, lamps and smoke show up
  too). Fix the library builder too: side walls go between the front and back walls, and a set's build ends with zfight_fix.
- Lens blocked: overlap_check misses a body right in front of the lens (Eyes Down s90). Look at the first/mid/last frame of every shot before the full recording.

- ONE ROUND, THEN SHOW (lessons 2026-12-24, One More Second final vs Old Souls): a check that still fails after one round of fixes goes to zaiyh with the numbers and a choice. Stills of every shot go to zaiyh, and the reviewer runs on them, before any scene is recorded in motion. The 450-frame allowance is one for the whole video.
- A FAULT ZAIYH SAW THAT I HAVE NOT LOCATED (lessons 2026-12-24, One More Second final vs Old Souls): ask for the time in the video first; with a deadline, the first line says what cannot be done inside it.
