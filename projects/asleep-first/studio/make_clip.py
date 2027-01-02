"""Recorded frames under the voice.   make_clip.py <frames dir> <out.mp4> [first frame] [end frame]   (default 0 467: the first clip, s1 to s14)"""
import subprocess, sys, imageio_ffmpeg; from pathlib import Path
R = Path(__file__).resolve().parents[3]; FF = imageio_ffmpeg.get_ffmpeg_exe(); A, E = map(int, sys.argv[3:5] or (0, 467)); N = E - A
subprocess.run([FF, "-y", "-loglevel", "error", "-framerate", "30", "-start_number", str(A), "-i", str(Path(sys.argv[1]) / "%04d.jpg"), "-ss", f"{A / 30:.4f}", "-i", str(R / "audio/asleep-first/narration.wav"), "-frames:v", str(N), "-t", f"{N / 30:.4f}", "-af", f"afade=t=out:st={N / 30 - 0.06:.3f}:d=0.06", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], check=True)
print(sys.argv[2], Path(sys.argv[2]).stat().st_size)
