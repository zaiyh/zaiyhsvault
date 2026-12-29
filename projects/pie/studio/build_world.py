"""Builds the pie sets once and keeps them in ServerStorage.Worlds for World.luau.   build_world.py [SET ...]   (needs ServerStorage.Store and .Outfits: audition.py, tryon.py)
People and hand props placed by the *_ref files for look stills are taken out; the acted scenes bring their own."""
import sys; sys.path[:0]=['library/mesh','scripts/roblox']; from push import find
ALL=['KITCHEN','BANK','OVEN','LANE','POND','GARDEN','ROAD']; rd=lambda f:open('projects/pie/studio/'+f,encoding='utf8').read(); s=find('pie'); s.timeout=120
for n,f in dict(Faces='Faces.luau',Rig='Rig.luau',World='World.luau').items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for n in sys.argv[1:] or ALL:
    print(s.luau(rd('kitchen_ref.luau') if n=='KITCHEN' else rd('setkit.luau')+rd(n.lower()+'_ref.luau'))[:300])
    print(n, s.luau(f'''local SS=game.ServerStorage local T=SS:FindFirstChild("Worlds") or Instance.new("Folder",SS) T.Name="Worlds" for _,p in {{T,workspace,SS:FindFirstChild("Hidden") or T}} do for _,o in p:GetChildren() do if o.Name=="SET_{n}" then o:Destroy() end end end
local f=workspace:FindFirstChild("{'KREF' if n=='KITCHEN' else 'REF_'+n}") f.Name="SET_{n}" local gone=0 local drop={{PIE=1,Sack=1,Note=1,Thread=1,Feather=1,Ring=1,Duck=1,Biscuit=1,Crust=1,Collar=1,Tag=1,Buckle=1,Rain=1,Face=1}}
for _,d in f:GetDescendants() do if d.Parent and ((d:IsA("Model") and d:FindFirstChildOfClass("Humanoid")) or (d.Parent==f and drop[d.Name])) then d:Destroy() gone+=1 end end
if "{n}"=="LANE" then for _,d in f:GetChildren() do if d:IsA("Model") then local c,z=d:GetBoundingBox() if z.Y<1 and z.X<3 then d:Destroy() gone+=1 end end end end
require(SS.World:Clone()).save(f) local c=0 for _,d in f:GetDescendants() do if d:IsA("BasePart") then c+=1 end end return c.." parts, "..gone.." posed things taken out"'''))
s.luau('local H=game.ServerStorage:FindFirstChild("Hidden") if H then for _,x in H:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=game.ServerStorage.Worlds end end end return 1'); s.luau('for _,x in workspace:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=game.ServerStorage.Worlds end end return 1'); s.close()
