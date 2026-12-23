"""Build projects/one-more-second/studio/S2Shots.lua: OMSGateStills.lua helpers (above its "sets" section) + OSCam +
R6Actions (inlined) + the V1 shot list in s2_body.lua. usage: python projects/one-more-second/studio/build_s2.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
rd = lambda p: open(p, encoding="utf-8-sig").read()
head = rd(os.path.join(here, "OMSGateStills.lua")).split("---------------------------------------------------------------- sets")[0]
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua"))) + rd(os.path.join(here, "gait.lua"))
       + rd(os.path.join(here, "s2_body.lua")))
out = os.path.join(here, "S2Shots.lua")
open(out, "w", encoding="utf-8").write(src)
print("wrote", out, src.count("\n"), "lines")

