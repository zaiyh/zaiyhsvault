#!/bin/bash
# rebake_sharp.py for each monster named, one after another. bash blender/rebake_list.sh shockfin vialwidow ...
B="C:/Users/isaia/Downloads/roblox short soundtrack/blender/blender-5.3.1-windows-x64/blender.exe"; D="$(cd "$(dirname "$0")/.." && pwd -W)"
for n in "$@"; do mkdir -p "$D/meshy/sharp/$n"; "$B" -b -P "$D/blender/rebake_sharp.py" -- $n > "$D/meshy/sharp/$n/log.txt" 2>&1; echo "$(date +%H:%M:%S) $n $(grep -E '^(FIT|DONE|NOFIT)|Error|rror:' "$D/meshy/sharp/$n/log.txt" | tr '\n' ' ')"; done
