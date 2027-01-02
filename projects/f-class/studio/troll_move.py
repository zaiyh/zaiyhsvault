"""The troll's movement test, filmed frame by frame in F Class's own Studio. troll_move.py strip | film   -> out/f-class/troll_move.jpg (12 frames) or .mp4 (24 a second, fast frames averaged from 3 moments = blur)"""
import sys, io, time, subprocess, numpy as np; from pathlib import Path; V = Path(__file__).resolve().parents[3]; D = Path(__file__).parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find; from PIL import Image
s = None; src = (D / "troll_move.luau").read_text(encoding="utf8"); view = (D / "place_views.luau").read_text(encoding="utf8").replace("@SET@", "DUNGEON").replace("@VIEW@", "giant"); mod = (D / "Troll.luau").read_text(encoding="utf8")
def start():
    global s; s = find("f-class"); s.timeout = 20
def setup():
    s.luau(f'local S=game.ServerStorage local o=S:FindFirstChild("Troll") if o then o:Destroy() end o=Instance.new("ModuleScript") o.Name="Troll" o.Source=[====[{mod}]====] o.Parent=S o=workspace:FindFirstChild("TROLLRIG") if o then o:Destroy() end return 1'); s.luau(view); s.luau(src.replace("@T@", "0")); time.sleep(3)
def shot(t):
    for k in range(4):
        try: s.luau(src.replace("@T@", f"{t:.4f}")); b = s.capture("trollmove"); break
        except Exception as e:
            print("again", t, str(e)[:150], flush=True)
            if k == 3 or "AssistantCommand" in str(e): raise
            try: s.close()
            except Exception: pass
            start()
    im = Image.open(io.BytesIO(b)).convert("RGB"); w = round(im.height * 9 / 16); x = (im.width - w) // 2; return im.crop((x, 0, x + w, im.height))
start(); setup(); t0 = time.time(); O = V / "out/f-class"
try:
    if sys.argv[1] == "strip":
        L = [shot(t) for t in (0, .4, .8, .92, .99, 1.05, 1.15, 1.8, 2.4, 2.84, 2.95, 3.05)]; h = 560; w = round(h * 9 / 16); S = Image.new("RGB", (w * 6, h * 2)); [S.paste(a.resize((w, h)), (i % 6 * w, i // 6 * h)) for i, a in enumerate(L)]; S.save(O / "troll_move.jpg", quality=90)
    else:
        F = O / "troll_frames"; F.mkdir(exist_ok=True); [f.unlink() for f in F.glob("*.png")]
        for i in range(86):
            t = i / 24; fast = .8 < t < 1.16 or 2.86 < t < 3.06; L = [np.asarray(shot(t + d).resize((720, 1280), Image.LANCZOS), np.float32) for d in ((0, .009, .018) if fast else (0,))]; Image.fromarray(np.mean(L, 0).round().astype(np.uint8)).save(F / f"{i:03d}.png")
            if i % 20 == 0: print(i, round(time.time() - t0), "s", flush=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", str(F / "%03d.png"), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", str(O / "troll_move.mp4")], check=True)
finally: s.luau('local o=workspace:FindFirstChild("TROLLRIG") if o then o:Destroy() end return 1'); s.close()
print("done", round(time.time() - t0), "s")
