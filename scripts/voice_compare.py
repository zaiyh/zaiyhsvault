"""Compares a narration's voice with a reference narration: pitch (median F0 over speech) and speed (words and syllables
per second of speech, and overall words per minute). Both need word times.
usage: python scripts/voice_compare.py <ref.wav> <ref_transcript.json> <ours.wav> <words.json>"""
import json, re, sys
import numpy as np, librosa

def syl(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    return max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e$", "", w)))) if w else 0

def words_of(path):
    j = json.load(open(path, encoding="utf8"))
    if isinstance(j, dict): return [(w["w"], w["t"]) for w in j["words"]]
    return [(w["w"], w["t"]) for seg in j for w in seg["words"]]

def measure(wav, wpath):
    ws = words_of(wpath); y, sr = librosa.load(wav, sr=16000, mono=True)
    f0, vo, _ = librosa.pyin(y, fmin=70, fmax=450, sr=sr, frame_length=1024)
    f0 = f0[vo & ~np.isnan(f0)]
    ts = [t for _, t in ws]; gaps = np.diff(ts)
    speech = float(np.sum(np.minimum(gaps, 0.6)))     # pauses longer than 0.6 s count as 0.6 (talking time, not silence)
    n = len(ws) - 1; s = sum(syl(w) for w, _ in ws[:-1])
    return {"median_hz": round(float(np.median(f0)), 1), "p10_p90_hz": [round(float(x), 1) for x in np.percentile(f0, [10, 90])],
            "words_per_s": round(n / speech, 2), "syll_per_s": round(s / speech, 2), "wpm_overall": round(60 * n / (ts[-1] - ts[0]), 1)}

r = measure(sys.argv[1], sys.argv[2]); o = measure(sys.argv[3], sys.argv[4])
print("ref ", r); print("ours", o)
print(f"pitch: shift ours by {12 * np.log2(r['median_hz'] / o['median_hz']):+.2f} semitones; "
      f"speed: ours x{r['syll_per_s'] / o['syll_per_s']:.3f} (syllables/s), x{r['wpm_overall'] / o['wpm_overall']:.3f} (overall wpm)")
