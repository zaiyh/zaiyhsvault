"""Flicker scan of saved sets in F Class's own Studio, on a throwaway copy; changes nothing.   flicker.py HALL HOUSE ...   Fix what it lists in <place>_ref.luau."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find
src = (V / "scripts/roblox/zfight_scan.luau").read_text(encoding="utf8"); k = 'workspace:FindFirstChild("Wickham") or workspace'; assert src.count(k) == 1
s = find("f-class"); s.timeout = 25
SWEEP = 'local k=0 for _,d in {workspace,game.ServerStorage.Hidden} do for _,x in d:GetChildren() do if x.Name:sub(1,3)=="ZF_" then x:Destroy() k+=1 end end end return k'
print("copies left from an earlier run:", s.luau(SWEEP), flush=True)
for n in sys.argv[1:]:
    print("==", n, s.luau(f'local o=workspace:FindFirstChild("ZF_{n}") if o then o:Destroy() end local a="SET_{n}" local c=(workspace:FindFirstChild(a) or game.ServerStorage.Worlds:FindFirstChild(a)):Clone() c.Name="ZF_{n}" c.Parent=workspace return #c:GetDescendants()'))
    try: print(s.luau(src.replace(k, f'workspace:FindFirstChild("ZF_{n}") or error("no set")')), flush=True)
    finally:                                                                   # a stalled link must not leave the copy standing: its lamps light the next picture
        try: s.luau(SWEEP)
        except Exception: s = find("f-class"); s.timeout = 25; s.luau(SWEEP)
s.close()
