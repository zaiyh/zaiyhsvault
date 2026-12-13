import re, sys
root="projects/well/studio/"
nb=open("projects/name-bell/studio/Shots.lua",encoding="utf-8").read().split("\n")
src=open(root+"Shots.src.lua",encoding="utf-8").read()
blk=lambda a,b:"\n".join(nb[a-1:b])
src=src.replace("--@H1@",blk(16,173)).replace("--@H2@",blk(237,249)).replace("--@H3@",blk(289,324)).replace("--@H4@",blk(467,547)).replace("--@H5@",blk(215,236))
# PICK: keep what solve_angles.py wrote into the last Shots.lua (Name Bell's picks never carry over)
import os
pick="local PICK = {}   -- filled by scripts/roblox/solve_angles.py"
if os.path.exists(root+"Shots.lua"):
    m=re.search(r"^local PICK = \{.*$",open(root+"Shots.lua",encoding="utf-8").read(),flags=re.M)
    if m and "A12" in m.group(0) or (m and m.group(0).startswith("local PICK = {}")): pick=m.group(0)
src=re.sub(r"^local PICK = \{.*$",lambda _:pick,src,count=1,flags=re.M)
src=re.sub(r"^local TIGHT = \{.*$","local TIGHT = { G18 = true, H9 = true, J10 = true }",src,count=1,flags=re.M)
# shot sizes (zaiyh 2026-12-13: Old Souls mix, not Name Bell's wall of mediums). Old Souls, 150 shots counted:
# wide/establishing ~25%, full figure ~30%, waist-up medium ~20%, inserts ~15%, close-ups ~10%.
# close() frames FULL figure by default (lens low, looking slightly up); MED for dialogue; TIGHT for the peaks.
SIZES = 'local MED = { A2 = true, A3 = true, A4 = true, B2 = true, B12 = true, D1 = true, D3 = true, B5 = true, B9 = true, C6 = true, F17 = true, G3 = true, G8 = true, G13 = true, G15 = true, G19 = true, G20 = true, H2 = true, H8 = true, J8 = true, J14 = true, J15 = true }'
src=re.sub(r"^local TIGHT = \{.*$","local TIGHT = { F15 = true, G18 = true, G23 = true, H9 = true, J10 = true, J13 = true, D5 = true }\n"+SIZES,src,count=1,flags=re.M)
oldc = "  if not TIGHT[CUR] then d0, d1 = d0 * 1.7, d1 * 1.7; aim = (aim or 1.5) - 0.7; dh = math.max(dh or 0, 0.1) end"
assert oldc in src
src=src.replace(oldc, """  if MED[CUR] then d0, d1 = d0 * 1.7, d1 * 1.7; aim = (aim or 1.5) - 0.7; dh = math.max(dh or 0, 0.1)
  elseif not TIGHT[CUR] then d0, d1 = d0 * 2.9, d1 * 2.9; aim = (aim or 1.5) - 1.6; dh = -0.5 end   -- full figure: whole body in the set, lens at chest height""")
# TALK with speakers, in the order of the quoted lines in script.txt
who=["Gran","Gran","Gran","Ned","Tom","Gran","Gran","Gran","Gran","Gran","Me","Gran","Gran","Gran","Gran","Ned","Tom","Me","Gran"]
talk=open(sys.argv[1],encoding="utf-16").read() if open(sys.argv[1],"rb").read(2)==b"\xff\xfe" else open(sys.argv[1],encoding="utf-8").read()
rows=re.findall(r'\{ (\d+), "([012]+)" \}',talk)
assert len(rows)==len(who),(len(rows),len(who))
src=src.replace("--@TALK@","local TALK = {\n"+"\n".join(f'  {{ {a}, "{b}", "{w}" }},' for (a,b),w in zip(rows,who))+"\n}")
drv="\n".join(nb[1138:1229])
drv=drv.replace('local LEADS = { Me = true, Mum = true, Mayor = true, Tam = true, Pell = true }','local LEADS = { Me = true, Gran = true, Tom = true, Ned = true, Baker = true }')
drv=drv.replace('for _, who in { "Me", "Mum", "Mayor", "Pell" } do','for _, who in { "Me", "Gran", "Ned", "Tom" } do')
drv=re.sub(r"  -- rope lines are thin.*?\n  end\n(?=  if SETS)", "", drv, flags=re.S)
assert "ROPES" not in drv
src=src+"\n---------------------------------------------------------------- frame driver\n"+drv.split("\n",1)[1]+"\n"
open(root+"Shots.lua","w",encoding="utf-8").write(src)
print("lines",src.count("\n"),"shots",len(re.findall(r'^shot\(',src,flags=re.M)))
