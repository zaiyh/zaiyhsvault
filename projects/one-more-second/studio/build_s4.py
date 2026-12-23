"""Build projects/one-more-second/studio/S4Shots.lua (scene 4, s23-s33, the street again): the same head as the other
shot files, then the V1 street helpers out of v1_body.lua (everything above its cameras; V1's clock renamed to VCUTS /
VEND and its props folder to ShotProps4, which the corridor scenes never clear), then s4_body.lua.
Also writes out/one-more-second/s4_cuts.txt for video_check. usage: python projects/one-more-second/studio/build_s4.py"""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
rd = lambda p: open(p, encoding="utf-8-sig").read()
head = rd(os.path.join(here, "OMSGateStills.lua")).split("---------------------------------------------------------------- sets")[0]
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
v1 = rd(os.path.join(here, "v1_body.lua"))
v1 = v1[:v1.index("---------------------------------------------------------------- cameras")]
v1 = re.sub(r"\bCUTS\b", "VCUTS", v1); v1 = re.sub(r"\bEND\b", "VEND", v1)
assert v1.count('"ShotProps"') == 2; v1 = v1.replace('"ShotProps"', '"ShotProps4"')
body = rd(os.path.join(here, "s4_body.lua"))
src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua"))) + rd(os.path.join(here, "gait.lua"))
       + v1 + body)
out = os.path.join(here, "S4Shots.lua")
open(out, "w", encoding="utf-8").write(src)
cuts = [float(x) for x in re.search(r"local CUTS = \{([^}]*)\}", body).group(1).split(",")]
names = re.findall(r'^shot\(\d+, "(s\d+)', body, re.M)
os.makedirs(os.path.join(root, "out", "one-more-second"), exist_ok=True)
open(os.path.join(root, "out", "one-more-second", "s4_cuts.txt"), "w", encoding="ascii").write("\n".join(f"{n} {round((c - cuts[0]) * 30)}" for n, c in zip(names, cuts)) + "\n")
print("wrote", out, src.count("\n"), "lines,", round((cuts[-1] - cuts[0]) * 30), "frames")
