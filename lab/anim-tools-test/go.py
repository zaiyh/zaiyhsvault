"""go.py push | pose <shot> <t> | sheet <out> shot:t ... | shots   (stage for the three-way animation test; clips are made by the vault recorder from Shots.lua here)"""
import sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[2]; H = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "projects/scaredy-cat/studio"), str(V / "library/mesh")]; from push import find
FR = "a = 90, b = 90, c = 90, d = 90, z = 90, k1 = 90, k2 = 90, k3 = 90, m1 = 90, m2 = 90, m3 = 90"
src = (V / "projects/scaredy-cat/studio/acting.luau").read_text(encoding="utf8").replace("--FRAMES--", FR) + "\nlocal S = {}\n" + (H / "cape.luau").read_text(encoding="utf8") + (H / "cam.luau").read_text(encoding="utf8") + "\nfunction O.pose(n, t) if cur ~= n then up = S[n]() cur = n end up(t) return n end\nreturn O\n"
s = find("scaredy-cat"); s.timeout = 25
def push(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("CapeTest") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="CapeTest" m.Source=[=====[{src}]=====] m.Parent=S _G.CT=require(m:Clone()) _G.CT.build() return 1')
c = sys.argv[1]
if c == "push": push(); print(s.luau('_G.CT.pose("a",1.35) return "a ok"'))
elif c == "pose": print(s.luau(f'if not _G.CT then _G.CT=require(game.ServerStorage.CapeTest:Clone()) _G.CT.build() end _G.CT.pose("{sys.argv[2]}",{sys.argv[3]}) return "ok"'))
elif c == "sheet":
    push(); from PIL import Image, ImageDraw; P = []; last = None
    for x in sys.argv[3:]:
        n, t = x.split(":"); s.luau(f'_G.CT.pose("{n}",{t}) return 1'); time.sleep(1.2 if n != last else .3); last = n; f = V / f"out/tools/tk{len(P)}.png"; f.write_bytes(s.capture()); P.append((x, f))
    w, h = 380, 676; k = 7; S = Image.new("RGB", (k * w, -(-len(P) // k) * h))
    for i, (x, f) in enumerate(P):
        im = Image.open(f).convert("RGB"); q = im.height * 9 // 16; im = im.crop(((im.width - q) // 2, 0, (im.width + q) // 2, im.height)).resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((8, 8), x, fill="white"); S.paste(im, (i % k * w, i // k * h))
    S.save(V / f"out/tools/{sys.argv[2]}.jpg", quality=88); print("saved")
s.close()
