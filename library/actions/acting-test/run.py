"""Six acting moments beside Old Souls (zaiyh 2026-12-30). Uses the open pie Studio; never touches the film's scene files, never saves the place.
  .venv\\Scripts\\python.exe library/actions/acting-test/run.py look 10 70 100      quick pictures of those frames -> out/anim-test/look.jpg
  .venv\\Scripts\\python.exe library/actions/acting-test/run.py record              all frames, full size -> out/anim-test/raw"""
import hashlib, io, os, runpy, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; H = Path(__file__).resolve().parent; OUT = V / "out/anim-test"; sys.path[:0] = [str(V / "projects/pie/studio"), str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from PIL import Image, ImageDraw; from push import find; from scenes import src
s = find("pie"); os.environ["STUDIO_ID"] = os.environ["REC_STUDIO"] = s.sid; s.timeout = 600
def put(n, t): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
box = s.luau('local r={} for _,n in {"stool","raffle_mug"} do local m=game.ServerStorage.PieKit[n]:Clone() m.WorldPivot=CFrame.new() local c,z=m:GetBoundingBox() for _,v in {z.X,z.Y,z.Z,c.Y} do table.insert(r,string.format("%.3f",v)) end m:Destroy() end return table.concat(r," ")')
q = [float(x) for x in box.split()]; print("stool x y z mid, mug x y z mid:", q)
acts = (H / "acts.luau").read_text(encoding="utf8"); t = src("Middle"); i = t.rindex("\nfunction O.build(")
size = f"O.stool = {{ r = {q[2] / 2:.3f}, h = {q[3] + q[1] / 2:.3f}, my = {q[5] / 2 - q[7]:.3f} }}\n"      # taken from the models, so nothing floats
SWAP = (H / "tryhair.py").read_text(encoding="utf8").split("SWAP = '''")[1].split("'''")[0]; print("hair:", s.luau(SWAP + 'local S=game.ServerStorage local m=S:FindFirstChild("ActBoy") if m then m:Destroy() end m=S.Outfits.Boy:Clone() m.Name="ActBoy" m.Parent=S local _,n=swap(m,79389107273839) return n'))
for n in ("Faces", "Rig", "World"): put(n, src(n))
put("Strong", (V / "library/faces/Strong.luau").read_text(encoding="utf8")); put("ActMoves", (V / "library/actions/Moves.lua").read_text(encoding="utf8")); put("ActShots", t[:i] + "\n" + size + acts + t[i:])
want = (H / "Shots.tpl").read_text(encoding="utf8") % hashlib.sha1((acts + t).encode()).hexdigest()[:12]; F = OUT / "Shots.lua"; OUT.mkdir(parents=True, exist_ok=True)
if not F.exists() or F.read_text(encoding="utf8") != want: F.write_text(want, encoding="utf8")
put("Shots", want); mode, *a = sys.argv[1:]
try:
    if mode == "look":
        s.luau("_G.AT=require(game.ServerStorage.Shots:Clone()) return 1"); L = []
        for f in map(int, a):
            s.luau(f"return _G.AT.frame({f},true)"); time.sleep(1.1 if not L else .5); s.capture(); im = Image.open(io.BytesIO(s.capture())).convert("RGB"); w, h = im.size; k = h * 9 / 16
            im = im.crop((int(w / 2 - k / 2), 0, int(w / 2 + k / 2), h)).resize((360, 640)); ImageDraw.Draw(im).text((8, 8), str(f), fill=(255, 255, 0)); L.append(im); print(f, s.luau("return _G.AT.say()"))
        n = min(6, len(L)); S = Image.new("RGB", (360 * n, 640 * -(-len(L) // n)))
        for j, im in enumerate(L): S.paste(im, (360 * (j % n), 640 * (j // n)))
        S.save(OUT / "look.jpg", quality=90); s.luau("_G.AT.finish() _G.AT=nil return 1"); s.close()
    else:
        shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda *x, **k: s; sys.argv = ["studio_vrec.py", str(F), str(OUT / "raw"), *a]
        try: runpy.run_path(str(V / "scripts/roblox/studio_vrec.py"), run_name="__main__")
        finally: shut()
except BaseException: s.close(); raise
