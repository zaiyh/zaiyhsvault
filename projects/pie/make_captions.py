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
S = [("chomp", .3, 9, {}), ("alarm_ring", 2.2, 2, {"len": 1.03, "fade": .08}), ("gulp", 3.72, 5, {}), ("click", 4.21, 21, {}), ("crowd_gasp", 4.44, 7, {"len": .5, "fade": .12}), ("pop_soft", 8.09, 9, {}), ("chomp", 8.87, 8, {}), ("plastic_snap", 9.57, 12, {}), ("door_creak", 10.25, 6, {"len": .9, "fade": .3}),
     # from s13 on: every one is a thing on screen. The last shot stays silent
     ("thud_pile", 14.77, -5, {}), ("duck_quack", 14.85, 2, {}), ("room_tone", 15.6, -3, {"dur": 5.45}), ("metal_clatter", 17.1, -1, {"len": .8, "fade": .2}), ("page_turn", 18.95, 4, {}), ("dog_bark", 22.05, 2, {"len": .4, "fade": .1}), ("chomp", 22.45, 2, {}),
     ("door_creak", 23.15, 2, {"len": .8, "fade": .3}), ("chomp", 25.77, 6, {}), ("engine_idle", 26.5, -3, {"dur": 3.3}), ("rain_light", 26.5, -2, {"dur": 10.7}), ("wipers", 26.6, -6, {"from": 3.0, "len": 1.0, "fade": .2}), ("tire_skid", 29.2, -2, {"len": .62, "fade": .05}), ("book_thud", 29.81, 14, {}),
     ("button_ping", 33.0, 6, {}), ("clock_tick", 35.35, 0, {"len": 1.8, "fade": .2}), ("whistle_man", 37.3, 1, {}), ("whistle_man", 39.75, -3, {"len": 1.6, "fade": .15}), ("kibble_rattle", 41.5, -3, {"len": .9, "fade": .3}), ("chair_scrape", 44.4, -4, {"len": .5, "fade": .15})]
S = [x for x in S if x[1] * FPS < N]
dump("sounds.json", [{"type": a, "t": t, "gain": g, **k} for a, t, g, k in S])
print(len(caps), "captions,", N, "frames:", " ".join(c["w"] for c in caps))
