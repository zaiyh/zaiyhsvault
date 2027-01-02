"""Voice, song and effects for one clip, put on its picture with the clean encoder.   clip_mix.py <silent or voice clip.mp4> <first frame> <end frame> <sounds.json> <out.mp4> [music dB under the voice, 10 = passes phone_mix]"""
import json, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[3]; RF = str(R / "node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"); import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()
vid, A, E, cues, out = sys.argv[1], int(sys.argv[2]) / 30, int(sys.argv[3]) / 30, sys.argv[4], sys.argv[5]; T = R / "out/asleep-first/mix"; T.mkdir(parents=True, exist_ok=True); L = E - A
run = lambda *c: subprocess.run([str(x) for x in c], check=True)
for src, dst in ((R / "audio/asleep-first/narration.wav", "voice.wav"), (R / "short Roblox story soundboard/knights_background.wav", "song.wav")): run(FF, "-v", "error", "-y", "-ss", f"{A:.4f}", "-t", f"{L:.4f}", "-i", src, T / dst)
(T / "words.json").write_text(json.dumps({"speech_end": L}))
run(sys.executable, R / "scripts/mix_audio.py", T / "voice.wav", T / "words.json", T / "mix.wav", "--music", T / "song.wav", "--sounds", cues, "--steady-bed", "--bed-db", *(sys.argv[6:7] or ["10"]), "--length", f"{L:.4f}", "--stems", T / "mix")
run(RF, "-v", "error", "-y", "-i", T / "mix.wav", "-c:a", "libfdk_aac", "-b:a", "256k", T / "snd.mp4")
run(FF, "-v", "error", "-y", "-i", vid, "-i", T / "snd.mp4", "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", out); print(out)
