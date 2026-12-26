"""The voice waits after "Mine." (plan row s28): 0.4 s more of the pause that is already there. in.wav in.json out.wav out.json"""
import json, sys, wave, numpy as np
i, ij, o, oj = sys.argv[1:5]; HOLD = 0.4
w = wave.open(i); p = w.getparams(); a = np.frombuffer(w.readframes(p.nframes), np.int16).reshape(-1, p.nchannels); J = json.load(open(ij, encoding="utf-8")); W = J["words"]
k = next(n for n, x in enumerate(W) if x["w"] == "Mine."); g0, g1 = W[k]["end"], W[k + 1]["t"]; mid = int((g0 + g1) / 2 * p.framerate); n = int(HOLD * p.framerate)
q = int(0.06 * p.framerate); quiet = a[mid - q:mid + q]; fill = np.concatenate([quiet, quiet[::-1]] * (n // (4 * q) + 1))[:n]
w = wave.open(o, "wb"); w.setparams(p); w.writeframes(np.concatenate([a[:mid], fill, a[mid:]]).tobytes()); w.close()
for x in W[k + 1:]: x["t"] = round(x["t"] + HOLD, 3); x["end"] = round(x["end"] + HOLD, 3)
J["speech_end"] = round(J["speech_end"] + HOLD, 3); json.dump(J, open(oj, "w", encoding="utf-8"), indent=1); print("gap after Mine. was", round(g1 - g0, 2), "ends", J["speech_end"])
