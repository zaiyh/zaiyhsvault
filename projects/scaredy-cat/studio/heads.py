"""Head-size stills of the whole cast, four sides each (stage 5 step 2), and the flat black line-up.   heads.py   -> out/scaredy-cat/cast/heads_<a|b|c>.jpg, black.jpg"""
import io, sys, time; sys.path[:0] = ["library/mesh", "scripts/roblox"]
from push import find
from PIL import Image
s = find("scaredy-cat"); s.timeout = 60; T = time.time()
names = ["Wren", "Brother", "Pell", "Post", "Gran", "Man", "Lady", "K1", "K2", "K3", "K4", "K5", "K6"]; Q = "out/scaredy-cat/cast/"
SETUP = '''local H=game.ServerStorage:FindFirstChild("Hidden") or Instance.new("Folder",game.ServerStorage) H.Name="Hidden" for _,x in workspace:GetChildren() do if x.Name:sub(1,4)=="REF_" then x.Parent=H elseif x.Name=="Lineup" or x.Name=="Heads" then x:Destroy() end end
local f=Instance.new("Folder") f.Name="Heads" f.Parent=workspace local b=Instance.new("Part") b.Anchored=true b.Size=Vector3.new(120,80,1) b.Position=Vector3.new(600,8,-988) b.Color=Color3.fromRGB(%s) b.Material=Enum.Material.SmoothPlastic b.Parent=f
local G=game.Lighting G.ClockTime=14 G.GeographicLatitude=60 G.Brightness=1.3 G.Ambient=Color3.fromRGB(165,163,160) G.OutdoorAmbient=G.Ambient G.ExposureCompensation=0 for _,x in G:GetChildren() do if x:IsA("PostEffect") then x.Enabled=false end end local F=require(game.ServerStorage.Faces:Clone()) '''
def shoot(lua, wait=2.2): r = s.luau(lua); assert str(r).strip() == "1", r; time.sleep(wait); return Image.open(io.BytesIO(s.capture())).convert("RGB")
for k in (0, 7):      # a column each, rows: front, back, side, from above
    L = ",".join(f'"{n}"' for n in names[k:k + 7])
    im = shoot(SETUP % "120,140,150" + f'''for i,n in {{{L}}} do for v,t in {{ {{0,0}},{{180,0}},{{90,0}},{{0,50}} }} do local r=game.ServerStorage.Outfits[n]:Clone() r.Parent=f local k=r:GetScale() r.HumanoidRootPart.CFrame=CFrame.new(600+(i-4)*2.5,9.2-v*2.2,-980)*CFrame.Angles(math.rad(-t[2])*-1,0,0)*CFrame.Angles(0,math.rad(180+t[1]),0)*CFrame.new(0,-1.5*k,0) F.set(r,r:GetAttribute("Face")) for _,p in r:GetDescendants() do if p:IsA("BasePart") and not p:FindFirstAncestorOfClass("Accessory") and p.Name~="Head" and p.Name~="FacePlate" then p.Transparency=1 end end end end
require(game.ServerStorage.Rig:Clone()).cam(Vector3.new(600,3.7,-955),Vector3.new(600,3.7,-980),20.5) return 1'''); w, h = im.size
    im.crop(((w - int(h * 2)) // 2, 0, (w + int(h * 2)) // 2, h)).save(Q + f"heads_{'ab'[k // 7]}.jpg", quality=93)
im = shoot(SETUP % "235,235,235" + '''for i,n in {%s} do local r=game.ServerStorage.Outfits[n]:Clone() r.Parent=f r.HumanoidRootPart.CFrame=CFrame.new(600+(i-7)*3.1,3*r:GetScale(),-978)*CFrame.Angles(0,math.rad(180),0) for _,p in r:GetDescendants() do if p:IsA("BasePart") then p.Color=Color3.new() p.Material=Enum.Material.SmoothPlastic local m=p:FindFirstChildOfClass("SpecialMesh") if m then m.TextureId="" m.VertexColor=Vector3.new() end if p:IsA("MeshPart") then p.TextureID="" end if p.Name=="FacePlate" then p:Destroy() end elseif p:IsA("Clothing") or p:IsA("Decal") or p:IsA("SurfaceGui") or p:IsA("SurfaceAppearance") then p:Destroy() end end end
local G=game.Lighting G.Brightness=.6 require(game.ServerStorage.Rig:Clone()).cam(Vector3.new(600,3.4,-934),Vector3.new(600,3.4,-978),24) return 1''' % ",".join(f'"{n}"' for n in names)); w, h = im.size
im.crop((0, int(h * .25), w, int(h * .8))).save(Q + "black.jpg", quality=93)
s.luau('for _,x in game.Lighting:GetChildren() do if x:IsA("PostEffect") then x.Enabled=true end end workspace.Heads:Destroy() return 1'); s.close(); print("%.0fs" % (time.time() - T))
