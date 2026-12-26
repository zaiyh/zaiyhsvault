"""Builds Class Photo's dressed sets: kit.luau + classroom.luau / hallway.luau.  build_sets.py [classroom] [hallway]  (REC_STUDIO = its Studio)"""
import os, sys
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
D = "projects/class-photo/studio/"; rd = lambda n: open(D + n + ".luau", encoding="utf-8").read(); s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=100)
try:
    for n in sys.argv[1:] or ["classroom", "hallway"]: print(s.luau(rd("kit") + rd(n)))
    # the plain blocks are done with: they are rebuilt any time from blockout.luau
    print(s.luau("for _, n in {'LAYOUT_CLASSROOM','LAYOUT_HALLWAY'} do local m = workspace:FindFirstChild(n); if m then m:Destroy() end end return 'layout blocks removed'"))
    z = open('scripts/roblox/zfight_scan.luau', encoding='utf-8-sig').read(); assert 'local FIX = false' in z   # no two faces in one plane: they flicker when the lens moves
    for _ in range(3): print(s.luau(z.replace('local FIX = false', 'local FIX = true')).split('\n')[0][:150])
finally: s.close()
