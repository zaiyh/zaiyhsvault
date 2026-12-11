"""Puts the royals video together for the encoder.
1. copies the duel's frames (out/fight_royals/frames, from fight.ps1 without "stills") into each fight@T shot's slot of
   public/blender/royals: shot frame k shows duel frame round(T*30)+k;
2. checks every frame 0..end exists (prints the missing shots, encodes nothing then);
3. writes projects/royals/blender_final.json (frames, captions.json, the mix) for Remotion BlenderFinal.
The other shots' frames come from royals_board.py in video mode (env BOARD_VIDEO=public/blender/royals).
usage (studio folder): python projects/royals/assemble.py [--check]   (--check: report only, copy nothing)
then: npx remotion render src/index.ts BlenderFinal out/royals_blender.mp4 --props=projects/royals/blender_final.json --crf=16 --concurrency=2 --timeout=180000"""
import json, os, shutil, sys, wave
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
import board_shots as BS
FPS = 30; FRN = os.environ.get("ROYALS_FRAMES", "royals"); FR = os.path.join(ROOT, "public", "blender", FRN)   # royals_v2: the moving re-render (2026-12-11), old frames kept; FIGHT = os.path.join(ROOT, "out", "fight_royals", "frames")
CHECK = "--check" in sys.argv

w = wave.open(os.path.join(ROOT, "public", "audio", "royals.wav")); TOTAL = round(w.getnframes() / w.getframerate() * FPS)
T = BS.timings(); START = [0] + [round(t * FPS) for t, _ in T[1:]]
SPAN = [(START[i], START[i + 1] if i + 1 < len(START) else TOTAL) for i in range(len(START))]
assert all(a < b for a, b in SPAN) and SPAN[-1][1] == TOTAL, "shots must cover the video in order"

os.makedirs(FR, exist_ok=True); copied, missing = 0, {}
for i, (words, view, _) in enumerate(BS.SHOTS):
    f0, f1 = SPAN[i]
    for k, f in enumerate(range(f0, f1)):
        out = os.path.join(FR, f"{f:04d}.jpg")
        if view.startswith("fight@") and not os.path.exists(out):
            src = os.path.join(FIGHT, f"{round(float(view[6:]) * FPS) + k:04d}.jpg")
            if os.path.exists(src) and not CHECK: shutil.copyfile(src, out); copied += 1
        if not os.path.exists(out): missing.setdefault(i + 1, [view, 0])[1] += 1

print(f"{TOTAL} frames ({TOTAL / FPS:.1f} s), {len(BS.SHOTS)} shots; copied {copied} duel frames")
if missing:
    for n, (v, c) in sorted(missing.items()): print(f"  shot {n:3d} {v}: {c} frames missing")
    sys.exit(f"{sum(c for _, c in missing.values())} frames missing: not ready to encode")
caps = json.load(open(os.path.join(HERE, "captions.json")))
json.dump({"frames": "blender/" + FRN, "count": TOTAL, "captions": caps, "audio": "audio/royals.wav"},
          open(os.path.join(HERE, "blender_final.json"), "w"))
print("wrote projects/royals/blender_final.json: ready to encode")
