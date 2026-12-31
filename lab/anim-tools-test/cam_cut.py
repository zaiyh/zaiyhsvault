"""cam_cut.py <ffmpeg>: out/cam-test/frames (k1 m1 k2 m2 k3 m3, 90 each) -> side by side, code left, Moon right; plus how different the pictures are and how even the speed is."""
import sys, subprocess, numpy as np; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
D = Path("out/cam-test"); F = sorted((D / "frames").glob("[0-9]*.jpg")); assert len(F) == 540, len(F); ff = sys.argv[1]; font = ImageFont.truetype("arialbd.ttf", 40)
p = subprocess.Popen([ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1440x1360", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p", str(D / "camera-code-vs-moon.mp4")], stdin=subprocess.PIPE)
N = ["1 Arc", "2 Glide", "3 Close, jolt, pull back"]; S = Image.new("RGB", (8 * 240, 6 * 427))
for m in range(3):
    diff = []; sp = [[], []]; prev = [None, None]
    for i in range(90):
        a, b = [Image.open(F[m * 180 + k * 90 + i]).convert("RGB") for k in (0, 1)]; im = Image.new("RGB", (1440, 1360)); d = ImageDraw.Draw(im); im.paste(a.resize((720, 1280)), (0, 80)); im.paste(b.resize((720, 1280)), (720, 80))
        d.text((20, 18), N[m] + " - CODE", fill="white", font=font); d.text((740, 18), "MOON ANIMATOR", fill="white", font=font); p.stdin.write(im.tobytes())
        g = [np.asarray(x.convert("L").resize((180, 320)), float) for x in (a, b)]; diff.append(abs(g[0] - g[1]).mean())
        for k in (0, 1):
            if prev[k] is not None: sp[k].append(abs(g[k] - prev[k]).mean())
            prev[k] = g[k]
        if i in (0, 13, 26, 39, 52, 65, 78, 89):
            c = (0, 13, 26, 39, 52, 65, 78, 89).index(i)
            for k, x in enumerate((a, b)): S.paste(x.resize((240, 427)), (c * 240, (m * 2 + k) * 427))
    print(N[m], "| picture difference avg %.2f max %.2f of 255" % (np.mean(diff), max(diff)), "| repeats", [sum(v < .05 for v in q) for q in sp], "| biggest step %.1f / %.1f" % (max(sp[0]), max(sp[1])))
p.stdin.close(); p.wait(); S.save(D / "look.jpg", quality=86); (D / "cuts.txt").write_text("\n".join(f"{n} {i * 90}" for i, n in enumerate(["k1", "m1", "k2", "m2", "k3", "m3"])))
