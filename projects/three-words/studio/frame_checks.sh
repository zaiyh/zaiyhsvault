#!/bin/sh
# The three checks that only read recorded frames, at the same time.   frame_checks.sh <frames dir>
Y=.venv/Scripts/python.exe; L=out/logs; C=projects/three-words/cuts.txt
$Y scripts/roblox/look_check.py "$1" > $L/tw_look.txt 2>&1 & $Y scripts/roblox/video_check.py "$1" --cuts $C > $L/tw_video.txt 2>&1 & $Y scripts/roblox/cam_motion.py "$1" --cuts $C > $L/tw_cam.txt 2>&1 & wait
for f in look video cam; do echo "== $f"; tail -22 $L/tw_$f.txt | cut -c1-210; done
