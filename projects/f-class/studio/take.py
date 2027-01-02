"""Stills of acted shots, never clips (clips go through the vault recorder).   take.py <out name> shot:t shot:t ...   -> out/f-class/look/<name>.jpg, 4 or more to a row"""
import sys, time, subprocess, queue; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/f-class/studio"; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
name, *q = sys.argv[1:]; s = find("f-class"); s.timeout = 45; O = V / "out/f-class/clip1"
from scenes import MODS, SCENES, src
def again(f):   # a lost reply once cost 5 minutes (2026-12-29): give up after 40 s, open a new connection, ask once more. Posing is safe to repeat
    global s
    try: return f()
    except (queue.Empty, RuntimeError) as e:
        if isinstance(e, RuntimeError) and "No Roblox Studio" not in str(e): raise
        print("no reply, reconnecting", flush=True); s.close(); time.sleep(2); s = find("f-class"); s.timeout = 15; return f()
def put(n, t): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
if __name__ == "__main__":
    for n in MODS: put(n, src(n))
    s.luau('for _,n in {"DraggerUI","KojoGizmos"} do local x=game:GetService("CoreGui"):FindFirstChild(n) if x then _G["H"..n]=x x.Parent=nil end end return 1')   # the mouse-over box, see sync.py
    s.luau("_G.P={} for i,n in {" + ",".join(f"'{n}'" for n in SCENES) + "} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1"); P = []; last = None; T0 = time.time()
    for i, x in enumerate(q):
        n, t = x.split(":"); again(lambda: s.luau(f'_G.P["{n}"].pose("{n}",{t}) return 1')); time.sleep(1.3 if n != last else .35); last = n; f = O / f"tk{i}.png"; f.write_bytes(again(lambda: s.capture())); P.append(f); print(f"  [{time.time()-T0:.1f}s] {x}", flush=True)
    s.luau('for _,n in {"DraggerUI","KojoGizmos"} do local x=_G["H"..n] if x then x.Parent=game:GetService("CoreGui") _G["H"..n]=nil end end return 1'); s.close(); from PIL import Image; k = len(P); c = min(k, 8); w, h = (400, 711) if k <= 8 else (300, 533); S = Image.new("RGB", (c * w, -(-k // c) * h))
    for i, p in enumerate(P): im = Image.open(p).convert("RGB"); n = im.height * 9 // 16; S.paste(im.crop(((im.width - n) // 2, 0, (im.width + n) // 2, im.height)).resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
    S.save(O / f"{name}.jpg", quality=90); print(O / f"{name}.jpg")
