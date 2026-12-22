#!/bin/bash
# 9 threats of 2026-12-22: Meshy raw -> game model (idle). Usage: bash blender/batch_new9.sh low Cap tris rot idle [low Cap tris rot idle ...]
B="C:/Users/isaia/Downloads/roblox short soundtrack/blender/blender-5.3.1-windows-x64/blender.exe"
D="$(cd "$(dirname "$0")/.." && pwd -W)"
while [ $# -ge 5 ]; do
  out="$D/meshy/game/$1"; mkdir -p "$out"
  "$B" -b -P "$D/blender/meshy_to_game.py" -- "$D/meshy/raw/$1/$1.fbx" "$D/meshy/raw/$1/$1" "$out" "${2}_Meshy" $3 $4 $5 > "$out/bake.log" 2>&1
  echo "$(date +%H:%M:%S) $2 $(grep -E '^(TRIS|DONE)|Error' "$out/bake.log" | tr '\n' ' ')"; shift 5
done
