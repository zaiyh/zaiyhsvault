"""Captions for "Memory Shop": one word at a time (Old Souls style) from words.json.
Rules measured on the reference (src/remotion/Captions.tsx): lowercase also at sentence starts, no punctuation except
apostrophes, capitals only for "I" and names, sound-effect words in ALL CAPS ("Pop.", "Click.").
Writes projects/memory-shop/captions.json [{"w", "f"}] at 30 fps and blender_final.json (the props of the render):
the picture is all 2,097 frames, the black at the end included.
usage (studio folder): .venv\\Scripts\\python.exe projects/memory-shop/make_captions.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; TAIL = 0
D = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8-sig")); words = D["words"]
NAMES = {"Mum", "Dad", "Dad's", "Mr", "Dunn", "Dunn's", "Toby", "March"}   # "my mum" stays lowercase, as the script writes it
SFX = {"Clink", "Creak"}

def bare(spoken): return re.sub(r"[^\w'\u2019-]", "", spoken).replace("\u2019", "'")
starts = {0} | {i + 1 for i, w in enumerate(words) if re.search(r"[.!?\u2026][\"\u201d]?$", w["w"]) and bare(w["w"]) != "Mr"} | {i for i, w in enumerate(words) if w["w"][0] in "\"\u201c"}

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

count = 2097                                             # every recorded frame; s63 goes black by itself at 68.4 s
caps.append({"w": "", "f": round(68.39 * FPS)})           # the last word goes with the picture, not on the black
json.dump(caps, open(os.path.join(HERE, "captions.json"), "w", encoding="utf8"), indent=0)
# the note, the jar's name or his mouth is what these shots show: the word goes to the top, clear of it
RAISED = ["s5", "s18", "s20", "s63", "s42", "s44", "s45", "s50", "s56", "s57", "s59"]
CUTS = [(l.split()[0], int(l.split()[1])) for l in open(os.path.join(HERE, "..", "..", "out", "memory-shop", "all_cuts.txt")) if l.strip()]
raised = [[f, (CUTS + [("end", 2051)])[i + 1][1] - 1] for i, (c, f) in enumerate(CUTS) if c in RAISED]; assert len(raised) == len(RAISED)
json.dump({"frames": "blender/memory-shop", "count": count, "captions": caps, "audio": "audio/memory-shop.wav", "captionStyle": "oldsouls", "raised": raised},
          open(os.path.join(HERE, "blender_final.json"), "w", encoding="utf8"))
print(f"{len(caps) - 1} captions, {count} frames ({count / FPS:.2f} s); capitals: {', '.join(sorted({c['w'] for c in caps if c['w'] != c['w'].lower()}))}")
