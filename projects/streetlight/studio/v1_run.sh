#!/bin/sh
# V1 (s1-s7, the first scene): build, overlap_check, tech_check, shot_mix, record every frame, video_check, look_check.
# usage: sh projects/streetlight/studio/v1_run.sh <out name> [raw]
#   raw = REC_POLISH=0 (video_check reads motion and pops on the raw pass); without it the recorder grades with
#   studio/setgrade.json (look_check reads that pass).
cd /d/zaiyhsvault || exit 1
name=${1:-v1}; mode=$2
export PYTHONUTF8=1 REC_STUDIO=${REC_STUDIO:-66dbd2c0-4a69-4b43-bab0-43c89353133a}; export STUDIO_ID=$REC_STUDIO
py=.venv/Scripts/python.exe; shots=projects/streetlight/studio/V1Shots.lua; d=out/streetlight/$name; mkdir -p out/logs "$d"
$py projects/streetlight/studio/build_v1.py > /dev/null || exit 1
$py scripts/roblox/overlap_check.py $shots --step 2 > out/logs/sl_v1_overlap.log 2>&1; tail -4 out/logs/sl_v1_overlap.log
$py scripts/roblox/run_luau.py scripts/roblox/tech_check.luau 600 projects/streetlight > out/logs/sl_v1_tech.log 2>&1; tail -2 out/logs/sl_v1_tech.log
$py scripts/roblox/push_module.py $shots Shots > /dev/null
$py scripts/roblox/run_luau.py scripts/roblox/shot_mix.luau 300 projects/streetlight > out/streetlight/v1_shot_mix.txt 2> out/logs/sl_v1_mixrun.log
$py scripts/roblox/shot_mix.py projects/streetlight/shots.md out/streetlight/v1_shot_mix.txt --part > out/logs/sl_v1_mix.log 2>&1; tail -14 out/logs/sl_v1_mix.log
grep -q "RESULT PASS" out/logs/sl_v1_mix.log || { echo "STOPPED: a shot is closer than its paper size (shot_mix), nothing recorded."; exit 1; }
$py scripts/roblox/run_luau.py projects/streetlight/studio/v1_cuts.luau 300 projects/streetlight | grep -E "^s[0-9]+ [0-9]+$" > out/streetlight/v1_cuts.txt; tr '\n' ' ' < out/streetlight/v1_cuts.txt; echo
if [ "$mode" = raw ]; then export REC_POLISH=0; else export REC_SOFT=1 REC_GRAIN=0.003 REC_SETGRADE=projects/streetlight/studio/setgrade.json; fi
# REDO="0-119 252-290" re-records only those frames (the recorder skips frames on disk); without it every frame is recorded again
if [ -n "$REDO" ]; then for r in $REDO; do for i in $(seq ${r%-*} ${r#*-}); do rm -f "$d"/$(printf %04d $i).jpg; done; done; else rm -f "$d"/*.jpg; fi
$py scripts/roblox/studio_rec.py $shots "$d" > out/logs/sl_$name.log 2>&1; tail -1 out/logs/sl_$name.log
echo "frames: $(ls "$d"/*.jpg | wc -l)"
$py scripts/roblox/video_check.py "$d" --cuts out/streetlight/v1_cuts.txt > out/logs/sl_${name}_video.log 2>&1; tail -12 out/logs/sl_${name}_video.log
[ "$mode" = raw ] || { $py scripts/roblox/look_check.py "$d" > out/logs/sl_${name}_look.log 2>&1; tail -12 out/logs/sl_${name}_look.log; }
