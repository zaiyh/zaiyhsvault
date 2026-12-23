"""Build one house scene's shot file, S<n>Shots.lua (scene 5 entry s34-s40, 6 hall s41-s45, 7 storage s46-s52,
8 the Man s53-s59): the shot-file head, OSCam, Act, gait, the One More Second faces out of ids.json, house_head.lua,
then s<n>_body.lua. Also writes out/one-more-second/s<n>_cuts.txt for video_check.
usage: python projects/one-more-second/studio/build_house.py 5"""
import os, re, sys, json
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
rd = lambda p: open(p, encoding="utf-8-sig").read()


def build(n):
    head = rd(os.path.join(here, "OMSGateStills.lua")).split("---------------------------------------------------------------- sets")[0]
    inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
    ids = json.load(open(os.path.join(root, "assets", "roblox", "talkfaces", "oms", "ids.json")))
    faces = "for k, v in { " + ", ".join(f'{k} = "{v}"' for k, v in sorted(ids.items())) + " } do FACES[k] = v end\n"
    body = rd(os.path.join(here, f"s{n}_body.lua"))
    src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua")))
           + rd(os.path.join(here, "gait.lua")) + faces + rd(os.path.join(here, "house_head.lua")) + body)
    out = os.path.join(here, f"S{n}Shots.lua")
    open(out, "w", encoding="utf-8").write(src)
    cuts = [float(x) for x in re.search(r"local CUTS = \{([^}]*)\}", body).group(1).split(",")]
    names = re.findall(r'^shot\(\d+, "(s\d+)', body, re.M)
    os.makedirs(os.path.join(root, "out", "one-more-second"), exist_ok=True)
    open(os.path.join(root, "out", "one-more-second", f"s{n}_cuts.txt"), "w", encoding="ascii").write("\n".join(f"{nm} {round((c - cuts[0]) * 30)}" for nm, c in zip(names, cuts)) + "\n")
    print("wrote", out, src.count("\n"), "lines,", round((cuts[-1] - cuts[0]) * 30), "frames")


if __name__ == "__main__":
    build(int(sys.argv[1]))
