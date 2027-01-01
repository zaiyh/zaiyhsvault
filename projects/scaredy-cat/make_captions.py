"""Captions for "Scaredy-Cat": one word at a time (Old Souls style) from words.json, rules as projects/memory-shop/make_captions.py.
usage: .venv\\Scripts\\python.exe projects/scaredy-cat/make_captions.py [frames]   341 = the first clip (s1-s8). Writes captions.json and blender_final.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; N = int(sys.argv[1]) if len(sys.argv) > 1 else 341
words = [w for w in json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig"))["words"] if round(w["t"] * FPS) < N]
NAMES = {"Mr", "Pell", "June", "Wren", "Mum", "Gran"}
def bare(s): return re.sub(r"[^\w'\u2019-]", "", s).replace("\u2019", "'").strip("'")
def text(w): b = bare(w); return b if b in NAMES or b == "I" or b.startswith("I'") else b.lower()
caps = [{"w": text(w["w"]), "f": round(w["t"] * FPS)} for w in words]; caps[0]["f"] = min(caps[0]["f"], 2)

assert all(c["w"] for c in caps) and all(b["f"] - a["f"] >= 2 for a, b in zip(caps, caps[1:]))
json.dump(caps, open(os.path.join(HERE, "captions.json"), "w", encoding="utf8"), indent=0)
# the word moves to the top where the usual spot covers his face (s95, s96: he is carried low) or the WREN + ME tag (s102)
sys.path.insert(0, os.path.join(HERE, "studio")); from scenes import LEN
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = [n, n + v - 1]; n += v
json.dump({"frames": "blender/scaredy-cat", "count": N, "captions": caps, "audio": "audio/scaredy-cat.wav", "captionStyle": "oldsouls", "raised": [AT[k] for k in ("s95", "s96", "s102") if AT[k][1] < N]}, open(os.path.join(HERE, "blender_final.json"), "w", encoding="utf8"))
print(len(caps), "captions,", N, "frames; capitals:", ", ".join(sorted({c["w"] for c in caps if c["w"] != c["w"].lower()})))
