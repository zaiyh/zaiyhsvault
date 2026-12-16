"""V1 clips from the recorded frames: the clip itself (frames + mix_preview.wav, 0-14.07 s) and the same beside the
Old Souls reference clip the plan names for each shot (shots.md "ref" column), each cut to that shot's length.
usage: python projects/shield-summon/studio/v1_clip.py <frames_dir> <label>
writes renders/shield-summon/Shield Summon V1<label> - first scene, 14s.mp4 and "... beside Old Souls.mp4\""""
import os, subprocess, sys, tempfile
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
frames, label = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
END = 14.07
# shot starts (s) and the Old Souls clip each one copies (shots.md v2, s1-s11)
SHOTS = [(0, "000"), (1.15, "049"), (2.72, "052"), (3.91, "049"), (5.92, "000"), (8.22, "049"), (9.38, "029"),
         (10.84, "049"), (11.95, "052"), (13.19, "013")]
out = os.path.join(root, "renders", "shield-summon"); os.makedirs(out, exist_ok=True)
clip = os.path.join(out, f"Shield Summon V1{label} - first scene, 14s.mp4")
run = lambda *a: subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
run("-framerate", "30", "-i", os.path.join(frames, "%04d.jpg"), "-ss", "0", "-t", str(END),
    "-i", os.path.join(root, "audio", "shield-summon", "mix_preview.wav"),
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-shortest", clip)
# the Old Souls side: each shot's reference clip from its start, cut to the shot's length, scaled to 1080x1920
refs = os.path.join(root, "out", "ref", "os_clips"); names = {f[:3]: f for f in os.listdir(refs)}
tmp = tempfile.mkdtemp(); parts = []
for k, (t0, ref) in enumerate(SHOTS):
    d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END) - t0
    p = os.path.join(tmp, f"{k:02d}.mp4"); parts.append(p)
    run("-stream_loop", "-1", "-i", os.path.join(refs, names[ref]), "-t", f"{d:.3f}", "-an",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30", "-c:v", "libx264", "-crf", "18", p)
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
osr = os.path.join(tmp, "os.mp4"); run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", osr)
side = os.path.join(out, f"Shield Summon V1{label} beside Old Souls.mp4")
run("-i", clip, "-i", osr, "-filter_complex",
    "[0:v]scale=540:960,drawtext=text='ours':x=12:y=12:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.5[a];"
    "[1:v]scale=540:960,drawtext=text='Old Souls':x=12:y=12:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.5[b];[a][b]hstack",
    "-map", "0:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "copy", "-shortest", side)
print(clip); print(side)
