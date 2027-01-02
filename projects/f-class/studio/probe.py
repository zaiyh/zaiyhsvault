"""video_check's two picture numbers on a few frames, before a full recording.   probe.py <name> s3:8-32 s10:0-28 ...   (frames inside the shot, 30 a second)
Prints for each frame: jump from the frame before (limit 25) and % burnt white (limit 8). Sheet: out/f-class/clip1/probe/<name>.jpg. A test only: the recording is what counts."""
import sys, time; import numpy as np; from PIL import Image, ImageDraw
a, sys.argv = sys.argv, ["take.py", "x"]; import take; from take import *; import io; out = O / "probe"; out.mkdir(exist_ok=True)
for n in MODS: put(n, src(n))
s.luau('for _,n in {"DraggerUI","KojoGizmos"} do local x=game:GetService("CoreGui"):FindFirstChild(n) if x then _G["H"..n]=x x.Parent=nil end end return 1')
s.luau("_G.P={} for i,n in {" + ",".join(f"'{n}'" for n in SCENES) + "} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1"); T = []
for x in a[2:]:
    n, r = x.split(":"); i, j = map(int, r.split("-")); last = None; row = []
    for k in range(i, j + 1):
        again(lambda: s.luau(f'_G.P["{n}"].pose("{n}",{k / 30:.5f}) return 1')); time.sleep(1.3 if k == i else .22); im = Image.open(io.BytesIO(again(lambda: s.capture()))).convert("RGB"); w = im.height * 9 // 16; im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height))
        g = np.asarray(im.convert("L").resize((90, 160)), np.float32); wh = (np.asarray(im.resize((135, 240))).min(2) >= 235).mean() * 100; d = 0 if last is None else float(np.abs(g - last).mean()); last = g; row.append(f"{k}:{d:.0f}/{wh:.0f}" + ("!" if d > 25 or wh > 8 else "")); t = im.resize((200, 356)); ImageDraw.Draw(t).text((4, 4), f"{n} {k}  {d:.0f}", fill=(255, 60, 60)); T.append(t)
    print(n, " ".join(row), flush=True)
s.luau('for _,n in {"DraggerUI","KojoGizmos"} do local x=_G["H"..n] if x then x.Parent=game:GetService("CoreGui") _G["H"..n]=nil end end return 1'); s.close()
S = Image.new("RGB", (12 * 200, -(-len(T) // 12) * 356)); [S.paste(t, (i % 12 * 200, i // 12 * 356)) for i, t in enumerate(T)]; S.save(out / f"{a[1]}.jpg", quality=88)
