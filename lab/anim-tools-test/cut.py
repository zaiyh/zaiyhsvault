"""Cuts the recording into takes; the first three get letters in a drawn order kept in key.json, so the pick is blind."""
import json, random, subprocess, sys; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
V = Path(__file__).resolve().parents[2]; D = V / "out/anim-test"; F = sorted((D / "frames").glob("[0-9]*.png")) or sorted((D / "frames").glob("[0-9]*.jpg")); assert len(F) == 360, len(F)
k = D / "key.json"
if not k.exists(): o = [0, 1, 2]; random.SystemRandom().shuffle(o); k.write_text(json.dumps({"A": o[0], "B": o[1], "C": o[2], "names": ["ours, code", "Moon Animator", "animation-mcp"]}))
K = json.loads(k.read_text()); ft = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 64); W, H = 720, 1280
def fr(i): return Image.open(F[i]).convert("RGB").resize((W, H), Image.LANCZOS)
def tag(im, s, x=24): ImageDraw.Draw(im).text((x, 20), s, fill="white", font=ft, stroke_width=4, stroke_fill="black")
def write(name, frames, size):
    p = subprocess.Popen([sys.argv[1], "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % size, "-r", "30", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", str(D / name)], stdin=subprocess.PIPE)
    for im in frames: p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
def one():
    for l in "ABC":
        for i in range(90): im = fr(K[l] * 90 + i); tag(im, l); yield im
def side():
    for rep in (1, 2):                                                          # full speed, then half
        for i in range(90 * rep):
            s = Image.new("RGB", (3 * 480, 853))
            for j, l in enumerate("ABC"): im = fr(K[l] * 90 + i // rep).resize((480, 853)); tag(im, l); s.paste(im, (j * 480, 0))
            yield s.crop((0, 0, 1440, 852))
write("cape-ABC.mp4", one(), (W, H)); write("cape-ABC-side-by-side.mp4", side(), (1440, 852)); write("cape-moon-camera.mp4", (fr(270 + i) for i in range(90)), (W, H)); print("cut")
