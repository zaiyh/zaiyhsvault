"""Speed up a voice-over everywhere except one section, which keeps its own (slower) speed and longer pauses.
Runs speed_up_voice.py on three parts of the RAW read (before / section / after) and joins them with words re-timed.
usage: slow_section.py raw.wav raw_words.json out.wav out_words.json FIRST_WORD_INDEX LAST_WORD_INDEX
       [speed 1.12] [keep 0.18] [section_speed 1.0] [section_keep 0.4]
Word indexes are 0-based positions in raw_words.json (the section includes both)."""
import sys, json, subprocess, os, tempfile, wave, numpy as np
raw, wj, out, wout, i0, i1 = sys.argv[1:7]; i0, i1 = int(i0), int(i1)
speed, keep, sspeed, skeep = (list(map(float, sys.argv[7:11])) + [1.12, 0.18, 1.0, 0.4][len(sys.argv[7:11]):])
sr = 48000; here = os.path.dirname(os.path.abspath(__file__))
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                                 capture_output=True, check=True).stdout, np.int16)
J = json.load(open(wj, encoding="utf-8")); W = J["words"]
cut_a = (W[i0 - 1]["end"] + W[i0]["t"]) / 2 if i0 > 0 else 0.0          # middle of the gap before the section
cut_b = (W[i1]["end"] + W[i1 + 1]["t"]) / 2 if i1 + 1 < len(W) else len(a) / sr
parts = [(0.0, cut_a, W[:i0], speed, keep), (cut_a, cut_b, W[i0:i1 + 1], sspeed, skeep),
         (cut_b, len(a) / sr, W[i1 + 1:], speed, keep)]
tmp = tempfile.mkdtemp(); audio, words, off = [], [], 0.0
for k, (t0, t1, ws, sp, kp) in enumerate(parts):
    if not ws: continue
    pw, pj, ow, oj = (os.path.join(tmp, f"{k}{s}") for s in ("in.wav", "in.json", "out.wav", "out.json"))
    w = wave.open(pw, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(a[int(t0 * sr):int(t1 * sr)].tobytes()); w.close()
    json.dump({"speech_end": ws[-1]["end"] - t0, "words": [{**x, "t": x["t"] - t0, "end": x["end"] - t0} for x in ws]},
              open(pj, "w", encoding="utf-8"))
    subprocess.run([sys.executable, os.path.join(here, "speed_up_voice.py"), pw, pj, ow, oj, str(sp), str(kp),
                    "0.3", str(min(1.2, sp))], check=True)   # last sentence never faster than its part (2026-12-25: 1.2 rushed closing lines)
    seg = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", ow, "-f", "s16le", "-"], capture_output=True,
                                       check=True).stdout, np.int16)
    words += [{**x, "t": round(x["t"] + off, 3), "end": round(x["end"] + off, 3)} for x in json.load(open(oj))["words"]]
    audio.append(seg); off += len(seg) / sr
o = np.concatenate(audio)
w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(o.tobytes()); w.close()
J["words"] = words; J["speech_end"] = words[-1]["end"]
json.dump(J, open(wout, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sec = [x for x in words[i0:i1 + 1]]
print(f"{off:.1f} s total, {len(words) / J['speech_end'] * 60:.0f} wpm overall; section {sec[0]['t']:.2f}-{sec[-1]['end']:.2f} s, "
      f"{len(sec) / (sec[-1]['end'] - sec[0]['t']) * 60:.0f} wpm")
