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
     ("marker_write", 10.76, -2, {"len": .4, "fade": .1}, "s11: pencil mark one"), ("marker_write", 11.36, -2, {"len": .4, "fade": .1}, "s11: pencil mark two"), ("marker_write", 11.96, -2, {"len": .4, "fade": .1}, "s11: pencil mark three")]
S = [x for x in S if x[1] * FPS < N]; dump("sounds.json", [{"type": a, "t": t, "gain": g, **k} for a, t, g, k, _ in S])
C = json.load(open(os.path.join(HERE, "../../sfx/credits.json"), encoding="utf-8-sig")); C = C if isinstance(C, dict) else {c.get("name", c.get("file", "")).replace(".wav", ""): c for c in C}
def lic(n): c = C.get(n) or C.get(n + ".wav") or {}; c = c if isinstance(c, dict) else {"license": str(c)}; return c.get("license") or c.get("licence") or "NOT RECORDED", c.get("url") or c.get("source") or c.get("page") or "-"
rows = "".join("| %s | %s | %s | %s |\n" % (n, "; ".join(x[4] for x in S if x[0] == n), *lic(n)) for n in dict.fromkeys(x[0] for x in S))
open(os.path.join(HERE, "sounds.md"), "w", encoding="utf8", newline="\n").write("# Three Words: sounds and licences\n\nPicked by name and licence, not by ear. No risers, whooshes or dings.\n\n| Sound (`sfx/`) | Where | Licence | Source |\n|---|---|---|---|\n" + rows +
  "| knights_background (song) | whole video, under the voice | **unconfirmed: a cover of Fallen Down, claim risk** (zaiyh chose the song, 2026-12-29) | the user's soundboard |\n| voice | whole video | ElevenLabs, zaiyh's account | - |\n")
print(len(caps), "captions,", N, "frames:", " ".join(c["w"] for c in caps)); print(rows)
