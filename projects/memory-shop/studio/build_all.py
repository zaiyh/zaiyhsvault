"""Build AllShots.lua (s1-s63): head + OSCam + R6Actions + gait + v1_body (approved, unchanged up to its driver) + rest_body.
Cut times come from words.json through the shot table; s4 keeps V1's early cut."""
import os, re, json
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", "..")); pj = os.path.join(here, "..")
rd = lambda p: open(p, encoding="utf-8-sig").read()
inline = lambda n, s: f"local {n} = (function()\n{s}\nend)()\n"
words = json.load(open(os.path.join(pj, "words.json"), encoding="utf-8"))["words"]; n = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
cuts, i = [], 0
for l in open(os.path.join(pj, "shots.md"), encoding="utf-8"):
    if not re.match(r"\| s\d+ \|", l): continue
    txt = n(l.split("|")[2].replace("-", "")); cuts.append(words[i]["t"]); a = ""
    while a != txt: a += n(words[i]["w"].replace("-", "")); i += 1
v1 = rd(os.path.join(here, "v1_body.lua")); old = [float(x) for x in re.search(r"CUTS = 30, \{ (.*?) \}", v1).group(1).split(",")]
cuts = old + [round(c, 2) for c in cuts[6:]] + [69.9]; assert len(cuts) == 64 and i == len(words)
v1 = re.sub(r"CUTS = 30, \{ .*? \}", "CUTS = 30, { " + ", ".join(map(str, cuts)) + " }", v1); v1 = v1[:v1.index("-" * 64 + " driver")]
src = (rd(os.path.join(here, "head.lua")) + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua")))
       + rd(os.path.join(root, "projects/streetlight/studio/gait.lua")) + "\n" + v1 + rd(os.path.join(here, "rest_body.lua")))
open(os.path.join(here, "AllShots.lua"), "w", encoding="utf-8", newline="\n").write(src); print("lines", src.count("\n"), "chars", len(src))
