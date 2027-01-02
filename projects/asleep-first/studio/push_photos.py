"""The framed photos on the bedroom wall: pictures of our own cast (cast_look.py por_<name>), cut out, put on a coloured studio backdrop, as live pictures ServerStorage.PropKit.PHOTOS.p00..p15. They live only while Studio is open; push_kit.py calls this after a restart.
  .venv\\Scripts\\python.exe projects/asleep-first/studio/push_photos.py [--make: cut them again from out/asleep-first/look/por_*.jpg]"""
import base64, subprocess, sys; import numpy as np; from pathlib import Path; from PIL import Image, ImageFilter
D = Path(__file__).resolve().parent; V = D.parents[2]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; P = D / "photos"; SRC = V / "out/asleep-first/look"
# number: [(who, size, x, turn)], backdrop top, backdrop bottom. 4 = Grandma with Gus, 8 = Grandma alone (s20, s69)
L = [([("Mom", .95, 0, 0)], (126, 164, 176), (70, 98, 122)), ([("Grandma", 1.0, 0, 2)], (176, 132, 138), (104, 70, 92)), ([("Dad", .95, 0, -2)], (168, 150, 110), (100, 80, 66)), ([("Max", .9, -.2, -5), ("Gus", .95, .24, 5)], (120, 150, 190), (62, 78, 128)),
     ([("Grandma", .86, -.14, -3), ("Gus", .78, .3, 7)], (150, 168, 128), (78, 96, 84)), ([("Girl", 1.05, 0, 5)], (190, 150, 160), (120, 80, 110)), ([("Friend", 1.05, 0, -5)], (196, 168, 112), (128, 92, 70)), ([("Neighbor", .8, -.2, 0), ("Wife", .85, .22, 0)], (130, 150, 140), (70, 84, 92)),
     ([("Grandma", 1.05, 0, -3)], (150, 140, 180), (84, 72, 120)), ([("Kid1", 1.05, 0, 4)], (128, 168, 160), (66, 96, 104)), ([("Mom", .8, -.24, 3), ("Dad", .84, .22, -3)], (186, 148, 128), (112, 74, 74)), ([("Kid2", 1.05, 0, -6)], (184, 170, 130), (112, 92, 72)),
     ([("Janitor", 1.0, 0, 3)], (140, 146, 168), (76, 80, 112)), ([("Friend", .9, -.22, 6), ("Girl", .9, .22, -6)], (150, 176, 190), (80, 98, 130)), ([("Gus", 1.15, 0, -4)], (196, 160, 130), (124, 84, 80)), ([("Wife", 1.0, 0, -3)], (162, 142, 170), (92, 74, 110))]
def cut(n):
    im = Image.open(SRC / f"por_{n}.jpg").convert("RGB"); a = np.asarray(im).astype(float); h, w = a.shape[:2]; top = a[:12].mean((0, 1)); low = a[-12:].mean((0, 1)); u = np.linspace(0, 1, h)[:, None, None]
    near = np.abs(a - (top * (1 - u) + low * u)).sum(2) < 34; s = np.zeros_like(near); s[0], s[-1] = near[0], near[-1]; k = -1
    while k != s.sum(): k = s.sum(); g = s.copy(); g[1:] |= s[:-1]; g[:-1] |= s[1:]; g[:, 1:] |= s[:, :-1]; g[:, :-1] |= s[:, 1:]; s = g & near   # the backdrop, grown from the top and bottom edge
    m = Image.fromarray((~s * 255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); im.putalpha(m)
    ys, xs = np.where(np.asarray(m) > 128); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
def make(i, w=416, h=552):
    who, a, b = L[i]; y, x = np.mgrid[0:h, 0:w]; u = y / h; c = np.array(a) * (1 - u)[..., None] + np.array(b) * u[..., None]; c = c * (1.12 - .55 * (((x / w - .5) ** 2 + (y / h - .42) ** 2))[..., None]); im = Image.fromarray(c.clip(0, 255).astype("uint8"))
    for n, k, dx, r in who:
        f = cut(n)
        if n == "Grandma": q = np.asarray(f).astype(float); q[..., :3] *= 1 - np.clip((np.linspace(0, 1, f.height) - .54) / .05, 0, 1)[:, None, None] * np.array([.3, .46, .42]); f = Image.fromarray(q.astype("uint8"), "RGBA")   # her pale blouse outshone her face
        z = k * w * (1.12 if len(who) == 1 else .98) / min(f.width, 1.42 * f.height); f = f.resize((round(f.width * z), round(f.height * z)), Image.LANCZOS).rotate(r, Image.BICUBIC, expand=True); im.paste(f, (round(w * (.5 + dx) - f.width / 2), h - round(f.height * (.86 if len(who) == 1 else .96))), f)
    v = np.asarray(im).astype(float); g = v.mean(2, keepdims=True); v = (v * .86 + g * .14) * np.array([1.0, .965, .9]); im = Image.fromarray(v.clip(0, 255).astype("uint8")); P.mkdir(exist_ok=True); im.save(P / f"p{i:02d}.jpg", quality=90)
ZSTD = "const z=require('zlib');const c=[];process.stdin.on('data',d=>c.push(d));process.stdin.on('end',()=>process.stdout.write(z.zstdCompressSync(Buffer.concat(c),{params:{[z.constants.ZSTD_c_compressionLevel]:12}})))"
MAKE = '''local S, AS, ES = game.ServerStorage, game:GetService("AssetService"), game:GetService("EncodingService") local b = S._PushPho local L = b:GetChildren() table.sort(L, function(x, y) return x.Name < y.Name end) local t = {} for i, c in L do t[i] = c.Value end
local px = ES:DecompressBuffer(ES:Base64Decode(buffer.fromstring(table.concat(t))), Enum.CompressionAlgorithm.Zstd) b:Destroy() local z = Vector2.new(%(w)d, %(h)d) local im = AS:CreateEditableImage({ Size = z }) assert(im, "no memory for a photo") im:WritePixelsBuffer(Vector2.zero, z, px)
local F = S.PropKit:FindFirstChild("PHOTOS") if not F then F = Instance.new("Folder") F.Name = "PHOTOS" F.Parent = S.PropKit end local o = F:FindFirstChild("%(n)s") if o then o:Destroy() end
local l = Instance.new("ImageLabel") l.Name = "%(n)s" l.Size = UDim2.fromScale(1, 1) l.BackgroundTransparency = 1 l.BorderSizePixel = 0 l.ImageContent = Content.fromObject(im) l.Parent = F return "ok"'''
def push(s):
    for f in sorted(P.glob("p*.jpg")):
        im = Image.open(f).convert("RGBA"); im = im if f.stem in ("p01", "p08") else im.resize((208, 276), Image.LANCZOS)
        b = base64.b64encode(subprocess.run(["node", "-e", ZSTD], input=im.tobytes(), capture_output=True, check=True).stdout).decode()
        s.luau('local S=game.ServerStorage local b=S:FindFirstChild("_PushPho") if b then b:Destroy() end b=Instance.new("Folder") b.Name="_PushPho" b.Parent=S return 1')
        for j in range(0, len(b), 150000): s.luau(f'local v=Instance.new("StringValue") v.Name="{j // 150000:03d}" v.Value="{b[j:j + 150000]}" v.Parent=game.ServerStorage._PushPho return 1')
        r = s.luau(MAKE % dict(w=im.width, h=im.height, n=f.stem)); assert "ok" in r, r
    s.luau('_G.KITLIVE=_G.KITLIVE or {} _G.KITLIVE.PHOTOS=true return 1'); print("== PHOTOS", flush=True)
if __name__ == "__main__":
    if "--make" in sys.argv: [make(i) for i in range(len(L))]
    from push import find
    s = find("asleep-first"); s.timeout = 180
    try: push(s)
    finally: s.close()
