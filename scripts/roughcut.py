"""The rough cut (STOP 2): the whole video as one simple still per shot, under the real voice, before anything is finished. Small and quick on purpose.
usage: python scripts/roughcut.py <video> <stills folder>      stills are named <shot>.jpg or .png (s1.jpg, s2.jpg ...)
Writes out/<video>/roughcut/<video> ROUGH CUT.mp4 (540x960). Each still carries its shot code and size, so zaiyh can point at one.
Refuses when a shot has no still, a card is incomplete, or the plan's sizes or camera moves fail. The pass is recorded with the file's fingerprint:
the send guard lets exactly this file through and no other."""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/roblox")]
import cards as C, plan_count, checklog


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ffmpeg():
    import glob, os
    hit = shutil.which("ffmpeg") or next(iter(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\bin\ffmpeg.exe"))), None) \
        or next(iter(glob.glob(str(ROOT / "node_modules/@remotion/compositor*/ffmpeg.exe"))), None)
    return hit or sys.exit("roughcut: no ffmpeg found")


def main(video, stills):
    from PIL import Image, ImageDraw, ImageFont
    md = (ROOT / f"projects/{video}/shots.md").read_text(encoding="utf-8"); cs = C.cards(md); src = Path(stills)
    pic = {c["shot"]: next((p for e in ("jpg", "png") if (p := src / f"{c['shot']}.{e}").exists()), None) for c in cs}
    bad = [f"card {b}" for b in C.blanks(cs)] + [f"no still for {k}" for k, p in pic.items() if not p]
    bad += plan_count.judge([c["size"] for c in cs], md) + C.camera_faults(cs)
    if bad: print("\n".join(bad[:40])); sys.exit(f"ROUGH CUT NOT MADE: {len(bad)} faults")
    out = ROOT / f"out/{video}/roughcut"; tmp = out / "f"; tmp.mkdir(parents=True, exist_ok=True); font = ImageFont.truetype("arial.ttf", 26); L = []
    for c in cs:
        im = Image.open(pic[c["shot"]]).convert("RGB"); w = im.height * 9 // 16
        if im.width > w: im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height))
        im = im.resize((540, 960), Image.LANCZOS); ImageDraw.Draw(im).text((14, 12), f"{c['shot']}  {c['size']}", font=font, fill="white", stroke_width=2, stroke_fill="black")
        im.save(tmp / f"{c['shot']}.jpg", quality=88); L.append(f"file 'f/{c['shot']}.jpg'\nduration {float(c['s']):.3f}")
    (out / "list.txt").write_text("\n".join(L + [f"file 'f/{cs[-1]['shot']}.jpg'"])); mp4 = out / f"{video} ROUGH CUT.mp4"
    subprocess.run([ffmpeg(), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(out / "list.txt"), "-i", str(ROOT / f"audio/{video}/narration.wav"),
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", "-shortest", str(mp4)], check=True)
    checklog.record("roughcut", True, sha(mp4), f"projects/{video}|{mp4.name}"); print(mp4, f"{len(cs)} shots, {sum(float(c['s']) for c in cs):.1f} s")


if __name__ == "__main__": main(*sys.argv[1:3])
