"""Captions for "My Dad Is The Monster": one word at a time (Old Souls style) from words.json, rules as projects/memory-shop/make_captions.py.
usage: .venv\\Scripts\\python.exe projects/monster-dad/make_captions.py [frames]   393 = the first clip (s1-s10). Writes captions.json and blender_final.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; N = int(sys.argv[1]) if len(sys.argv) > 1 else 393
words = [w for w in json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig"))["words"] if round(w["t"] * FPS) < N]
NAMES = {"Mum", "Dad", "Dad's", "Friday", "Fridays", "Captain", "Bolt", "Bolt's", "Uncle", "Ray", "Ray's"}
def bare(s): return re.sub(r"[^\w'\u2019-]", "", s).replace("\u2019", "'").strip("'")
def text(w): b = bare(w); return b if b in NAMES or b == "I" or b.startswith("I'") else b.lower()
caps = [{"w": text(w["w"]), "f": round(w["t"] * FPS)} for w in words]; caps[0]["f"] = min(caps[0]["f"], 2)
for c in caps:
    if c["w"] == "and" and c["f"] == 759: c["f"] = 756      # the word list puts this "and" at 25.30; in the sound it starts at 25.20
assert all(c["w"] for c in caps) and all(b["f"] - a["f"] >= 2 for a, b in zip(caps, caps[1:]))
json.dump(caps, open(os.path.join(HERE, "captions.json"), "w", encoding="utf8"), indent=0)
json.dump({"frames": "blender/monster-dad", "count": N, "captions": caps, "audio": "audio/monster-dad.wav", "captionStyle": "oldsouls", "raised": []}, open(os.path.join(HERE, "blender_final.json"), "w", encoding="utf8"))
print(len(caps), "captions,", N, "frames; capitals:", ", ".join(sorted({c["w"] for c in caps if c["w"] != c["w"].lower()})))
