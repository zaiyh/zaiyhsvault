"""Captions for "Shield Summon" (one word at a time, Old Souls style) from words.json, the same rules as scripts/build-video.ts (the last video's captions):
phrases of up to 3 words and 14 letters, shown whole from their first word's frame, broken after punctuation and at
pauses over 0.25 s, never ending on "the", "a"...; the script's own capitals (a sentence's first word lowered unless it is a name). Writes projects/shield-summon/captions.json: [{"w": text, "f": frame}] at 30 fps.
usage (studio folder): python projects/shield-summon/make_captions.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
words = json.load(open(os.path.join(HERE, "words.json")))["words"]
script = open(os.path.join(HERE, "script.txt"), encoding="utf8").read()
# words.json holds the script's own words (same order, same capitals): keep the script's case, but lower a sentence's
# first word unless it is also written with a capital mid-sentence somewhere (a name, Gray, Mom...) or is I
def bare(spoken): return re.sub(r"[^\w'\u2019-]", "", spoken).replace("\u2019", "'")
starts = {0} | {i + 1 for i, w in enumerate(words) if re.search(r"[.!?\u2026][\"\u201d]?$", w["w"])}
names = {bare(w["w"]) for i, w in enumerate(words) if i not in starts and bare(w["w"])[:1].isupper()}

def text(i):
    b = bare(words[i]["w"])
    if i not in starts or b in names or b == "I" or b.startswith("I'"): return b
    return b.lower()
GLUE = re.compile(r"^(a|an|the|and|to|in|of|on|at|my|his|her|with|into|up|i)$", re.I)
caps, phrase, f0 = [], [], 0
for i, w in enumerate(words):
    c = text(i)
    if not c: continue
    if not phrase: f0 = round(w["t"] * FPS)
    phrase.append(c); nxt = words[i + 1] if i + 1 < len(words) else None; t = " ".join(phrase)
    glue = bool(GLUE.match(c)) and len(phrase) < 4
    if (not nxt or re.search(r"[.,!?;:\u2026\"]$", w["w"]) or nxt["t"] - w["end"] > 0.25 or True
            or len(t + " " + text(i + 1)) > 14):
        caps.append({"w": t, "f": f0}); phrase = []
if caps and caps[0]["f"] > 0: caps[0]["f"] = min(caps[0]["f"], 2)   # nothing blank at the start

# self-check: every spoken word is shown once, in order, and frames never go backwards
assert " ".join(c["w"] for c in caps).split() == [x for x in (text(i) for i in range(len(words))) if x]
assert all(a["f"] <= b["f"] for a, b in zip(caps, caps[1:]))
json.dump(caps, open(os.path.join(HERE, "captions.json"), "w"), indent=0)
print(f"{len(caps)} captions, {len(words)} words; names: {', '.join(sorted(names))}")

