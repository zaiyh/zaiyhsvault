# Stage 8: technical validation

Mistakes: M12, M18, M21, M23, M24. A pass here says nothing about whether the picture is good.

| When | Script | Finds |
|---|---|---|
| each scene staged | `overlap_check.py`, `tech_check.luau`, `shot_mix.py` | lens or bodies in things, broken rigs, wrong sizes |
| before a long recording | `cut_scan.py`, `zfight_fix.py` on this set, 3 test frames | late cuts, flicker, blank window |
| after recording | `video_check.py`, `flicker_check.py` | freezes, pops, dead shots |
| after anything changes | `approved_check.py` | approved shots that moved |
| after sound | `phone_mix_check.py`, `sound_match.py` | quiet music, encoder glitches |

`look_check` and `tune_check` help find a cause. Their result never decides that a picture is good.
The send hook still asks for a `look_check` pass, so run it, and treat a miss as a question about the light, not as a grade to tune.
Read what each result says it measured. Rerun after a set, cast, light or shot change.

**Exit:** each script that applies has a fresh pass, or the failure is written in `state.md` with zaiyh's answer.
