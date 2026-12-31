# Stage 8: technical validation

Mistakes: M12, M18, M21, M23, M24. A pass here says nothing about whether the picture is good.

| When | Script | Finds |
|---|---|---|
| each scene staged | `scripts/roblox/record.py ... --check-only` | wrong sizes, still or missing camera moves, lens or bodies in things, broken rigs, flicker |
| flicker found | `zfight_fix.py` shows the pairs; fix the builder | |
| before a long recording | `cut_scan.py`, 3 test frames | late cuts, blank window |
| recording | `record.py` (runs the checks again, records, then `video_check`, `flicker_check` and `cam_motion` on the frames) | freezes, pops, dead shots |
| after anything changes | `approved_check.py` | approved shots that moved |
| after sound | `phone_mix_check.py`, `sound_match.py` | quiet music, encoder glitches |

`look_check` and `tune_check` help find a cause. Their result never decides that a picture is good.
The send hook still asks for a `look_check` pass, so run it, and treat a miss as a question about the light, not as a grade to tune.
Read what each result says it measured. Rerun after a set, cast, light or shot change.

**Exit:** each script that applies has a fresh pass, or the failure is written in `state.md` with zaiyh's answer.
