"""The royals music bed (zaiyh, 2026-12-10): "Fallen Down" from the start, then zaiyh's violin track ("The Demand of Man")
from its beginning at shot 75 ("Our hut was burning", Ren sees the hut on fire) to the end. Each part is levelled to the
same loudness so mix_audio.py's --bed-db holds for both.
usage (studio folder): .venv/Scripts/python projects/royals/make_music.py  -> projects/royals/audio/music_bed.wav
then:  .venv/Scripts/python scripts/mix_audio.py projects/royals/audio/narration_fast.wav projects/royals/words.json public/audio/royals.wav
         --music projects/royals/audio/music_bed.wav --sounds projects/royals/sounds.json --sfx-dir sfx --bed-db 10 --tail 2.0"""
import json, os, subprocess, sys, wave
import numpy as np, imageio_ffmpeg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
import board_shots as BS
SR = 48000
FALLEN = os.path.join(ROOT, "..", "..", "undertale-fallen_down_but_more_comforting.wav")
VIOLIN = os.path.join(HERE, "audio", "music_suspense_tension.mp3")   # zaiyh 2026-12-11: leberch "suspense-tension" replaces "The Demand of Man" (kept in audio/)

def load(path):
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
rms = lambda x: float(np.sqrt((x[np.abs(x) > 1e-4] ** 2).mean() + 1e-12))

end = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["speech_end"] + 2.0   # = --tail 2.0
n = int(end * SR); cut = int(BS.timings()[74][0] * SR)          # shot 75 starts here
a = np.resize(load(FALLEN), cut); b = load(VIOLIN)[: n - cut]
assert len(b) == n - cut, "the violin track is shorter than the rest of the video"
a *= 0.25 / rms(a); b *= 0.25 / rms(b)
f = int(0.5 * SR); a[-f:] *= np.linspace(1, 0, f)                # Fallen Down eases out just before the fire
bed = np.concatenate([a, b]); bed /= max(1.0, np.abs(bed).max())
out = os.path.join(HERE, "audio", "music_bed.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bed * 32767).astype(np.int16).tobytes())
print(f"wrote {out}: {n / SR:.2f} s, violin from {cut / SR:.2f} s")
