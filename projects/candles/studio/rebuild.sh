#!/bin/bash
# After opening Candles.rbxl: the ca_ meshes live in one Studio session only (a reopened place shows boxes), so push them again and rebuild what wears them.
# usage: REC_STUDIO=<id> STUDIO_ID=<id> bash projects/candles/studio/rebuild.sh
set -e; export PYTHONUTF8=1; PY=.venv/Scripts/python.exe; D=projects/candles/studio
for p in library/props/ca_*/; do n=$(basename $p); $PY scripts/roblox/push_glb.py $p/${n}_parts.glb $p/${n}_parts.json $n CA_Props | tail -1 | cut -c1-160; done
$PY scripts/roblox/push_anims.py | tail -1 | cut -c1-160
$PY scripts/roblox/run_luau.py $D/cast.luau 100 | tail -1 | cut -c1-160
$PY $D/build_sets.py dining street | cut -c1-160
for z in SET_DINING SET_STREET; do ZF_ROOT=$z $PY scripts/roblox/zfight_fix.py projects/candles 10 | grep RESULT; done
