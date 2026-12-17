#!/bin/bash
# builds the given stops one after another; one summary block per map in stops/all.log
cd "$(dirname "$0")"; PY="/c/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/.venv/Scripts/python.exe"
for m in "$@"; do
  if [ -f "stops/spec/$m.json" ]; then "$PY" build_stop.py "$m" > "stops/$m.log" 2>&1; else (cd stops && "$PY" "$m.py" > "$m.log" 2>&1); fi
  { echo "== $m $(date +%H:%M)"; grep -v "^ - seed\|^ - bottle\|^saved" "stops/$m.log" | cut -c1-220 | tail -6; } >> stops/all.log
done
echo DONE >> stops/all.log
