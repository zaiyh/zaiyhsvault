"""Captions, sound cues and sounds.md for "My Dad Has Three Words Left": one word at a time from words.json.
usage: .venv\\Scripts\\python.exe projects/three-words/make_captions.py [frames]   377 = the first clip (s1-s11)"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; N = int(sys.argv[1]) if len(sys.argv) > 1 else 377
words = [w for w in json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig"))["words"] if round(w["t"] * FPS) < N - 3]
NAMES = {"Mum", "Mum's", "Dad", "Dad's", "Alfie"}
def bare(s): return re.sub(r"[^\w'\u2019-]", "", s).replace("\u2019", "'").strip("'")
def text(w, i):
    b = bare(w); own = b in ("Mum", "Dad", "Mum's", "Dad's") and i and bare(words[i - 1]["w"]).lower() in ("my", "your")      # "my dad", but "Dad's number"
    return b.lower() if own else b if b in NAMES or b == "I" or b.startswith("I'") else b.lower()
caps = [{"w": text(w["w"], i), "f": round(w["t"] * FPS)} for i, w in enumerate(words)]; caps[0]["f"] = min(caps[0]["f"], 2)
assert all(c["w"] for c in caps) and all(b["f"] - a["f"] >= 2 for a, b in zip(caps, caps[1:]))
dump = lambda n, d: json.dump(d, open(os.path.join(HERE, n), "w", encoding="utf8"), indent=0)
dump("captions.json", caps); dump("blender_final.json", {"frames": "blender/three-words", "count": N, "captions": caps, "audio": "audio/three-words.wav", "captionStyle": "oldsouls", "raised": []})
# every one is a thing on screen; no risers, whooshes or dings. (sound, seconds, dB, how, where and why)
S = [("wind_soft", 0, -4, {"dur": 8.46}, "s1-s8: the snowy street"), ("town_crowd", 2.13, -3, {"len": 1.24, "fade": .12}, "s3: chatter, cut dead when the old lady cannot speak"),
     ("baby_giggle", 4.35, 0, {"len": .8, "fade": .2}, "s5: the baby"), ("town_crowd", 5.33, -4, {"from": 2.0, "len": 1.9, "fade": .3}, "s6-s7: the street and the seller's crowd"), ("click", 7.85, 10, {}, "s8: the last digit drops"),
     ("pan_sizzle", 8.47, -8, {"len": 1.1, "fade": .2}, "s9: the pot"), ("clock_soft", 9.57, 0, {"len": 1.16, "fade": .1}, "s10: the silent table"),
     ("marker_write", 10.76, -2, {"len": .4, "fade": .1}, "s11: pencil mark one"), ("marker_write", 11.36, -2, {"len": .4, "fade": .1}, "s11: pencil mark two"), ("marker_write", 11.96, -2, {"len": .4, "fade": .1}, "s11: pencil mark three"),
     # s12-s15: the note and the school gate
     ("classroom_chatter", 12.57, -12, {"len": 2.4, "fade": .2}, "s12-s13: the school canteen, far off"), ("wind_soft", 15.03, -6, {"dur": 1.68}, "s14-s15: the school gate"), ("town_crowd", 15.03, -5, {"from": 5.0, "len": 1.68, "fade": .1}, "s14-s15: the other parents calling"),
     # s16-s23: the birthday. The room is quiet, so the chair is the loudest thing in it
     ("chair_scrape", 17.75, -1, {"len": .5, "fade": .1}, "s17: he stands up"), ("thud_pile", 18.09, -9, {}, "s17: the chair goes over"), ("clock_soft", 21.07, -1, {"len": 2.1, "fade": .15}, "s20-s22: nobody speaks"),
     ("candles_blow", 23.45, -9, {"len": .9, "fade": .3}, "s22: the candles die"), ("door_creak", 24.5, -5, {"len": .45, "fade": .12}, "s23: the back door"),
     # s24-s28: the lake
     ("wind_soft", 24.9, -1, {"dur": 7.8}, "s23-s28: the open lake"), ("footsteps_stairs", 26.87, -4, {"len": .95, "fade": .06}, "s25: two people running down the planks"),
     # s29-s34: a year beside a bed
     ("room_tone", 32.7, -8, {"dur": 9.07}, "s29-s34: the hospital room"), ("page_turn", 33.75, -2, {}, "s30: a page"), ("page_turn", 34.65, -3, {}, "s30: a page"), ("page_turn", 38.35, -3, {}, "s33: a page"), ("page_turn", 39.15, -4, {}, "s33: a page"),
     # s35-s41: the ice
     ("wind_soft", 41.77, -1, {"dur": 9.86}, "s35-s41: the open lake"), ("crystal_crack", 43.24, 3, {"len": .7, "fade": .3}, "s36: Crack."), ("crystal_crack", 44.4, -3, {"len": .9, "fade": .3}, "s37: the ice splits"), ("water_splash", 44.7, -5, {"len": 1.0, "fade": .4}, "s37: water comes through"),
     ("step_1", 46.75, 0, {}, "s39: one step"), ("step_3", 46.95, 0, {}, "s39: two steps"), ("thud_pile", 47.47, -2, {}, "s39: he lands flat"),
     ("click", 50.24, 6, {}, "s41: 3 to 2"), ("click", 50.64, 6, {}, "s41: 2 to 1"), ("click", 51.08, 9, {}, "s41: 1 to 0")]
S = [x for x in S if x[1] * FPS < N]; dump("sounds.json", [{"type": a, "t": t, "gain": g, **k} for a, t, g, k, _ in S])
C = json.load(open(os.path.join(HERE, "../../sfx/credits.json"), encoding="utf-8-sig")); C = C if isinstance(C, dict) else {c.get("name", c.get("file", "")).replace(".wav", ""): c for c in C}
def lic(n): c = C.get(n) or C.get(n + ".wav") or {}; c = c if isinstance(c, dict) else {"license": str(c)}; return c.get("license") or c.get("licence") or "NOT RECORDED", c.get("url") or c.get("source") or c.get("page") or "-"
rows = "".join("| %s | %s | %s | %s |\n" % (n, "; ".join(x[4] for x in S if x[0] == n), *lic(n)) for n in dict.fromkeys(x[0] for x in S))
open(os.path.join(HERE, "sounds.md"), "w", encoding="utf8", newline="\n").write("# Three Words: sounds and licences\n\nPicked by name and licence, not by ear. No risers, whooshes or dings.\n\n| Sound (`sfx/`) | Where | Licence | Source |\n|---|---|---|---|\n" + rows +
  "| knights_background (song) | whole video, under the voice | **unconfirmed: a cover of Fallen Down, claim risk** (zaiyh chose the song, 2026-12-29) | the user's soundboard |\n| voice | whole video | ElevenLabs, zaiyh's account | - |\n")
print(len(caps), "captions,", N, "frames:", " ".join(c["w"] for c in caps)); print(rows)
