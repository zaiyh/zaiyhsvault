"""Paper timing before there is a voice: writes words.json at 205 words a minute with pauses at the full stops. Replaced by the real one."""
import json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
if os.path.exists("words.json") and not json.load(open("words.json", encoding="utf-8")).get("paper"): raise SystemExit("words.json is from the real voice: not touched")
ws = open("script.txt", encoding="utf-8").read().split(); total = len(ws) / 205 * 60
syl = lambda w: max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e$", "", w.lower().replace("-", " ")))))
gap = [0.30 if re.search(r"[.!?]\"?$", w) else 0.12 if re.search(r",\"?$", w) else 0 for w in ws]; gap[-1] = 0
gap[max(i for i, w in enumerate(ws) if w == "candle.")] = 1.4   # the voice waits after the twist (stage 5: hold the story-turning line)
raw = [0.6 + syl(w) for w in ws]; k = (total - 0.3 - sum(gap) + 1.1) / sum(raw)
t, out = 0.3, []
for w, r, g in zip(ws, raw, gap): out.append({"w": w, "t": round(t, 3), "end": round(t + r * k, 3)}); t += r * k + g
json.dump({"paper": True, "speech_end": round(out[-1]["end"], 3), "words": out}, open("words.json", "w", encoding="utf-8"), indent=1)
print(len(ws), "words, ends", out[-1]["end"])
