"""Stage 3 timed reel: the plain-block frames in out/<video>/reel/ put under the real voice, each shot on its own word.
usage: python scripts/reel.py <video> [--sheet] [--cut]     frames first: projects/<video>/studio/reel.py (Blender)
Sound: the voice and the effects, NO music (no licence yet). Writes renders/<video>/<Name> timed reel.mp4; --sheet also writes one picture per shot, read back
from the finished file, as projects/<video>/reel.jpg. Not the look and not a cut: it is there to judge order and pace."""
import glob, json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
v = sys.argv[1]; FPS, W, H = 30, 720, 1280; name = v.replace("-", " ").capitalize()
FF = __import__("imageio_ffmpeg").get_ffmpeg_exe(); RF = os.path.abspath("node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe")   # RF has libfdk_aac; ffmpeg's own aac adds short glitches
J = json.load(open(f"projects/{v}/words.json", encoding="utf-8-sig")); WD = J["words"]; CUT = "--cut" in sys.argv; END = J["speech_end"] + (.12 if CUT else .8); TOTAL = END + (0 if CUT else .7)   # --cut: end as the last word goes quiet
n = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'")); starts, ids, i = [], [], 0
for l in open(f"projects/{v}/shots.md", encoding="utf-8"):
    if not re.match(r"\| s\d+b? \|", l): continue
    want, got = n(l.split("|")[2].replace("-", "")), ""; starts.append(WD[i]["t"]); ids.append(re.match(r"\| s(\d+b?)", l)[1])
    while got != want:
        got += n(WD[i]["w"].replace("-", "")); i += 1; assert want.startswith(got), (len(starts), want, got)
assert i == len(WD), f"{i} of {len(WD)} words used"
starts[0] = 0.0; cut = [round(t * FPS) for t in starts] + [round(END * FPS)]; ntot = round(TOTAL * FPS)
src = {}
for f in glob.glob(f"out/{v}/reel/s*_*.png"): m = re.search(r"s(\d+b?)_(\d+)\.png$", f); src.setdefault(m[1], []).append((int(m[2]), f))
missing = [k for k in ids if k not in src]; assert not missing, f"no frames for {missing}"
font = ImageFont.truetype("public/fonts/Poppins-Bold.ttf", round(24 / .548 * H / 960)); small = ImageFont.truetype("public/fonts/Poppins-Bold.ttf", 24); base = round(667 / 960 * H)
def frame(k, f, w):
    im = Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS) if f else Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    if f: d.text((20, 16), f"s{k}", font=small, fill="white", stroke_width=2, stroke_fill="black")
    if w and f: d.text((W / 2 + 2, base + 2), w, font=font, anchor="ms", fill="black", stroke_width=4, stroke_fill="black"); d.text((W / 2, base), w, font=font, anchor="ms", fill=(252, 252, 252), stroke_width=4, stroke_fill="black")
    return im.tobytes()
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), {2: "<i2", 4: "<i4"}[w.getsampwidth()]).astype(float).reshape(-1, w.getnchannels()) / 2 ** (8 * w.getsampwidth() - 1); return a.mean(1), w.getframerate()
vo, sr = rd(f"out/{v}/mix/stem_voice.wav"); fx, sr2 = rd(f"out/{v}/mix/stem_fx.wav")
assert sr == sr2
L = round(TOTAL * sr); mix = np.zeros(L); mix[:min(L, len(vo))] += vo[:L]; mix[:min(L, len(fx))] += fx[:L]; pk = np.abs(mix).max(); mix *= min(1, .89 / pk)
os.makedirs(f"renders/{v}", exist_ok=True); wav = f"out/{v}/reel_sound.wav"; o = wave.open(wav, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((mix * 32767).astype("<i2").tobytes()); o.close()
out = f"renders/{v}/{name} timed reel.mp4"; m4a = f"out/{v}/reel_sound.mp4"; subprocess.run([RF, "-v", "error", "-y", "-i", wav, "-c:a", "libfdk_aac", "-b:a", "192k", m4a], check=True)
p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", m4a, "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                      "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
last, buf, wi = None, None, -1
for fr in range(ntot):
    t = fr / FPS
    while wi + 1 < len(WD) and round(WD[wi + 1]["t"] * FPS) <= fr: wi += 1
    k = next((q for q in range(len(starts)) if cut[q] <= fr < cut[q + 1]), None)
    if k is None: key = (0, None, "")
    else: S = sorted(src[ids[k]]); key = (ids[k], S[min(len(S) - 1, int((fr - cut[k]) / (cut[k + 1] - cut[k]) * len(S)))][1], WD[wi]["w"] if wi >= 0 else "")
    if key != last: buf, last = frame(*key), key
    p.stdin.write(buf)
p.stdin.close(); assert p.wait() == 0
ln = [(cut[q + 1] - cut[q]) / FPS for q in range(len(starts))]
print(f"{out}: {ntot / FPS:.2f} s, {len(starts)} shots, {min(ln):.2f}-{max(ln):.2f} s, median {sorted(ln)[len(ln) // 2]:.2f}; sound libfdk_aac, voice + effects peak {pk:.2f}; {os.path.getsize(out) / 1e6:.1f} MB")
if "--sheet" in sys.argv:
    C, w, h, tx = 6, 236, 420, 74; words = [l.split("|")[2].strip() for l in open(f"projects/{v}/shots.md", encoding="utf-8") if re.match(r"\| s\d+b? \|", l)]
    sh = Image.new("RGB", (C * w + 24, 80 + math.ceil(len(starts) / C) * (h + tx)), (245, 242, 236)); d = ImageDraw.Draw(sh); f1, f2 = (ImageFont.truetype("public/fonts/Poppins-Bold.ttf", z) for z in (34, 17))
    d.text((16, 16), f"{name}: every shot in order, rough blocks, not the look", font=f1, fill=(27, 26, 24))
    pick = "+".join(f"eq(n\\,{cut[q] + int((cut[q + 1] - cut[q]) * .7)})" for q in range(len(starts)))
    raw = subprocess.run([FF, "-loglevel", "error", "-i", out, "-vf", f"select='{pick}',scale={w - 8}:{h - 8}", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; z = (w - 8) * (h - 8) * 3
    for q in range(len(raw) // z):
        x, y = 16 + q % C * w, 80 + q // C * (h + tx); sh.paste(Image.frombytes("RGB", (w - 8, h - 8), raw[q * z:(q + 1) * z]), (x, y)); line, rows = "", []
        for b in f"s{ids[q]}  {ln[q]:.1f} s  {words[q]}".split():
            if d.textlength(line + " " + b, font=f2) > w - 12: rows.append(line); line = b
            else: line = (line + " " + b).strip()
        for r, b in enumerate((rows + [line])[:3]): d.text((x, y + h - 4 + r * 21), b, font=f2, fill=(27, 26, 24))
    sh.save(f"projects/{v}/reel.jpg", quality=84); print(f"projects/{v}/reel.jpg {sh.size}, frames read back: {len(raw) // z}")
