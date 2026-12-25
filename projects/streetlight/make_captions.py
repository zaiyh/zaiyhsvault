"""Captions for "Streetlight": one word at a time (Old Souls style) from words.json.
Rules measured on the reference (src/remotion/Captions.tsx): lowercase also at sentence starts, no punctuation except
apostrophes, capitals only for "I" and names, sound-effect words in ALL CAPS ("Pop.", "Click.").
Writes projects/streetlight/captions.json [{"w", "f"}] at 30 fps and blender_final.json (the props of the render):
the picture is the 2,116 recorded frames plus TAIL black frames (the plan's 1.5 s of black after the pull).
usage (studio folder): .venv\\Scripts\\python.exe projects/streetlight/make_captions.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; TAIL = 45
D = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig")); words = D["words"]
NAMES = {"Mum", "Mum's", "Mr", "Pike", "Pike's"}          # "my mum" stays lowercase, as the script writes it
SFX = {"Pop", "Click"}

def bare(spoken): return re.sub(r"[^\w'\u2019-]", "", spoken).replace("\u2019", "'")
starts = {0} | {i + 1 for i, w in enumerate(words) if re.search(r"[.!?\u2026][\"\u201d]?$", w["w"]) and bare(w["w"]) != "Mr"}

def text(i):
    b = bare(words[i]["w"])
    if b in SFX: return b.upper()
    if b in NAMES or b == "I" or b.startswith("I'"): return b
    return b.lower() if i in starts else b

caps = [{"w": text(i), "f": round(w["t"] * FPS)} for i, w in enumerate(words) if text(i)]
caps[0]["f"] = min(caps[0]["f"], 2)                       # nothing blank at the start

# self-checks: every spoken word once and in order, frames only forward, no word shown for under 2 frames,
# and no capital left that is not a name, I or a sound word
assert len(caps) == len(words)
assert all(a["f"] < b["f"] for a, b in zip(caps, caps[1:])), [(a, b) for a, b in zip(caps, caps[1:]) if a["f"] >= b["f"]]
short = [(a["w"], b["f"] - a["f"]) for a, b in zip(caps, caps[1:]) if b["f"] - a["f"] < 2]
assert not short, short
odd = sorted({c["w"] for c in caps if c["w"] != c["w"].lower() and c["w"] not in NAMES and c["w"].upper() != c["w"] and not c["w"].startswith("I")})
assert not odd, odd

count = round(D["speech_end"] * FPS) + TAIL               # 2,116 frames of picture + 45 of black
caps.append({"w": "", "f": count - TAIL})                 # the last word goes with the picture: it stood on the black for 1.5 s
json.dump(caps, open(os.path.join(HERE, "captions.json"), "w", encoding="utf8"), indent=0)
json.dump({"frames": "blender/streetlight", "count": count, "captions": caps, "audio": "audio/streetlight.wav", "captionStyle": "oldsouls"},
          open(os.path.join(HERE, "blender_final.json"), "w", encoding="utf8"))
print(f"{len(caps) - 1} captions, {count} frames ({count / FPS:.2f} s); capitals: {', '.join(sorted({c['w'] for c in caps if c['w'] != c['w'].lower()}))}")
