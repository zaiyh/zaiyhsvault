"""The middle frame of every shot, taken from the finished rough cut itself -> out/f-class/rc_watch.jpg, with length and sound level. usage: watch.py"""
import subprocess, sys; from pathlib import Path; V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "scripts"), str(V / "scripts/roblox")]
import cards as C, roughcut as R; from PIL import Image
v = str(V / "out/f-class/roughcut/f-class ROUGH CUT.mp4"); cs = C.cards((V / "projects/f-class/shots.md").read_text(encoding="utf-8")); t, M = 0, {}
for k, c in enumerate(cs): d = float(c["s"]); M[round((t + d / 2) * 30)] = k; t += d
p = subprocess.Popen([R.ffmpeg(), "-v", "error", "-i", v, "-vf", "scale=126:224", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); n = got = 0; S = Image.new("RGB", (16 * 126, 8 * 224)); z = 126 * 224 * 3
while len(b := p.stdout.read(z)) == z:
    if n in M: k = M[n]; S.paste(Image.frombytes("RGB", (126, 224), b), (k % 16 * 126, k // 16 * 224)); got += 1
    n += 1
S.save(V / "out/f-class/rc_watch.jpg", quality=88); print(got, "of", len(cs), "shots;", round(n / 30, 2), "s; cards", round(t, 2))
r = subprocess.run([R.ffmpeg(), "-hide_banner", "-i", v, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr; print([l.strip()[-34:] for l in r.splitlines() if "mean_vol" in l or "max_vol" in l])
