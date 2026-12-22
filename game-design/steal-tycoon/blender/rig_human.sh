#!/bin/bash
# Meshy auto-rig (5 credits each) for human-shaped monsters, from the sharp model. bash blender/rig_human.sh shockfin:Shockfin ...
B="C:/Users/isaia/Downloads/roblox short soundtrack/blender/blender-5.3.1-windows-x64/blender.exe"; D="$(cd "$(dirname "$0")/.." && pwd -W)"
for p in "$@"; do n=${p%%:*}; C=${p##*:}; until grep -q "^DONE" "$D/meshy/sharp/$n/log.txt" 2>/dev/null; do sleep 2; done; sleep 2
"$B" -b -P "$D/blender/game_to_glb.py" -- "$D/meshy/sharp/$n/${C}_Meshy.fbx" "$D/meshy/sharp/$n/${C}_Meshy_color.png" "$D/meshy/rigin/$n.glb" > "$D/meshy/rigin/$n.log" 2>&1
"$D/../../.venv/Scripts/python.exe" "$D/meshy/meshy_rig.py" "$D/meshy/rigin/$n.glb" $n 1.8 >> "$D/meshy/rigin/$n.log" 2>&1
cp "$D/meshy/rigged/$n/walking.fbx" "$D/meshy/sharp/$n/${C}_Meshy_Walk.fbx" && echo "$(date +%H:%M:%S) $n rigged"; tail -2 "$D/meshy/rigin/$n.log"; done
