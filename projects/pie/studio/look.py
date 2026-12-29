"""Stills of a set, no recording.  look.py [build=kitchen.luau,cast.luau] <out name> MOOD:x,y,z>tx,ty,tz@fov[r roll] ...     (room axes of reel.py; tall 9:16 crop; a leading 'w' keeps the wide picture)
.venv\\Scripts\\python.exe projects/pie/studio/look.py build=kitchen.luau test DAY:7.4,.2,3.2>-2.7,0,3.2@36"""
import sys, time, subprocess, re, io; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/pie/studio"; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
a = sys.argv[1:]; s = find("pie"); s.timeout = 300; rd = lambda f: (D / f).read_text(encoding="utf8"); O = V / "out/pie/look"; O.mkdir(parents=True, exist_ok=True)
for n, f in dict(Mood="mood.luau", Faces="Faces.luau", Rig="Rig.luau", Look="stage.luau").items():
    if (D / f).exists(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
if a[0].startswith("build="):
    for f in a.pop(0)[6:].split(","): print(f, s.luau(rd(f))[:300])
name, P = a[0], []; last = None
for i, q in enumerate(a[1:]):
    wide = q[0] == "w"; q = q[wide:]; mood, r = q.split(":"); act = None
    if "=" in r: act, r = r.split("=")
    m = re.match(r"(.+)>(.+)@([\d.]+)(?:r(-?[\d.]+))?", r); p, t = [[float(v) for v in g.split(",")] for g in m.group(1, 2)]
    if act: s.luau(f'require(game.ServerStorage.Look:Clone()).pose("{act}") return 1')
    s.luau(f'require(game.ServerStorage.Mood:Clone()).set("{mood}") local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView={m[3]} local at=require(game.ServerStorage.Mood:Clone()).SETS["{mood}"].at or Vector3.zero local cf=CFrame.new(at)*CFrame.lookAt(Vector3.new({p[0]},{p[2]},{-p[1]}),Vector3.new({t[0]},{t[2]},{-t[1]}))*CFrame.Angles(0,0,math.rad({m[4] or 0})) c.CFrame=cf c.Focus=cf*CFrame.new(0,0,-8) return 1')
    time.sleep(1.6 if mood != last or i == 0 else .7); last = mood; b = s.capture(); f = O / f"{name}_{i}{'w' if wide else ''}.png"; f.write_bytes(b); P.append((f, wide))
s.close(); h = 720; k = len(P); fl = "".join(f"[{i}]" + ("" if w else "crop=trunc(ih*9/32)*2:ih,") + f"scale=-2:{h}:flags=lanczos[v{i}];" for i, (_, w) in enumerate(P)) + "".join(f"[v{i}]" for i in range(k)) + (f"hstack=inputs={k}" if k > 1 else "copy")
subprocess.run(["ffmpeg", "-v", "error", "-y", *[x for f, _ in P for x in ("-i", str(f))], "-filter_complex", fl, "-q:v", "3", str(O / f"{name}.jpg")], check=True); print(O / f"{name}.jpg")
