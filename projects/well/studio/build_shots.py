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
