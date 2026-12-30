"""Stills of acted shots, never clips (clips go through the vault recorder).   take.py <out name> shot:t shot:t ...   -> out/three-words/look/<name>.jpg, 4 or more to a row"""
import sys, time, subprocess, queue; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/three-words/studio"; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
name, *q = sys.argv[1:]; s = find("three-words"); s.timeout = 15; O = V / "out/three-words/look"
from scenes import MODS, SCENES, src
def again(f):   # a lost reply once cost 5 minutes (2026-12-29): give up after 40 s, open a new connection, ask once more. Posing is safe to repeat
    global s
    try: return f()
    except (queue.Empty, RuntimeError) as e:
        if isinstance(e, RuntimeError) and "No Roblox Studio" not in str(e): raise
        print("no reply, reconnecting", flush=True); s.close(); time.sleep(2); s = find("three-words"); s.timeout = 15; return f()
def put(n, t): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
if __name__ == "__main__":
    for n in MODS: put(n, src(n))
    s.luau("_G.P={} for i,n in {" + ",".join(f"'{n}'" for n in SCENES) + "} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1"); P = []; last = None; T0 = time.time()
    for i, x in enumerate(q):
        n, t = x.split(":"); again(lambda: s.luau(f'_G.P["{n}"].pose("{n}",{t}) return 1')); time.sleep(1.3 if n != last else .35); last = n; f = O / f"tk{i}.png"; f.write_bytes(again(lambda: s.capture())); P.append(f); print(f"  [{time.time()-T0:.1f}s] {x}", flush=True)
    s.close(); k = len(P); c = min(k, 8); w, h = (400, 711) if k <= 8 else (300, 533)
    fl = "".join(f"[{i}]crop=trunc(ih*9/32)*2:ih,scale={w}:{h}:flags=lanczos[v{i}];" for i in range(k)) + "".join(f"[v{i}]" for i in range(k)) + (f"xstack=inputs={k}:fill=black:layout=" + "|".join(f"{i%c*w}_{i//c*h}" for i in range(k)) if k > 1 else "copy")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *[a for p in P for a in ("-i", str(p))], "-filter_complex", fl, "-q:v", "3", str(O / f"{name}.jpg")], check=True); print(O / f"{name}.jpg")
