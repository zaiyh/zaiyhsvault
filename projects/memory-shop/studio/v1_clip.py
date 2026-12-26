"""Memory Shop V1 clips: the first scene (graded frames + the approved voice + song 1 at 0.14) and the same beside the Old
Souls clip each shot copies (shots.md). usage: v1_clip.py <frames_dir> [label] -> renders/memory-shop/"""
import os, subprocess, sys, tempfile
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
RF = os.path.join(root, "node_modules", "@remotion", "compositor-win32-x64-msvc", "ffmpeg.exe")   # libfdk_aac: ffmpeg's own aac adds glitches
frames, label = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
END = 5.66
SHOTS = [(0, "000"), (0.88, "056"), (2.13, "029"), (2.75, "004"), (3.49, "136")]   # shot starts and the Old Souls clip each copies
voice = os.path.join(root, "audio", "memory-shop", "narration.wav")
music = os.path.join(root, "audio", "one-more-second", "music_upbeat_beginning.m4a")
out = os.path.join(root, "renders", "memory-shop"); os.makedirs(out, exist_ok=True)
clip = os.path.join(out, f"Memory Shop V1{label} - first scene.mp4")
run = lambda *a: subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
mix = os.path.join(root, "out", "memory-shop", "v1_mix.wav"); snd = os.path.join(root, "out", "memory-shop", "v1_snd.mp4")
run("-ss", "0", "-t", str(END), "-i", voice, "-ss", "0", "-t", str(END), "-i", music, "-filter_complex",
    f"[0:a]aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0[n];[1:a]aformat=channel_layouts=stereo,volume=0.14[m];[n][m]amix=inputs=2:normalize=0,afade=t=out:st={END - 0.08:.3f}:d=0.08[a]",
    "-map", "[a]", "-t", str(END), "-ar", "48000", mix)
subprocess.run([RF, "-v", "error", "-y", "-i", mix, "-c:a", "libfdk_aac", "-b:a", "256k", snd], check=True)
# JPEG frames are full range bt601: convert to bt709 tv range and say so, or phones show them harsher (V1, 2026-12-26)
run("-framerate", "30", "-i", os.path.join(frames, "%04d.jpg"), "-i", snd, "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-t", str(END),
    "-vf", "scale=1080:1920:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", clip)
refs = os.path.join(root, "out", "ref", "os_clips"); names = {f[:3]: f for f in os.listdir(refs)}
tmp = tempfile.mkdtemp(); parts = []
for k, (t0, ref) in enumerate(SHOTS):
    d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END) - t0
    p = os.path.join(tmp, f"{k:02d}.mp4"); parts.append(p)
    run("-stream_loop", "-1", "-i", os.path.join(refs, names[ref]), "-t", f"{d:.3f}", "-an",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30", "-c:v", "libx264", "-crf", "18", p)
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
osr = os.path.join(tmp, "os.mp4"); run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", osr)
side = os.path.join(out, f"Memory Shop V1{label} beside Old Souls.mp4")
run("-i", clip, "-i", osr, "-filter_complex",
    "[0:v]scale=1080:1920[a];[1:v]scale=1080:1920[b];[a][b]hstack",
    "-map", "0:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "copy", "-shortest", side)
print(clip); print(side)
