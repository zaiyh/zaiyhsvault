"""Insert silence into a narration before chosen words, so a rushed beat can breathe, and shift words.json to match.
usage: python add_pauses.py <project dir> <word index>:<seconds> [...]
The first run keeps the originals as audio/narration_raw.wav and words_raw.json; every run starts from those, so
running it again with new numbers replaces the old pauses instead of stacking them. Silence goes in the middle of
the gap between the previous word's end and the chosen word's start."""
import json, os, shutil, subprocess, sys, wave
import numpy as np, imageio_ffmpeg

proj, specs = sys.argv[1], sys.argv[2:]
wav, raw_wav = os.path.join(proj, "audio", "narration.wav"), os.path.join(proj, "audio", "narration_raw.wav")
wj, raw_wj = os.path.join(proj, "words.json"), os.path.join(proj, "words_raw.json")
if not os.path.exists(raw_wav): shutil.copy(wav, raw_wav)
if not os.path.exists(raw_wj): shutil.copy(wj, raw_wj)

SR = 48000
x = np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", raw_wav, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                                 capture_output=True, check=True).stdout, np.int16)
data = json.load(open(raw_wj, encoding="utf-8")); words = data["words"]
ins = sorted((int(i), float(s)) for i, s in (p.split(":") for p in specs))
pieces, last, shift = [], 0, 0.0
for i, sec in ins:
    assert 0 < i < len(words) and sec > 0, (i, sec)
    cut = (words[i - 1]["end"] + words[i]["t"]) / 2; c = int(cut * SR)
    pieces += [x[last:c], np.zeros(int(sec * SR), np.int16)]; last = c
    print(f"+{sec:.2f} s before word {i} '{words[i]['w']}' (at {cut:.2f} s in the original)")
pieces.append(x[last:])
add = dict(ins); total = 0.0
for i, w in enumerate(words):
    total += add.get(i, 0.0); w["t"] = round(w["t"] + total, 3); w["end"] = round(w["end"] + total, 3)
data["speech_end"] = round(data["speech_end"] + total, 3)
y = np.concatenate(pieces)
assert abs(len(y) / SR - (len(x) / SR + total)) < 0.01   # self-check: the audio grew by exactly the pauses
with wave.open(wav, "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(y.tobytes())
json.dump(data, open(wj, "w", encoding="utf-8"), indent=1)
print(f"narration {len(x) / SR:.2f} -> {len(y) / SR:.2f} s; words.json shifted")
