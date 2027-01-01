"""Flicker scan of saved sets in F Class's own Studio, on a throwaway copy; changes nothing.   flicker.py HALL HOUSE ...   Fix what it lists in <place>_ref.luau."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find
src = (V / "scripts/roblox/zfight_scan.luau").read_text(encoding="utf8"); k = 'workspace:FindFirstChild("Wickham") or workspace'; assert src.count(k) == 1
s = find("f-class"); s.timeout = 55
for n in sys.argv[1:]:
    print("==", n, s.luau(f'local o=workspace:FindFirstChild("ZF_{n}") if o then o:Destroy() end local a="SET_{n}" local c=(workspace:FindFirstChild(a) or game.ServerStorage.Worlds:FindFirstChild(a)):Clone() c.Name="ZF_{n}" c.Parent=workspace return #c:GetDescendants()'))
    try: print(s.luau(src.replace(k, f'workspace:FindFirstChild("ZF_{n}") or error("no set")')))
    finally: s.luau(f'local o=workspace:FindFirstChild("ZF_{n}") if o then o:Destroy() end return 1')
s.close()
