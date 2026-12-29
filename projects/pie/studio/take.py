"""Stills of acted shots, never clips (clips go through the vault recorder).   take.py <out name> shot:t shot:t ...   -> out/pie/look/<name>.jpg, 4 or more to a row"""
import sys, time, subprocess; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/pie/studio"; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
name, *q = sys.argv[1:]; s = find("pie"); s.timeout = 300; O = V / "out/pie/look"
MODS = dict(Mood="mood.luau", Faces="Faces.luau", Rig="Rig.luau", Look="stage.luau", Opening="opening.luau")
def put(n, t): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
if __name__ == "__main__":
    for n, f in MODS.items(): put(n, (D / f).read_text(encoding="utf8"))
    s.luau("_G.O=require(game.ServerStorage.Opening:Clone()) return _G.O.build()"); P = []; last = None
    for i, x in enumerate(q):
        n, t = x.split(":"); s.luau(f'_G.O.pose("{n}",{t}) return 1'); time.sleep(1.3 if n != last else .35); last = n; f = O / f"tk{i}.png"; f.write_bytes(s.capture()); P.append(f)
    s.close(); k = len(P); c = min(k, 8); w, h = (400, 711) if k <= 8 else (300, 533)
    fl = "".join(f"[{i}]crop=trunc(ih*9/32)*2:ih,scale={w}:{h}:flags=lanczos[v{i}];" for i in range(k)) + "".join(f"[v{i}]" for i in range(k)) + (f"xstack=inputs={k}:fill=black:layout=" + "|".join(f"{i%c*w}_{i//c*h}" for i in range(k)) if k > 1 else "copy")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *[a for p in P for a in ("-i", str(p))], "-filter_complex", fl, "-q:v", "3", str(O / f"{name}.jpg")], check=True); print(O / f"{name}.jpg")
