"""The run and walk beside Old Souls, as consecutive frames (stage 4 rule, 2026-12-23: a gait is laid beside an Old Souls
run of the same framing before any shot uses it).
Top rows: Old Souls (guards and Gus running in 158.0 s on, the walk away 57.3 s on), 0.1 s apart.
Bottom rows: ours from out/one-more-second/gait_test (gait_test.ps1: frames 0-11 run side, 24-35 walk side), 0.1 s apart.
usage: python projects/one-more-second/studio/run_compare.py -> out/one-more-second/run_compare.jpg"""
import os, subprocess
import imageio_ffmpeg
from PIL import Image, ImageDraw
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
FF = imageio_ffmpeg.get_ffmpeg_exe()
out = os.path.join(root, "out", "one-more-second"); tmp = os.path.join(out, "os_watch", "cmp"); os.makedirs(tmp, exist_ok=True)
W, H, N = 180, 320, 10
rows = []
for name, t0 in (("Old Souls run (158.0 s)", 158.0), ("Old Souls walk (57.3 s)", 57.3)):
    pat = os.path.join(tmp, f"{int(t0)}_%02d.jpg")
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(N / 10), "-i", os.path.join(root, "reference videos", "old-souls.mp4"),
                    "-vf", f"fps=10,scale={W}:{H}", pat], check=True)
    rows.append((name, [pat % (k + 1) for k in range(N)]))
g = os.path.join(out, "gait_test")
rows.insert(1, ("Ours: run", [os.path.join(g, f"{k:04d}.jpg") for k in range(0, N)]))
rows.append(("Ours: walk", [os.path.join(g, f"{k:04d}.jpg") for k in range(24, 24 + N)]))
sh = Image.new("RGB", (W * N, (H + 22) * len(rows)), (20, 20, 20)); d = ImageDraw.Draw(sh)
for r, (name, fs) in enumerate(rows):
    y = r * (H + 22); d.text((6, y + 4), name, fill=(255, 230, 120))
    for c, f in enumerate(fs):
        if os.path.exists(f): sh.paste(Image.open(f).convert("RGB").resize((W, H)), (c * W, y + 22))
p = os.path.join(out, "run_compare.jpg"); sh.save(p, quality=82); print(p, sh.size)
