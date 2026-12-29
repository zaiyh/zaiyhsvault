"""Builds each case of number.luau in the three-words window and takes one 9:16 still of it -> out/three-words/number/<case>.png and sheet.jpg"""
import io, json, subprocess, sys, time
sys.path.insert(0, "scripts/roblox")
from PIL import Image
from studio_mcp import Studio
r = subprocess.run([sys.executable, "projects/three-words/studio/window.py"], capture_output=True, text=True)
if r.returncode: sys.exit("three-words window not open: " + r.stdout)
s = Studio(studio_id=r.stdout.split()[-1], timeout=90); src = open("projects/three-words/studio/number.luau", encoding="utf-8").read(); I = []
for _ in range(20):   # a new connection sees no windows for the first seconds
    if s.sid in s.text(s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})): break
    time.sleep(1)
assert "three-words" in s.luau("return game.Name"), "wrong window"
for k in sys.argv[1:] or ["street", "kitchen", "lake2", "lake0"]:
    print(s.luau(f'local SHOT = "{k}"\n' + src)); time.sleep(1.5)
    im = Image.open(io.BytesIO(s.capture())).convert("RGB"); w, h = im.size; q = int(h * 9 / 32) * 2; im = im.crop(((w - q) // 2, 0, (w - q) // 2 + q, h)); im.save(f"out/three-words/number/{k}.png"); I.append(im.resize((450, 800))); print(k, w, h)
s.close(); S = Image.new("RGB", (450 * len(I), 800)); [S.paste(x, (450 * i, 0)) for i, x in enumerate(I)]; S.save("out/three-words/number/sheet.jpg", quality=90)
