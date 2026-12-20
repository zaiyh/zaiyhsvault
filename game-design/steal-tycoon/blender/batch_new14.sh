#!/bin/bash
# 14 new monsters: Meshy raw -> game model (idle) -> walk loop. Usage: bash blender/batch_new14.sh  (from steal-tycoon/)
B="C:/Users/isaia/Downloads/roblox short soundtrack/blender/blender-5.3.1-windows-x64/blender.exe"
D="$(cd "$(dirname "$0")/.." && pwd -W)"
# low Cap tris idle walk
while read low Cap tris idle walk; do
  out="$D/meshy/game/$low"; mkdir -p "$out"
  echo "== $Cap $(date +%H:%M:%S)"
  "$B" -b -P "$D/blender/meshy_to_game.py" -- "$D/meshy/raw/$low/$low.fbx" "$D/meshy/raw/$low/$low" "$out" "${Cap}_Meshy" $tris 0 $idle > "$out/bake.log" 2>&1 || echo "BAKE FAIL $Cap"
  "$B" -b -P "$D/blender/walk_anims.py" -- "$out/${Cap}_Meshy.fbx" "$out/${Cap}_Meshy_Walk.fbx" $walk "$out" > "$out/walk.log" 2>&1 || echo "WALK FAIL $Cap"
  ls "$out" | tr '\n' ' '; echo
done <<'L'
beakerbug Beakerbug 12000 bear crawl
sludgepup Sludgepup 12000 slime hop
boltmouse Boltmouse 12000 bear waddle
petriblob Petriblob 12000 slime hop
syringler Syringler 12000 bat fly
coilsnake Coilsnake 12000 slime glide
moldmunch Moldmunch 12000 bear waddle
gaugeowl Gaugeowl 12000 bat fly
vatgator Vatgator 12000 bear crawl
clonekin Clonekin 12000 slime waddle
magnetmaw Magnetmaw 12000 bear waddle
reactorrex ReactorRex 15000 bear waddle
hazbrute Hazbrute 15000 bear waddle
plasmaray Plasmaray 15000 bat glide
L
echo ALL DONE $(date +%H:%M:%S)
