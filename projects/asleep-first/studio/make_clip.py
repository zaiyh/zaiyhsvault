"""The first clip: recorded frames 0-466 (s1-s14; frame 467 is already s15) under the voice.   make_clip.py <frames dir> <out.mp4>"""
import subprocess, sys, shutil; from pathlib import Path
R = Path(__file__).resolve().parents[3]; FF = shutil.which("ffmpeg") or str(R / "node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"); N = 467
subprocess.run([FF, "-y", "-loglevel", "error", "-framerate", "30", "-i", str(Path(sys.argv[1]) / "%04d.jpg"), "-i", str(R / "audio/asleep-first/narration.wav"), "-frames:v", str(N), "-t", f"{N / 30:.4f}", "-af", f"afade=t=out:st={N / 30 - 0.06:.3f}:d=0.06", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], check=True)
print(sys.argv[2], Path(sys.argv[2]).stat().st_size)
