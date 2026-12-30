"""Builds the sets once and keeps them in ServerStorage.Worlds for World.luau.   build_world.py [SET ...]   People, falling snow and face lamps placed for the look stills are taken out; the acted shots bring their own."""
import sys; sys.path[:0]=['library/mesh','scripts/roblox','projects/three-words/studio']; from push import find; from scenes import rd
s=find('three-words'); s.timeout=55
for n,f in dict(Faces='Faces.luau',Rig='Rig.luau',World='World.luau').items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for n in sys.argv[1:] or ['KITCHEN','STREET','HOSPITAL','SCHOOL','LAKE']:
    print(s.luau(rd('setkit.luau')+rd('wrist.luau')+rd(n.lower()+'_ref.luau'))[:120],flush=True)
    print(n, s.luau(f"""local SS=game.ServerStorage local T=SS:FindFirstChild("Worlds") or Instance.new("Folder",SS) T.Name="Worlds" for _,p in {{T,workspace,SS:FindFirstChild("Hidden") or T}} do for _,o in p:GetChildren() do if o.Name=="SET_{n}" then o:Destroy() end end end
local f=workspace:FindFirstChild("REF_{n}") f.Name="SET_{n}" local gone=0 local drop={{Flake=1,Face=1,Rim=1,FaceL=1,FaceA=1,FaceC=1,FaceG=1,Digit=1,Gold=1,Cover=1,Pages=1,LemonBox=1,Lemons=1}}
for _,d in f:GetDescendants() do if d.Parent and ((d:IsA("Model") and d:FindFirstChildOfClass("Humanoid")) or ((d.Parent==f or d.Name:sub(1,5)=="Lemon") and drop[d.Name])) then d:Destroy() gone+=1 end end
require(SS.World:Clone()).save(f) f.Parent=T local c=0 for _,d in f:GetDescendants() do if d:IsA("BasePart") then c+=1 end end return c.." parts, "..gone.." posed things taken out" """),flush=True)
s.luau('for _,h in {game.ServerStorage:FindFirstChild("Hidden") or workspace,workspace} do for _,x in h:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=game.ServerStorage.Worlds end end end return 1')   # building one set puts the others away: bring them back
s.close()
