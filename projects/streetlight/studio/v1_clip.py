"""V1 clips from the recorded frames: the first scene itself (frames + the approved narration, 0-9.69 s) and the same
beside the Old Souls reference clip the plan names for each shot (shots.md "ref" column), each cut to that shot's length.
usage: python projects/streetlight/studio/v1_clip.py <frames_dir> [label]
writes renders/streetlight/Streetlight V1<label> - first scene.mp4 and "... beside Old Souls.mp4". Sound: the approved
voice take over song 1 of the One More Second soundtrack at the level its final used (0.14); zaiyh 2026-12-24: "use the
same soundtrack from the last video made". Captions and sound effects go on in the edit, after the scenes are approved.
The voice is mono: it is copied to both sides with pan (a plain mono->stereo upmix drops it 3 dB, which put the music
6 dB under the voice instead of the 9 dB the level 0.14 gives; measured 2026-12-25)."""
import os, subprocess, sys, tempfile
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
frames, label = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
END = 9.69
SHOTS = [(0, "044"), (2.11, "055"), (3.97, "010"), (4.93, "023"), (6.08, "049"), (7.50, "113"), (8.38, "136")]   # shot starts and the Old Souls clip each copies
voice = os.path.join(root, "audio", "streetlight", "narration.wav")
music = os.path.join(root, "audio", "one-more-second", "music_upbeat_beginning.m4a")
out = os.path.join(root, "renders", "streetlight"); os.makedirs(out, exist_ok=True)
clip = os.path.join(out, f"Streetlight V1{label} - first scene.mp4")
run = lambda *a: subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
run("-framerate", "30", "-i", os.path.join(frames, "%04d.jpg"), "-ss", "0", "-t", str(END), "-i", voice, "-ss", "0", "-t", str(END), "-i", music,
    "-filter_complex", "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[v];"
    f"[1:a]aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0[n];[2:a]aformat=channel_layouts=stereo,volume=0.14[m];[n][m]amix=inputs=2:normalize=0,afade=t=out:st={END - 0.08:.3f}:d=0.08[a]",
    "-map", "[v]", "-map", "[a]", "-t", str(END),
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-c:a", "aac", "-b:a", "192k", clip)
refs = os.path.join(root, "out", "ref", "os_clips"); names = {f[:3]: f for f in os.listdir(refs)}
tmp = tempfile.mkdtemp(); parts = []
for k, (t0, ref) in enumerate(SHOTS):
    d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END) - t0
    p = os.path.join(tmp, f"{k:02d}.mp4"); parts.append(p)
    run("-stream_loop", "-1", "-i", os.path.join(refs, names[ref]), "-t", f"{d:.3f}", "-an",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30", "-c:v", "libx264", "-crf", "18", p)
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
osr = os.path.join(tmp, "os.mp4"); run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", osr)
side = os.path.join(out, f"Streetlight V1{label} beside Old Souls.mp4")
run("-i", clip, "-i", osr, "-filter_complex",
    "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack",
    "-map", "0:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "copy", "-shortest", side)
print(clip); print(side)
