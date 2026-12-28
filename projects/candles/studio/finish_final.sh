#!/bin/bash
# the final from its full-quality raw frames: grade, build, then the independent checks side by side.  usage: finish_final.sh final "Candles.mp4"
export PYTHONUTF8=1 CLIP_END=41.867; PY=.venv/Scripts/python.exe; D=projects/candles/studio; V=out/candles/$1; C="$V/$2"; L=out/logs; mkdir -p $V/review
REC_SETGRADE=$D/setgrade.json REC_SOFT=0 REC_GRAIN=0 $PY scripts/roblox/grade_frames.py $V/raw $V/graded --cuts $D/cuts.txt --sets $(cat $D/sets.txt) --jobs 6 | tail -1
$PY $D/clip.py $V/graded "$C" | tail -1
$PY scripts/roblox/review_sheet.py "$C" $D/cuts.txt $V/review/p > /dev/null &
$PY scripts/roblox/look_check.py $V/graded > $L/ca_lf.txt 2>&1 &
$PY scripts/roblox/video_check.py $V/graded --cuts $D/cuts_motion.txt > $L/ca_vf.txt 2>&1 &
wait; cat $L/ca_lf.txt $L/ca_vf.txt
$PY scripts/sound_match.py out/candles/v1/clip.wav "$C" | tail -2
$PY scripts/phone_mix_check.py out/candles/v1/stem $($PY -c "import json;print(json.load(open('projects/candles/words.json',encoding='utf-8-sig'))['speech_end'])") | tail -1
$PY scripts/roblox/approved_check.py $V/graded "out/candles/v14/Candles first clip.mp4" | tail -2; date +%H:%M
