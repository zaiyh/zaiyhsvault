"""Thumbnail stills for Memory Shop: thumbs.py <peek|full> [A B]. Stages its own pictures on top of AllShots.lua (which it never
changes) in a separate module, so the video's shots stay as they are. Needs REC_STUDIO. Writes out/memory-shop/thumb/<name>.jpg."""
import io, json, os, sys, time
import numpy as np, cv2
sys.path.insert(0, 'scripts/roblox')
from studio_mcp import Studio
from PIL import Image
mode, names = sys.argv[1], sys.argv[2:] or ["A", "B"]
src = open('projects/memory-shop/studio/AllShots.lua', encoding='utf-8').read()
stage = open('projects/memory-shop/studio/thumbs.lua', encoding='utf-8').read()
i = src.rindex('return M'); src = src[:i] + stage + '\nreturn M\n'
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=90)
q = "game:GetService('ServerStorage')"
try:
    s.luau(f"local o = {q}:FindFirstChild('MSThumb'); if o then o:Destroy() end; local m = Instance.new('ModuleScript'); m.Name = 'MSThumb'; m.Source = [====[{src}]====]; m.Parent = {q}; pcall(function() game:GetService('Selection'):Set({{}}) end); return 1")
    s.capture()
    W, H = Image.open(io.BytesIO(s.capture())).size; print("viewport", W, H)
    for n in names:
        print(n, s.luau(f"return require({q}.MSThumb).thumb('{n}')")); time.sleep(1.2 if n != names[0] else 3)
        s.luau(f"return require({q}.MSThumb).thumb('{n}')"); time.sleep(0.8)
        if mode == "peek":
            im = Image.open(io.BytesIO(s.capture())).convert("RGB").rotate(90, expand=True); im.save(f"out/memory-shop/thumb/{n}_peek.jpg", quality=90)
        else:
            import studio_rec as R
            vf = float(s.luau(f"return require({q}.MSThumb).tile(0, 50)")); pitches, tfov, mx, my = R.tile_plan(vf, W, H); tl = []
            for p in pitches:
                s.luau(f"return require({q}.MSThumb).tile({p:.5f}, {tfov:.5f})"); time.sleep(0.4); s.capture()
                tl.append(cv2.imdecode(np.frombuffer(s.capture(), np.uint8), cv2.IMREAD_COLOR))
            o = cv2.remap(np.hstack(tl), mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
            cv2.imwrite(f"out/memory-shop/thumb/{n}_raw.png", cv2.resize(o, (1080, 1920), interpolation=cv2.INTER_AREA)); print("tiles", len(tl))
finally:
    try: print(s.luau(f"local m = {q}:FindFirstChild('MSThumb'); if m then pcall(function() require(m).finish() end); m:Destroy() end; return 'put back'"))
    finally: s.close()
