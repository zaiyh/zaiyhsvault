#!/bin/bash
# grade a raw recording, build the clip, run the picture checks and the reviewer's pages.  usage: finish_clip.sh v2
export PYTHONUTF8=1; PY=.venv/Scripts/python.exe; D=projects/candles/studio; V=out/candles/$1; C="$V/Candles first clip.mp4"
SETS=s1=tea,s2=tea,s3=tea,s4=street,s5=street,s6=street,s8=tea,s9=tea,s10=tea,s11=tea,s12=tea,s13=tea,s14=tea
REC_SETGRADE=$D/setgrade.json REC_SOFT=0 REC_GRAIN=0 $PY scripts/roblox/grade_frames.py $V/raw $V/graded --cuts $D/cuts_v1.txt --sets $SETS --jobs 6 | tail -1
$PY $D/clip.py $V/graded "$C" | tail -1
mkdir -p $V/review; $PY scripts/roblox/review_sheet.py "$C" $D/cuts_v1.txt $V/review/p &
$PY scripts/roblox/video_check.py $V/graded --cuts $D/cuts_v1.txt | grep -v PASS; $PY scripts/roblox/look_check.py $V/graded; wait
