"""Before/after test for library/actions/Moves.lua. Steps: build  measure  look <seconds...>  record
  .venv\\Scripts\\python.exe library/actions/moves-test/run.py --place <placeId> build measure
Then, with no Studio needed: moves-test/video.py makes out/moves/old-top_new-bottom.mp4 and a half-speed copy.
Needs the scene-match place open (it borrows the drawn faces from ServerStorage.OldSoulsRoom). Writes to out/moves/. Never saves the place."""
import argparse, json, os, sys, time, shutil
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, "..", "..", "..")); sys.path.insert(0, os.path.join(ROOT, "scripts", "roblox"))
from studio_mcp import Studio
ap = argparse.ArgumentParser(); ap.add_argument("--place", type=int, required=True); ap.add_argument("--part", default="0:300"); ap.add_argument("steps", nargs="+"); a = ap.parse_args()
OUT = os.path.join(ROOT, "out", "moves"); os.makedirs(OUT, exist_ok=True); s = Studio(timeout=110)
for _ in range(20):
    m = [x for x in json.loads(s.text(s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})))["studios"] if x.get("placeId") == a.place]
    if m: s.sid = m[0]["id"]; break
    time.sleep(1)
else: raise SystemExit("place not open")
rd = lambda *p: open(os.path.join(ROOT, *p), encoding="utf-8").read()
def module(n, src): assert "]==]" not in src; s.luau(f'local S=game:GetService("ServerStorage") local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[==[{src}]==] m.Parent=S return 1')
def lua(v): return "{" + ",".join(map(lua, v)) + "}" if isinstance(v, list) else repr(v)
def load():
    g = rd("library", "actions", "gait.lua"); g = g[g.index("local GAIT"):]
    st = rd("library", "actions", "moves-test", "stage.luau").replace("local GAITFN = --[[GAIT]] nil", g + "\nlocal GAITFN = gait")
    d = json.loads(rd("assets", "mixamo", "r6", "breathing_idle.json"))
    module("MovesNew", rd("library", "actions", "Moves.lua")); module("MovesOldAct", rd("library", "actions", "R6Actions.lua")); module("MovesOldData", "return {breathing_idle={len=%s,k=%s}}" % (d["len"], lua(d["k"]))); module("MovesStage", st)
def T(c): return s.luau('local m=game:GetService("ServerStorage").MovesStage if not shared.mvt or shared.mvt.id~=m then shared.mvt={id=m,T=require(m:Clone())} end local T=shared.mvt.T ' + c)
def shot(t, p, rest):
    T(f'T.pose("",{t:.4f}) return 1'); time.sleep(rest)
    for _ in range(5):
        b = s.capture()
        if b and len(b) > 5000: open(p, "wb").write(b); return
        time.sleep(.4)
    raise SystemExit("empty picture: is the Studio window covered?")
load(); i = 0
while i < len(a.steps):
    x = a.steps[i]; i += 1
    if x == "build": print(T("return T.build()"))
    elif x == "off": print(T("return T.off()"))
    elif x == "measure": print(T("return T.measure()"))
    elif x == "look":
        k = 0
        while i < len(a.steps) and a.steps[i].replace(".", "").isdigit(): shot(float(a.steps[i]), os.path.join(OUT, f"look{k:02d}.jpg"), .2); i += 1; k += 1
        print("looked at", k)
    elif x == "record":
        d = os.path.join(OUT, "fr"); lo, hi = map(int, a.part.split(":"))
        if lo == 0: shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d, exist_ok=True); t0 = time.time()
        for n in range(lo, hi): shot(n / 30, os.path.join(d, f"{n:04d}.jpg"), .25 if n == lo else .05)
        print("frames", hi - lo, "in", round(time.time() - t0), "s")
s.close()
