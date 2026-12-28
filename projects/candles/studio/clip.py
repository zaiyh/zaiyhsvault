"""Candles: graded frames of the first scene + voice + effects + the song -> a clip. Song: the upbeat One More Second song, as in Class Photo (zaiyh 2026-12-28: "Use the same music as the last video"; his right to use it: 2026-12-27).
usage: clip.py <graded dir> <out.mp4>     frame n is n / 30 s, the voice's own clock; "sound" as the only argument makes just the wav"""
import glob, json, os, subprocess, sys, wave
import numpy as np, imageio_ffmpeg
O = "out/candles/v1/"; os.makedirs(O, exist_ok=True); FF = imageio_ffmpeg.get_ffmpeg_exe(); END = float(os.environ.get("CLIP_END", 13.3))
cues = [c for c in json.load(open("projects/candles/sounds.json")) if c["t"] < END - .3 and abs(c["t"] - 7.647) > .01]   # 7.647 was Gran sitting down: she stands in this staging
json.dump(cues, open(O + "sounds.json", "w"))
subprocess.run([sys.executable, "scripts/mix_audio.py", "audio/candles/narration.wav", "projects/candles/words.json", O + "all.wav", "--music", "audio/one-more-second/music_upbeat_beginning.m4a", "--bed-db", os.environ.get("BED", "5"), "--sounds", O + "sounds.json", "--stems", O + "stem"] + (["--tail", "%.3f" % (END - 39.491)] if END > 40 else []), check=True)
def load(n):
    w = wave.open(O + n); assert w.getsampwidth() == 2; return w.getframerate(), np.frombuffer(w.readframes(int(END * w.getframerate())), np.int16).reshape(-1, w.getnchannels()).astype(np.float32)
sr, x = load("stem_voice.wav"); x = x + load("stem_fx.wav")[1] + load("stem_music.wav")[1]; ch = x.shape[1]; f = int(.12 * sr); x[-f:] *= np.linspace(1, 0, f)[:, None]; x *= min(1, 19500 / abs(x).max())
with wave.open(O + "clip.wav", "wb") as v: v.setnchannels(ch); v.setsampwidth(2); v.setframerate(sr); v.writeframes(x.astype(np.int16).tobytes())
print("sound %.2f s, peak %.2f" % (len(x) / sr, abs(x).max() / 32768))
if sys.argv[1] != "sound":
    ns = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(sys.argv[1] + "/[0-9]*.jpg")); assert ns == list(range(len(ns))), "frames missing"
    w = len(os.path.basename(glob.glob(sys.argv[1] + "/[0-9]*.jpg")[0])) - 4
    subprocess.run([os.path.abspath("node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"), "-v", "error", "-y", "-i", O + "clip.wav", "-c:a", "libfdk_aac", "-b:a", "192k", O + "clip_sound.mp4"], check=True)   # ffmpeg's own aac adds short glitches (sound_match)
    subprocess.run([FF, "-v", "error", "-y", "-framerate", "30", "-i", f"{sys.argv[1]}/%0{w}d.jpg", "-i", O + "clip_sound.mp4", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-vf", ("fade=t=out:st=%.2f:d=0.35," % (END - .35) if END > 40 else "") + "scale=out_color_matrix=bt709:out_range=tv", "-c:a", "copy", "-movflags", "+faststart", sys.argv[2]], check=True); print(sys.argv[2], len(ns), "frames")
