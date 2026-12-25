#!/bin/sh
# Look-gate stills for one Streetlight set: push the moods, record the six cast stills RAW, search a grade, then record
# them graded and run tune_check + look_check. The town needs REC_SOFT=1 (and a little REC_GRAIN) exported for search AND graded.
# START="gain=.. cool=.. LIFT=.. ..." refines a search around an earlier BEST line.   usage: sh projects/streetlight/studio/gate_set.sh <set> <raw|search|graded> [tries]
set -e; cd /d/zaiyhsvault; S=$1; STEP=${2:-raw}; N=${3:-40}
export PYTHONUTF8=1; PY=.venv/Scripts/python.exe; G=out/streetlight/gate; mkdir -p $G out/logs
setgate() { $PY scripts/roblox/push_module.py projects/streetlight/studio/SLMoods.lua SLMoods > /dev/null
  printf 'workspace:SetAttribute("GateSet", "%s") return "GateSet %s"' $S $S > out/streetlight/gateset.luau; $PY scripts/roblox/run_luau.py out/streetlight/gateset.luau 60 projects/streetlight; }
if [ $STEP = raw ]; then setgate; mkdir -p $G/${S}_raw; rm -f $G/${S}_raw/*.jpg
  REC_POLISH=0 $PY scripts/roblox/studio_rec.py projects/streetlight/studio/SLGateStills.lua $G/${S}_raw --frames 0,1,2,3,4,5 | tail -1; fi
if [ $STEP = search ]; then $PY scripts/roblox/tune_search.py $G/${S}_raw --n $N ${START:+--start "$START"} > out/logs/sl_tune_$S.log 2>&1; tail -16 out/logs/sl_tune_$S.log; fi
if [ $STEP = graded ]; then setgate; mkdir -p $G/$S; rm -f $G/$S/*.jpg
  REC_SETGRADE=projects/streetlight/studio/setgrade.json $PY scripts/roblox/studio_rec.py projects/streetlight/studio/SLGateStills.lua $G/$S --frames 0,1,2,3,4,5 | tail -1
  $PY scripts/roblox/tune_check.py $G/$S > out/logs/sl_tunecheck_$S.log 2>&1 || true; tail -18 out/logs/sl_tunecheck_$S.log
  $PY scripts/roblox/look_check.py $G/$S > out/logs/sl_lookcheck_$S.log 2>&1 || true; tail -10 out/logs/sl_lookcheck_$S.log; fi
