"""Captions and sound cues for "Never Eat A Pie With No Name": one word at a time from words.json.
usage: .venv\\Scripts\\python.exe projects/pie/make_captions.py [frames]   386 = the first clip (s1-s12). Writes captions.json, blender_final.json and sounds.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; N = int(sys.argv[1]) if len(sys.argv) > 1 else 386
words = [w for w in json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig"))["words"] if round(w["t"] * FPS) < N]
NAMES = {"Mr", "Finch", "Miss", "Bell", "Bell's", "Biscuit", "Biscuit's", "Dad", "Dad's"}
def bare(s): return re.sub(r"[^\w'\u2019-]", "", s).replace("\u2019", "'").strip("'")
def text(w): b = bare(w); return "Mr." if b == "Mr" else b if b in NAMES or b == "I" or b.startswith("I'") else b.lower()
caps = [{"w": text(w["w"]), "f": round(w["t"] * FPS)} for w in words]; caps[0]["f"] = min(caps[0]["f"], 2)
assert all(c["w"] for c in caps) and all(b["f"] - a["f"] >= 2 for a, b in zip(caps, caps[1:]))
dump = lambda n, d: json.dump(d, open(os.path.join(HERE, n), "w", encoding="utf8"), indent=0)
dump("captions.json", caps); dump("blender_final.json", {"frames": "blender/pie", "count": N, "captions": caps, "audio": "audio/pie.wav", "captionStyle": "oldsouls", "raised": []})
S = [("chomp", .3, 9, {}), ("alarm_ring", 2.2, 2, {"len": 1.03, "fade": .08}), ("gulp", 3.72, 5, {}), ("click", 4.21, 21, {}), ("crowd_gasp", 4.44, 7, {"len": .5, "fade": .12}), ("pop_soft", 8.09, 9, {}), ("chomp", 8.87, 8, {}), ("plastic_snap", 9.57, 12, {}), ("door_creak", 10.25, 6, {"len": .9, "fade": .3})]
dump("sounds.json", [{"type": a, "t": t, "gain": g, **k} for a, t, g, k in S])
print(len(caps), "captions,", N, "frames:", " ".join(c["w"] for c in caps))
