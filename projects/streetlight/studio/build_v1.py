"""Build projects/streetlight/studio/V1Shots.lua: SLGateStills.lua helpers (above its sets) + OSCam + R6Actions (inlined)
+ gait.lua + the V1 shot list in v1_body.lua. usage: python projects/streetlight/studio/build_v1.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
rd = lambda p: open(p, encoding="utf-8-sig").read()
head = rd(os.path.join(here, "SLGateStills.lua")).split("local VF = 44")[0]
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua"))) + rd(os.path.join(here, "gait.lua"))
       + rd(os.path.join(here, "v1_body.lua")))
out = os.path.join(here, "V1Shots.lua")
open(out, "w", encoding="utf-8", newline="\n").write(src)
print("wrote", out, src.count("\n"), "lines")
