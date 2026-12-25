#!/bin/sh
# The three checks that must pass on V2Shots.lua before any recording (about a minute): overlap, rigs, real shot sizes. Records nothing.
cd /d/zaiyhsvault || exit 1
export PYTHONUTF8=1 REC_STUDIO=${REC_STUDIO:-66dbd2c0-4a69-4b43-bab0-43c89353133a}; export STUDIO_ID=$REC_STUDIO
py=.venv/Scripts/python.exe; sh=projects/streetlight/studio/V2Shots.lua
$py scripts/roblox/overlap_check.py $sh --step ${1:-3} > out/logs/sl_v2_overlap.log 2>&1; grep -v INFO out/logs/sl_v2_overlap.log | cut -c1-130
$py scripts/roblox/run_luau.py scripts/roblox/tech_check.luau 600 projects/streetlight > out/logs/sl_v2_tech.log 2>&1; tail -2 out/logs/sl_v2_tech.log | cut -c1-200
$py scripts/roblox/run_luau.py scripts/roblox/shot_mix.luau 300 projects/streetlight > out/streetlight/v2_shot_mix.txt 2>/dev/null; $py scripts/roblox/shot_mix.py projects/streetlight/shots.md out/streetlight/v2_shot_mix.txt 2>&1 | tail -20
