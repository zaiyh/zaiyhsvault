"""The recorded frames of a range with the real voice under them, and sheets to watch it frame by frame. clip.py <frames folder> <out name> [start second]
-> out/f-class/clip1/<name>.mp4 (540x960) and <name>_w1.jpg ... (every second frame, 48 to a sheet)"""
import subprocess, sys; from pathlib import Path; from PIL import Image, ImageDraw
V = Path(__file__).resolve().parents[3]; R, name = Path(sys.argv[1]), sys.argv[2]; at = float(sys.argv[3]) if len(sys.argv) > 3 else 0; O = V / "out/f-class/clip1"; F = sorted(R.glob("[0-9]*.jpg")); a = int(F[0].stem)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-start_number", str(a), "-i", str(R / "%04d.jpg"), "-ss", str(at), "-i", str(V / "audio/f-class/narration.wav"), "-map", "0:v", "-map", "1:a", "-t", str(len(F) / 30), "-vf", "scale=540:960:flags=lanczos", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(O / f"{name}.mp4")], check=True)
G = F[::2]; w, h = 150, 267
for k in range(0, len(G), 48):
    S = Image.new("RGB", (w * 16, h * 3)); d = ImageDraw.Draw(S)
    for i, p in enumerate(G[k:k + 48]): x, y = i % 16 * w, i // 16 * h; S.paste(Image.open(p).convert("RGB").resize((w, h)), (x, y)); d.text((x + 3, y + 2), p.stem, fill=(255, 60, 60))
    S.save(O / f"{name}_w{k // 48 + 1}.jpg", quality=88)
print(len(F), "frames", O / f"{name}.mp4")
