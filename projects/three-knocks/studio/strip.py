"""Frames of a shot in a row, old and new, beside the reference, to judge movement (movement.md).
  strip.py s5 [--n 8] [--frames 0,3,6] [--old] [--ref old:131.07:1] [--box x0,y0,x1,y1]   -> out/three-knocks/motion/s5_new.jpg, s5_old.jpg, s5_sheet.jpg
--old also takes the older version (rough1 or rough5). --ref puts reference frames (out/three-knocks/motion/strips.py names) on top. --box crops, in shares of the frame. Studio: three-knocks only. About 1 s a picture."""
import argparse, hashlib, io, json, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image, ImageDraw; from push import find; from scenes import MODS, SCENES, LEN, OF, rd, src
import re
P = argparse.ArgumentParser(); P.add_argument("shot"); P.add_argument("--n", type=int, default=8); P.add_argument("--frames"); P.add_argument("--old", action="store_true"); P.add_argument("--ref", default=""); P.add_argument("--box", default="0,0,1,1"); P.add_argument("--feet", action="store_true"); P.add_argument("--w", type=int, default=240); a = P.parse_args()
O = V / "out/three-knocks/motion"; O.mkdir(parents=True, exist_ok=True); k = a.shot; N = LEN[k]; F = [int(x) for x in a.frames.split(",")] if a.frames else [round(i * (N - 1) / (a.n - 1)) for i in range(a.n)]
oldm = [m for m, f in SCENES.items() if m != OF[k] and re.search(r"^function S\." + k + r"\(", rd(f), re.M)]; s = find("three-knocks"); s.timeout = 60
put = lambda n, t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
UP = O / "sent.json"; sent = json.loads(UP.read_text()) if UP.exists() else {}      # a module goes up only when it changed or Studio lost it
there = s.luau('local o="" for _,m in game.ServerStorage:GetChildren() do if m:IsA("ModuleScript") then o=o..m.Name.."="..#m.Source.."," end end return o')
for n in MODS:
    if n not in SCENES or n in (OF[k], *oldm):
        t = src(n); h = hashlib.sha1(t.encode()).hexdigest()
        if sent.get(n) != h or f"{n}={len(t.encode())}," not in there: put(n, t); sent[n] = h
UP.write_text(json.dumps(sent))
HOLD = '''local c=workspace.CurrentCamera c.FieldOfView=math.deg(2*math.atan(math.tan(math.rad(c.FieldOfView/2))*9/16)) local f=c.CFrame*CFrame.Angles(0,0,math.rad(90)) local v=c.FieldOfView if _G.HOLD then _G.HOLD:Disconnect() end _G.HOLD=game:GetService("RunService").RenderStepped:Connect(function() c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=v c.CFrame=f c.Focus=f*CFrame.new(0,0,-8) pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = false end) end end) end) return 1'''
FEET = '''local L,O={},{} for f=0,LAST do _G.M.pose("KEY",f/30) for _,r in workspace.Actors:GetChildren() do for _,n in {"Left Leg","Right Leg"} do local l=r:FindFirstChild(n) if l then local k=r.Name.." "..n:sub(1,1) local lo=1e9 for _,x in {-1,1} do for _,z in {-1,1} do local w=(l.CFrame*CFrame.new(l.Size.X/2*x,-l.Size.Y/2,l.Size.Z/2*z)).Position if w.Y<lo then lo=w.Y end end end local c=(l.CFrame*CFrame.new(0,-l.Size.Y/2,0)).Position L[k]=L[k] or {} table.insert(L[k],{lo,c.X,c.Z}) end end end end
for k,v in L do local fl=1e9 for _,a in v do fl=math.min(fl,a[1]) end local d,mx,at=0,0,0 for i=2,#v do if v[i][1]-fl<.12 and v[i-1][1]-fl<.12 then local e=math.sqrt((v[i][2]-v[i-1][2])^2+(v[i][3]-v[i-1][3])^2) d+=e if e>mx then mx=e at=i-1 end end end table.insert(O,string.format("%s slides %.2f, worst %.2f (frame %d)",k,d,mx,at)) end table.sort(O) return table.concat(O,"\\n")'''
B = [float(x) for x in a.box.split(",")]
def row(mod, tag):
    L = []
    s.luau(f'local src=game.ServerStorage["{mod}"]:Clone() _G.M=require(src) _G.M.build() _G.M.frames["{k}"]={N} return 1')
    for i in F:
        s.luau(f'_G.M.pose("{k}",{i}/30) ' + HOLD); time.sleep(.12); im = Image.open(io.BytesIO(s.capture())).convert("RGB"); w = im.height * 16 // 9
        im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height)).rotate(90, expand=True); im = im.crop((int(B[0] * im.width), int(B[1] * im.height), int(B[2] * im.width), int(B[3] * im.height))); im = im.resize((a.w, round(a.w * im.height / im.width)), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 2), f"{tag} {i} {i / 30:.2f}", fill=(255, 255, 0), font_size=17, stroke_width=2, stroke_fill=(0, 0, 0)); L.append(im)
    R = Image.new("RGB", (a.w * len(L), L[0].height)); [R.paste(im, (j * a.w, 0)) for j, im in enumerate(L)]; R.save(O / f"{k}_{tag}.jpg", quality=90); return R
KEY = O / f"{k}_old.txt"; want = f"{F} {a.box} {a.w}"                       # the old shot never changes: taken once per choice of frames
def before():
    if KEY.exists() and KEY.read_text() == want: return Image.open(O / f"{k}_old.jpg")
    R = row(oldm[-1], "old"); KEY.write_text(want); return R
try:
    rows = ([before()] if a.old else []) + [row(OF[k], "new")]
    if a.feet: print(s.luau(FEET.replace("KEY", k).replace("LAST", str(N - 1))))
finally: s.luau('if _G.HOLD then _G.HOLD:Disconnect() end pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = true end) end end) return 1'); s.close()
if a.ref:
    import cv2; n, t0, st = a.ref.split(":"); L = []; v = cv2.VideoCapture(str(V / "reference videos/old-souls.mp4")) if n == "old" else None
    for j in range(len(F)):
        q = round(float(t0) * 30) + j * int(st)
        if v: v.set(1, q); im = Image.fromarray(v.read()[1][:, :, ::-1])
        else: im = Image.open(V / f"out/ref/deep_{n}/os_30/{q:05d}.jpg")
        im = im.resize((a.w, a.w * 16 // 9)); ImageDraw.Draw(im).text((4, 2), f"Old Souls {q / 30:.2f}", fill=(255, 255, 0), font_size=17, stroke_width=2, stroke_fill=(0, 0, 0)); L.append(im)
    R = Image.new("RGB", (a.w * len(L), L[0].height)); [R.paste(im, (j * a.w, 0)) for j, im in enumerate(L)]; rows.insert(0, R)
S = Image.new("RGB", (max(r.width for r in rows), sum(r.height for r in rows))); y = 0
for r in rows: S.paste(r, (0, y)); y += r.height
S.save(O / f"{k}_sheet.jpg", quality=88); print(O / f"{k}_sheet.jpg", S.size, F)
