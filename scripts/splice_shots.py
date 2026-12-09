"""Re-render only some shots and splice them into the finished Blender video (minutes instead of an hour).
  powershell -File scripts/blender/render_all.ps1 -Name <name> -Shots <ids>     # renders just those shots' frames
  python scripts/splice_shots.py <name> <ids>                                    # captions them and swaps them in
The shots' frames must be in public/blender/<name>; the video is out/<name>_blender.mp4. The sound is always taken
from public/audio/<name>.wav, so a re-mix is picked up too. Shots must keep their length (final.json frames)."""
import json, os, subprocess, sys, shutil
import imageio_ffmpeg

name, ids = sys.argv[1], [s for s in sys.argv[2].split(",") if s]
shots = json.load(open(f"projects/{name}/final.json"))["shots"]["shots"]
offs, f = {}, 0
for s in shots: offs[s["id"]] = (f, f + s["frames"]); f += s["frames"]
total = f
missing = [i for i in ids if i not in offs]
if missing: sys.exit(f"unknown shots: {missing}")
# merge touching shots into ranges
rngs = []
for a, b in sorted(offs[i] for i in ids):
    if rngs and rngs[-1][1] == a: rngs[-1] = (rngs[-1][0], b)
    else: rngs.append((a, b))
for a, b in rngs:   # every frame there?
    gone = [k for k in range(a, b) if not os.path.exists(f"public/blender/{name}/{k:04d}.jpg")]
    if gone: sys.exit(f"frames missing, render them first (render_all.ps1 -Shots): {gone[:5]}...")
ff = imageio_ffmpeg.get_ffmpeg_exe(); video = f"out/{name}_blender.mp4"; segs = []
for k, (a, b) in enumerate(rngs):
    seg = f"out/_seg{k}.mp4"; segs.append(seg)
    cmd = (f"npx remotion render src/index.ts BlenderFinal {seg} --props=projects/{name}/blender_final.json "
           f"--frames={a}-{b - 1} --crf=16 --concurrency=2 --timeout=180000")
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stdout[-2000:] + r.stderr[-2000:])
# the old video between the ranges, the new segments in them
parts, cur, fil, n_in = [], 0, [], 1 + len(segs)
for k, (a, b) in enumerate(rngs):
    if a > cur: fil.append(f"[0:v]trim=start_frame={cur}:end_frame={a},setpts=PTS-STARTPTS[o{k}]"); parts.append(f"[o{k}]")
    fil.append(f"[{k + 1}:v]trim=end_frame={b - a},setpts=PTS-STARTPTS[s{k}]"); parts.append(f"[s{k}]"); cur = b
if cur < total: fil.append(f"[0:v]trim=start_frame={cur},setpts=PTS-STARTPTS[tail]"); parts.append("[tail]")
fil.append("".join(parts) + f"concat=n={len(parts)}:v=1:a=0,format=yuv420p[v]")
tmp = f"out/{name}_blender.tmp.mp4"
cmd = [ff, "-loglevel", "error", "-y", "-i", video] + sum((["-i", s] for s in segs), []) + ["-i", f"public/audio/{name}.wav",
       "-filter_complex", ";".join(fil), "-map", "[v]", "-map", f"{n_in}:a", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
       "-c:a", "aac", "-b:a", "192k", "-shortest", tmp]
subprocess.run(cmd, check=True)
# check: same length as before
probe = subprocess.run([ff, "-i", tmp], capture_output=True, text=True).stderr
dur = [l for l in probe.splitlines() if "Duration" in l][0].split(",")[0].split("Duration:")[1].strip()
h, m, s = dur.split(":"); secs = int(h) * 3600 + int(m) * 60 + float(s)
assert abs(secs - total / 30) < 0.1, f"spliced video is {secs:.2f} s, expected {total / 30:.2f} s"
shutil.move(tmp, video)
for s in segs: os.remove(s)
shutil.rmtree(f"public/blender/{name}", ignore_errors=True)
print(f"spliced {len(ids)} shots ({sum(b - a for a, b in rngs)} frames) into {video}: {secs:.2f} s")
