# every shot built and posed at its first, middle and last frame: prints only what breaks. poses.py [s27 s28 ...]
import sys,time; from pathlib import Path
V=Path('.').resolve(); D=V/"projects/asleep-first/studio"; sys.path[:0]=[str(D),str(V/"library/mesh"),str(V/"scripts/roblox")]
from push import find; from scenes import MODS,OF,LEN,src
s=find("asleep-first"); s.timeout=60; t0=time.time()
for n in MODS: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{src(n)}]=====] m.Parent=S return 1')
want=sys.argv[1:] or list(LEN); bad=0
for n in sorted({OF[q] for q in want}):
    L=[q for q in want if OF[q]==n]
    for k in range(0,len(L),6):
        r=s.luau('local m=require(game.ServerStorage["%s"]:Clone()) m.build() local o={} for _,q in {%s} do for _,f in {0,q[2]//2,q[2]-1} do local ok,e=pcall(m.pose,q[1],f/30) if not ok then table.insert(o,q[1].." f"..f.." "..tostring(e)) break end end end return table.concat(o,"\\n")'%(n,",".join('{"%s",%d}'%(q,LEN[q]) for q in L[k:k+6])))
        if r.strip(): bad+=1; print(r[:700],flush=True)
print("RESULT:", "FAIL" if bad else "PASS", len(want), "shots", round(time.time()-t0), "s"); s.close()
