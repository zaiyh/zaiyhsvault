"""Record a Studio video frame by frame (lab/roblox-studio-know-how.md "Rendering").
Pushes a Shots ModuleScript (frame(i) poses the world + camera, camera rolled 90 deg), captures each frame through
StudioMCP.exe and writes 1080x1920 jpgs. Studio must stay visible (not minimized) the whole time.
usage: python scripts/roblox/studio_rec.py <Shots.lua> <out_dir> [--from N] [--to N] [--step K] [--frames 1,5,9]
       [--sheet out.jpg] (one half-size contact sheet of the frames rendered)   [--push-only]"""
import argparse, io, os, sys, time
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio

STUDIO = "3d1b6c90-5281-44a0-945d-9d8aae713e1a"

def push(s, path):
    src = open(path, encoding="utf-8-sig").read()  # PowerShell writes a BOM; Luau chokes on it
    assert "]=====]" not in src
    s.luau('local SS=game.ServerStorage; local old=SS:FindFirstChild("Shots"); if old then old:Destroy() end; '
           'local m=Instance.new("ModuleScript"); m.Name="Shots"; m.Source=[=====[' + src + ']=====]; m.Parent=SS; return "ok"')

def post(raw):
    im = Image.open(io.BytesIO(raw)).convert("RGB").rotate(ROT, expand=True)   # camera was rolled 90 deg
    w, h = im.size
    fh = round(w * 16 / 9)
    top = (h - fh) // 2
    return im.crop((0, top, w, top + fh)).resize((1080, 1920), Image.LANCZOS)

ROT = int(os.environ.get("REC_ROT", "90"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("out")
    ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=None)
    ap.add_argument("--step", type=int, default=1); ap.add_argument("--frames", default=None)
    ap.add_argument("--sheet", default=None); ap.add_argument("--push-only", action="store_true"); ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    s = Studio(studio_id=STUDIO)
    try:
        push(s, a.shots)
        if a.push_only: print("pushed"); return
        n = int(s.luau("return require(game.ServerStorage.Shots).count()"))
        frames = [int(x) for x in a.frames.split(",")] if a.frames else list(range(a.a, min(a.b or n, n), a.step))
        s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")
        s.luau(f"return require(game.ServerStorage.Shots).frame({frames[0]})"); time.sleep(0.3); s.capture()  # warm-up
        done, t0, thumbs = 0, time.time(), []
        for i in frames:
            dst = os.path.join(a.out, f"{i:04d}.jpg")
            if os.path.exists(dst) and not a.force and not a.sheet:
                continue
            for tries in range(5):
                try:
                    info = s.luau(f"return require(game.ServerStorage.Shots).frame({i})")
                    img = post(s.capture()); break
                except Exception as e:
                    print("retry", i, str(e)[:200], flush=True); time.sleep(2)
            else:
                sys.exit(f"frame {i} failed")
            img.save(dst, quality=92); done += 1
            if a.sheet: thumbs.append((info, img.resize((270, 480))))
            if done % 30 == 0: print(f"{done} frames, {(time.time() - t0) / done:.2f} s/frame, at {info}", flush=True)
        if a.sheet and thumbs:
            from PIL import ImageDraw
            cols = min(10, len(thumbs)); rows = (len(thumbs) + cols - 1) // cols
            sh = Image.new("RGB", (cols * 270, rows * 500), "white"); d = ImageDraw.Draw(sh)
            for k, (info, t) in enumerate(thumbs):
                x, y = (k % cols) * 270, (k // cols) * 500
                sh.paste(t, (x, y)); d.text((x + 4, y + 482), info[:40], fill="black")
            sh.save(a.sheet, quality=80)
        print(f"done {done} frames in {time.time() - t0:.0f} s")
    finally:
        try: s.luau("require(game.ServerStorage.Shots).finish(); return 1")
        except Exception: pass
        s.close()

if __name__ == "__main__":
    main()
