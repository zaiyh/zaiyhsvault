"""Build projects/one-more-second/studio/S3Shots.lua (scene 3, s12-s22): the same parts as S2Shots, the shared helpers
of s2_body.lua (from "local O =" down to the bell), then s3_body.lua. usage: python projects/one-more-second/studio/build_s3.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
rd = lambda p: open(p, encoding="utf-8-sig").read()
head = rd(os.path.join(here, "OMSGateStills.lua")).split("---------------------------------------------------------------- sets")[0]
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
s2 = rd(os.path.join(here, "s2_body.lua"))
a = s2.index("local O = V(49000"); b = s2.index("-- the bell: ringing from wb")
src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua"))) + rd(os.path.join(here, "gait.lua"))
       + s2[a:b] + rd(os.path.join(here, "s3_body.lua")))
out = os.path.join(here, "S3Shots.lua")
open(out, "w", encoding="utf-8").write(src)
print("wrote", out, src.count("\n"), "lines")
