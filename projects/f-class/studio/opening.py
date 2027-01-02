"""The opening (s1 to s4) moving, in F Class's own Studio. opening.py strip [times...] -> out/f-class/opening_strip.jpg | opening.py film -> out/f-class-test/f-class opening test.mp4 (540x960, 24 a second, with the voice; no blending: two blended moments looked like ghosts). film 41-97 redoes only those frames."""
import sys, io, time, subprocess, numpy as np; from pathlib import Path; V = Path(__file__).resolve().parents[3]; D = Path(__file__).parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find; from PIL import Image
rd = lambda f: (D / f).read_text(encoding="utf8"); END = 5.43; s = None; src = rd("opening.luau")
head, rest = rd("place_views.luau").split("local VIEWS = {", 1); tail = rest.split('local v = VIEWS["@SET@"]["@VIEW@"]', 1)[1]
ROW = '''\nlocal v = { set = "HALL", eye = V(0, 3, -27), at = V(0, 6, -12), fov = 62, who = with({ { "Toby", 2.5, -13, 0, "sad", act = false }, { "Bram", -2, -12, 0, "smug", act = false } }, with(seats(-5.65, 90, { 2, 5.6, 9.2, 12.8, 16.4, 20 }, 1.3), seats(5.65, -90, { 2, 5.6, 9.2, 12.8, 16.4, 20 }, 1.3, 3))) }'''
def start():
    global s; s = find("f-class"); s.timeout = 30
def setup():
    s.luau((head + rd("rough_shots.luau") + ROW + tail.rsplit("return #o:GetChildren()", 1)[0] + ' o:SetAttribute("O", O) game.Lighting.ExposureCompensation = (W.EXP0 or game.Lighting.ExposureCompensation) + (TUNE.HALL or 0) v.nopool = true LOOK("HALL", v, o, O) return 1').replace("@SET@", "HALL")); s.luau(src.replace("@T@", "0")); time.sleep(4)
def shot(t):
    for k in range(4):
        try: s.luau(src.replace("@T@", f"{t:.4f}")); b = s.capture("opening"); break
        except Exception as e:
            print("again", t, str(e)[:300], flush=True)
            if k == 3 or "AssistantCommand" in str(e): raise
            try: s.close()
            except Exception: pass
            start()
    im = Image.open(io.BytesIO(b)).convert("RGB"); w = round(im.height * 9 / 16); x = (im.width - w) // 2; return im.crop((x, 0, x + w, im.height))
start(); t0 = time.time(); setup()
try:
    if sys.argv[1] == "strip":
        T = [float(x) for x in sys.argv[2:]] or [0, .15, .9, 1.5, 1.85, 2.1, 2.9, 3.3, 3.9, 4.25, 4.7, 5.3]; L = [shot(t) for t in T]; c = 6; w, h = 306, 544; S = Image.new("RGB", (w * c, h * -(-len(L) // c))); [S.paste(a.resize((w, h)), (i % c * w, i // c * h)) for i, a in enumerate(L)]; S.save(V / "out/f-class/opening_strip.jpg", quality=90)
    else:
        F = V / "out/f-class/opening_frames"; F.mkdir(exist_ok=True); a, b = map(int, sys.argv[2].split("-")) if len(sys.argv) > 2 else (0, 10 ** 6); [f.unlink() for f in F.glob("*.png") if len(sys.argv) < 3]; T = V / "out/f-class-test"; T.mkdir(exist_ok=True)
        for i in range(round(END * 24)):
            t = i / 24
            if not a <= i <= b: continue
            shot(t).resize((540, 960), Image.LANCZOS).save(F / f"{i:03d}.png")
            if i % 20 == 0: print(i, round(time.time() - t0), "s", flush=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", str(F / "%03d.png"), "-i", str(V / "out/f-class/roughcut/f-class ROUGH CUT.mp4"), "-map", "0:v", "-map", "1:a", "-t", str(END), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", str(T / "f-class opening test.mp4")], check=True)
finally: s.close()
print("done", round(time.time() - t0), "s")
