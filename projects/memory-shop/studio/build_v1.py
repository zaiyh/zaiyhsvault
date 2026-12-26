"""Build V1Shots.lua: head.lua + OSCam + R6Actions + Streetlight's gait + v1_body.lua (one file, so the recorder needs no other module)."""
import os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
rd = lambda p: open(p, encoding="utf-8-sig").read()
inline = lambda n, s: f"local {n} = (function()\n{s}\nend)()\n"
src = (rd(os.path.join(here, "head.lua")) + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua")))
       + rd(os.path.join(root, "projects/streetlight/studio/gait.lua")) + "\n" + rd(os.path.join(here, "v1_body.lua")))
open(os.path.join(here, "V1Shots.lua"), "w", encoding="utf-8", newline="\n").write(src); print("lines", src.count("\n"))
