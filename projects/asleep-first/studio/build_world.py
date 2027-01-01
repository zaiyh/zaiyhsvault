"""Builds the sets once and keeps them in ServerStorage.Worlds for World.luau.   build_world.py [NAME ...]   One file can give several sets: the street by day and at night (LANE), the bridge at night and at gold hour, the bedroom as his, hers and years ago."""
import sys; sys.path[:0] = ["library/mesh", "scripts/roblox", "projects/asleep-first/studio"]; from push import find; from scenes import rd
FILE = dict(STREET=("street", "", "STREET"), LANE=("street", "night", "STREET"), HOME=("home", "", "HOME"), SCHOOL=("school", "", "SCHOOL"), SEA=("sea", "", "SEA"), ZOO=("zoo", "", "ZOO"), BEDROOM=("bedroom", "", "PAST"), HERS=("bedroom", "hers", "PAST"), PAST=("bedroom", "past", "PAST"), NIGHT=("bridge", "night", "BRIDGE"), GOLD=("bridge", "gold", "BRIDGE"))
s = find("asleep-first"); s.timeout = 55
for n, f in dict(Strong="Strong.luau", Faces="Faces.luau", Rig="Rig.luau", Wear="Wear.luau", World="World.luau").items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for n in sys.argv[1:] or FILE:
    f, mood, ref = FILE[n]; t = rd(f + "_ref.luau")
    for k in ("TRAIN", "TOWN", "BUS", "SKY"): t = t.replace(f"--{k}--", rd(k.lower() + ".luau"))
    a = s.luau(f'_G.MOOD="{mood}"\n' + rd("setkit.luau") + "\n" + t)
    print(n, a[:80], "|", s.luau(f"""local SS=game.ServerStorage local T=SS:FindFirstChild("Worlds") or Instance.new("Folder",SS) T.Name="Worlds" for _,p in {{T,workspace,SS.Hidden}} do for _,o in p:GetChildren() do if o.Name=="SET_{n}" then o:Destroy() end end end
local f=workspace:FindFirstChild("REF_{ref}") f.Name="SET_{n}" require(SS.World:Clone()).save(f) f.Parent=T for _,h in {{SS.Hidden,workspace}} do for _,x in h:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=T end end end local c=0 for _,d in f:GetDescendants() do if d:IsA("BasePart") then c+=1 end end return c.." parts" """)[:200], flush=True)
s.close()
