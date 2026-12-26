"""How far each hand stops from what it is meant to hold, per shot (start, middle, end): reach_check.py [s24 s25 ...]
`reach` only aims an arm; a body that stands too far away leaves the hand in the air. gap > 0.35 studs = hand not there; < -0.6 = arm far through it."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from frames import mod, keep, back
from studio_mcp import Studio
src = open(os.path.join(here, "AllShots.lua"), encoding="utf-8").read(); C = [float(x) for x in re.search(r"CUTS = 30, \{ (.*?) \}", src).group(1).split(",")]
a = "  m.C0 = m.C0:Lerp(c0, k); m.Transform = CFrame.identity\nend"; assert src.count(a) == 1
src = src.replace(a, "  m.C0 = m.C0:Lerp(c0, k); m.Transform = CFrame.identity\n  if k > 0.9 then _G.RL = _G.RL or {}; _G.RL[r.Name .. ' ' .. side] = (target - W).Magnitude - 1.5 * s end\nend")
tmp = os.path.join(here, "..", "..", "..", "out", "memory-shop", "reach_tmp.lua"); open(tmp, "w", encoding="utf-8", newline="\n").write(src)
want = [int(x[1:]) for x in sys.argv[1:]] or list(range(6, 64)); s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=90); kept = False; bad = 0
try:
    s.luau('for _, n in {"MSReach","MSMoods"} do local o = game.ServerStorage:FindFirstChild(n); if o then o:Destroy() end end; return 1')
    mod(s, "MSMoods", os.path.join(here, "MSMoods.lua")); mod(s, "MSReach", tmp); s.luau(keep); kept = True
    for k in want:
        out = {}
        for u in (0.05, 0.5, 0.95):
            f = int((C[k - 1] + (C[k] - C[k - 1]) * u) * 30 + 0.5)
            r = s.luau(f"_G.RL = {{}}; local ok, e = pcall(function() return require(game.ServerStorage.MSReach).frame({f}) end); local o = {{}}; for n, v in _G.RL do o[#o+1] = n .. '=' .. string.format('%.2f', v) end; return ok and table.concat(o, ';') or 'ERR ' .. tostring(e)")
            if "ERR" in r: print(f"s{k}", r[:200]); break
            for n, v in re.findall(r"([\w ]+)=(-?\d+\.\d+)", r): out.setdefault(n, []).append(float(v))
        miss = {n: v for n, v in out.items() if max(v) > 0.35 or min(v) < -0.6}
        if miss: bad += 1; print(f"s{k:<3}", "  ".join(f"{n} {'/'.join(f'{x:+.1f}' for x in v)}" for n, v in sorted(miss.items())))
finally:
    try:
        if kept: s.luau("pcall(function() require(game.ServerStorage.MSReach).finish() end); local o = game.ServerStorage:FindFirstChild('MSReach'); if o then o:Destroy() end; return 1"); s.luau(back)
    finally: s.close()
print("shots with a hand off its target:", bad, "of", len(want))
