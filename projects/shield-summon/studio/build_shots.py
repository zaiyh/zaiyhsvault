"""Build projects/shield-summon/studio/Shots.lua: the whole video. build_v1.py's head (GateStills rigs + faces) + the action
library (library/actions/R6Actions.lua) + v1_body.lua's shots s1-s11 + rest_body.lua's s12-s67 + v1_body's driver.
usage: python projects/shield-summon/studio/build_shots.py"""
import os, re, runpy
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
runpy.run_path(os.path.join(here, "build_v1.py"))   # refreshes V1Shots.lua: head + v1 body
v1 = open(os.path.join(here, "V1Shots.lua"), encoding="utf-8").read()
cut = "---------------------------------------------------------------- driver"
shots, driver = v1.split(cut)
shots, n = re.subn(r"local FPS, END = 30, 14\.07", "local FPS, END = 30, 94.78", shots); assert n == 1   # s67 hold 2.15 s after "Yes." (stage 8 ~2.5 s) but under the 3 s longest-shot limit
act = open(os.path.join(root, "library/actions/R6Actions.lua"), encoding="utf-8").read()
mark = "---------------------------------------------------------------- V1:"
i = shots.index(mark)
lib = "local Act = (function()\n" + act + "\nend)()\nAct.setClip(function(r, c, t) R.clip(r, c, t) end)\n\n"
rest = open(os.path.join(here, "rest_body.lua"), encoding="utf-8").read()
out = os.path.join(here, "Shots.lua")
open(out, "w", encoding="utf-8").write(shots[:i] + lib + shots[i:] + rest + "\n" + cut + driver)
print("wrote", out)
