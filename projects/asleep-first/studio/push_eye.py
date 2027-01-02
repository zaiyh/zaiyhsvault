"""The painted eye of s7 (eye_paint.py) into our Studio: one live picture per video frame, ServerStorage.PropKit.EYE.f00..f28. They live only while Studio is open; push_kit.py calls this after a restart.
  .venv\\Scripts\\python.exe projects/asleep-first/studio/push_eye.py"""
import base64, subprocess, sys; from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
D = Path(__file__).resolve().parent; V = D.parents[2]; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
import eye_paint as E
ZSTD = "const z=require('zlib');const c=[];process.stdin.on('data',d=>c.push(d));process.stdin.on('end',()=>process.stdout.write(z.zstdCompressSync(Buffer.concat(c),{params:{[z.constants.ZSTD_c_compressionLevel]:12}})))"
def pack(f): return base64.b64encode(subprocess.run(["node", "-e", ZSTD], input=E.paint(f).tobytes(), capture_output=True, check=True).stdout).decode()
MAKE = '''local S, AS, ES = game.ServerStorage, game:GetService("AssetService"), game:GetService("EncodingService") local b = S._PushEye local L = b:GetChildren() table.sort(L, function(x, y) return x.Name < y.Name end) local t = {} for i, c in L do t[i] = c.Value end
local px = ES:DecompressBuffer(ES:Base64Decode(buffer.fromstring(table.concat(t))), Enum.CompressionAlgorithm.Zstd) b:Destroy() assert(buffer.len(px) == %(w)d * %(w)d * 4) local z = Vector2.new(%(w)d, %(w)d) local im = AS:CreateEditableImage({ Size = z }) assert(im, "no memory for the eye") im:WritePixelsBuffer(Vector2.zero, z, px)
local F = S.PropKit:FindFirstChild("EYE") if not F then F = Instance.new("Folder") F.Name = "EYE" F.Parent = S.PropKit end local o = F:FindFirstChild("%(n)s") if o then o:Destroy() end
local l = Instance.new("ImageLabel") l.Name = "%(n)s" l.BackgroundTransparency = 1 l.BorderSizePixel = 0 l.ImageContent = Content.fromObject(im) l.Parent = F return "ok"'''
def push(s):
    with ProcessPoolExecutor(8) as P:
        for f, b in enumerate(P.map(pack, range(E.N))):
            s.luau('local S=game.ServerStorage local b=S:FindFirstChild("_PushEye") if b then b:Destroy() end b=Instance.new("Folder") b.Name="_PushEye" b.Parent=S return 1')
            for j in range(0, len(b), 150000): s.luau(f'local v=Instance.new("StringValue") v.Name="{j // 150000:03d}" v.Value="{b[j:j + 150000]}" v.Parent=game.ServerStorage._PushEye return 1')
            r = s.luau(MAKE % dict(w=E.SIZE, n=f"f{f:02d}")); assert "ok" in r, r
    s.luau('_G.KITLIVE=_G.KITLIVE or {} _G.KITLIVE.EYE=true return 1'); print("== EYE", E.N, "pictures", flush=True)
if __name__ == "__main__":
    from push import find
    s = find("asleep-first"); s.timeout = 180
    try: push(s)
    finally: s.close()
