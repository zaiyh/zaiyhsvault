"""Captions for "Family Always Knocks Three Times": one word at a time (Old Souls style), rules as projects/scaredy-cat/make_captions.py.
usage: .venv\\Scripts\\python.exe projects/three-knocks/make_captions.py [frames]   386 = the first clip (s1-s10). Writes captions.json, blender_final.json and words_mix.json (for mix_audio.py)."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); FPS = 30; N = int(sys.argv[1]) if len(sys.argv) > 1 else 386
words = [w for w in json.load(open(os.path.join(H, "words.json"), encoding="utf-8-sig"))["words"] if round(w["t"] * FPS) < N]
NAMES = {"June", "Mum", "Dad", "Gran"}
def text(w): b = re.sub(r"[^\w'’-]", "", w).replace("’", "'").strip("'"); return b if re.sub(r"'s$", "", b) in NAMES or b == "I" or b.startswith("I'") else b.lower()
caps = [{"w": text(w["w"]), "f": round(w["t"] * FPS)} for w in words]; caps[0]["f"] = 2
assert all(c["w"] for c in caps) and all(b["f"] - a["f"] >= 2 for a, b in zip(caps, caps[1:]))
J = lambda n, o: json.dump(o, open(os.path.join(H, n), "w", encoding="utf8"), indent=0)
J("captions.json", caps); J("words_mix.json", {"speech_end": N / FPS, "words": words})
# raised: s1 (the usual spot is on her face at the door) and s7, where the usual spot is on the teacher's teeth: the word goes on the sky; s22 (on the crown), s51 (on her tears) to s53 (on the grin), s52 with them so the word does not jump
J("blender_final.json", {"frames": "blender/three-knocks", "count": N, "captions": caps, "audio": "audio/three-knocks.wav", "captionStyle": "oldsouls", "raised": [[0, 34], [233, 266], [849, 891], [2069, 2218]]})
print(len(caps), "captions,", N, "frames:", " ".join(c["w"] for c in caps))
