"""Old Souls (left) beside ours (right), six moments: each once at normal speed, once at half speed. Then numbers: how much each picture moves.
Reads out/anim-test/raw; writes out/anim-test/side-by-side.mp4 and sheet.jpg. Reference frames stay in out/, never in the public repo."""
import os, subprocess, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path; import cv2, numpy as np
V = Path(__file__).resolve().parents[3]; O = V / "out/anim-test"
#      ours from, length, his first frame, name
M = [("WALK", 0, 64, 1720), ("RUN", 64, 22, 3970), ("BANG ON GLASS", 87, 32, 4221), ("SHAKING", 119, 58, 2746), ("PAIN", 177, 29, 4253), ("BREAKS DOWN", 206, 56, 3241)]
W, H = 720, 1280
_x = np.clip((np.arange(256) / 255 - .035) / .965, 0, 1) ** 1.08; CURVE = (255 * (_x + .5 * (_x * _x * (3 - 2 * _x) - _x)) + .5).astype(np.uint8)   # one gentle curve for every shot: deeper darks, no crushed black
def grade(a, i): return cv2.LUT(a, CURVE)
c = cv2.VideoCapture(str(V / "reference videos/old-souls.mp4"))
def his(i, n): c.set(1, i); return [cv2.resize(c.read()[1], (W, H), interpolation=cv2.INTER_CUBIC) for _ in range(n)]   # one search, then straight through
def ours(i): return cv2.resize(grade(cv2.imread(str(O / "raw" / f"{i:04d}.jpg")), i), (W, H), interpolation=cv2.INTER_AREA)
def tag(f, name, half):
    f = cv2.copyMakeBorder(f, 90, 0, 0, 0, cv2.BORDER_CONSTANT, value=(18, 18, 18))
    for t, x in (("OLD SOULS", 20), ("OURS", W + 28), (name + (" - half speed" if half else ""), W + 210)): cv2.putText(f, t, (x, 60), cv2.FONT_HERSHEY_DUPLEX, 1.15 if x != W + 210 else .85, (255, 255, 255), 2, cv2.LINE_AA)
    return f
import glob; ff = sorted(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe")))[-1]
p = subprocess.Popen([ff, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{2 * W + 8}x{H + 90}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "23", "-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(O / "side-by-side.mp4")], stdin=subprocess.PIPE)
X = ThreadPoolExecutor(4); bar = np.full((H, 8, 3), 18, np.uint8); rows = []
dark = lambda L: np.mean([(f.max(2) < 30).mean() for f in L[::5]]) * 100; burnt = lambda L: np.mean([(f.min(2) > 250).mean() for f in L[::5]]) * 100
def moved(L): g = [cv2.resize(cv2.cvtColor(x, 6), (180, 320), interpolation=3).astype(float) for x in L]; return np.array([np.abs(a - b).mean() for a, b in zip(g, g[1:])])
for name, a, n, h in M:
    A, B = his(h, n), list(X.map(ours, range(a, a + n))); P = [np.hstack([x, bar, y]) for x, y in zip(A, B)]
    for f in P: p.stdin.write(tag(f, name, False).tobytes())
    for f in P: t = tag(f, name, True).tobytes(); p.stdin.write(t); p.stdin.write(t)
    ma, mb = moved(A), moved(B); print(f"{name:14s} {n} frames  moves: his {ma.mean():.1f} (top {ma.max():.1f}), ours {mb.mean():.1f} (top {mb.max():.1f})  bright: his {np.mean(A):.0f}, ours {np.mean(B):.0f}  near black %: his {dark(A):.0f}, ours {dark(B):.0f}  burnt %: his {burnt(A):.0f}, ours {burnt(B):.0f}")
    ix = np.linspace(0, n - 1, 9).astype(int); rows += [np.hstack([cv2.resize(L[i], (225, 400), interpolation=3) for i in ix]) for L in (A, B)]
p.stdin.close(); p.wait(); cv2.imwrite(str(O / "sheet1.jpg"), np.vstack(rows[:6])); cv2.imwrite(str(O / "sheet2.jpg"), np.vstack(rows[6:])); print("done")
