#!/bin/bash
# the whole cut: grade a raw recording, build the video, picture checks and the reviewer's pages.  usage: finish_draft.sh draft1 "Candles draft.mp4"
# cuts_motion.txt = cuts.txt plus the two real cuts inside s28 (to Mum the evening before, and back)
export PYTHONUTF8=1 CLIP_END=41.867; PY=.venv/Scripts/python.exe; D=projects/candles/studio; V=out/candles/$1; C="$V/$2"
REC_SETGRADE=$D/setgrade.json REC_SOFT=0 REC_GRAIN=0 $PY scripts/roblox/grade_frames.py $V/raw $V/graded --cuts $D/cuts.txt --sets $(cat $D/sets.txt) --jobs 6 | tail -1
$PY $D/clip.py $V/graded "$C" | tail -1
mkdir -p $V/review; $PY scripts/roblox/review_sheet.py "$C" $D/cuts.txt $V/review/p &
$PY scripts/roblox/video_check.py $V/graded --cuts $D/cuts_motion.txt | grep -v PASS; $PY scripts/roblox/look_check.py $V/graded; wait
