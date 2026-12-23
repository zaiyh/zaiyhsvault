"""V1 clips from the recorded frames: the clip itself (frames + narration, 0-3.77 s, the last 0.14 s fading to white:
the cut on white is the edit's, a flat white frame can't be recorded) and the same beside the Old Souls reference clip
the plan names for each shot (shots.md "ref" column), each cut to that shot's length.
usage: python projects/one-more-second/studio/v1_clip.py <frames_dir> <label>
writes renders/one-more-second/One More Second V1<label> - first scene.mp4 and "... beside Old Souls.mp4"
Voice: audio/one-more-second/narration.wav when it is on this PC, else narration_rebuilt_standin.wav (2026-12-23: the
approved take lives on the old PC; the stand-in is the same raw take rebuilt, word times within 93 ms)."""
import os, subprocess, sys, tempfile
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
frames, label = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
END = 3.767
SHOTS = [(0, "047"), (1.967, "014"), (2.9, "056")]   # shot starts (frames 0, 59, 87) and the Old Souls clip each copies
aud = os.path.join(root, "audio", "one-more-second")
voice = next(p for p in (os.path.join(aud, "narration.wav"), os.path.join(aud, "narration_rebuilt_standin.wav")) if os.path.exists(p))
out = os.path.join(root, "renders", "one-more-second"); os.makedirs(out, exist_ok=True)
clip = os.path.join(out, f"One More Second V1{label} - first scene.mp4")
run = lambda *a: subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
run("-framerate", "30", "-i", os.path.join(frames, "%04d.jpg"), "-ss", "0", "-t", str(END), "-i", voice,
    "-vf", f"fade=t=out:st={END - 0.14:.3f}:d=0.14:color=white", "-t", str(END),
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-c:a", "aac", "-b:a", "192k", clip)
refs = os.path.join(root, "out", "ref", "os_clips"); names = {f[:3]: f for f in os.listdir(refs)}
tmp = tempfile.mkdtemp(); parts = []
for k, (t0, ref) in enumerate(SHOTS):
    d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END) - t0
    p = os.path.join(tmp, f"{k:02d}.mp4"); parts.append(p)
    run("-stream_loop", "-1", "-i", os.path.join(refs, names[ref]), "-t", f"{d:.3f}", "-an",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30", "-c:v", "libx264", "-crf", "18", p)
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
osr = os.path.join(tmp, "os.mp4"); run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", osr)
side = os.path.join(out, f"One More Second V1{label} beside Old Souls.mp4")
run("-i", clip, "-i", osr, "-filter_complex",
    "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack",
    "-map", "0:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "copy", "-shortest", side)
print("voice:", os.path.basename(voice)); print(clip); print(side)
