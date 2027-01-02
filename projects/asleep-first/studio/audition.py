"""Store models tried out: insert, strip scripts, count textures, photograph.   audition.py <sheet> id[:name] ...  -> out/asleep-first/look/<sheet>.jpg ; models wait in ServerStorage.Store.<id>"""
import sys,time,subprocess; from pathlib import Path
V=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(V/'library/mesh'),str(V/'scripts/roblox')]; from push import find
from PIL import Image,ImageDraw; import io
s=find('asleep-first'); s.timeout=90; out,ids=sys.argv[1],sys.argv[2:]; P=[]
s.luau('local S=game.ServerStorage if not S:FindFirstChild("Store") then local f=Instance.new("Folder") f.Name="Store" f.Parent=S end local a=workspace:FindFirstChild("Aud") if a then a:Destroy() end a=Instance.new("Folder") a.Name="Aud" a.Parent=workspace local f=Instance.new("Part") f.Anchored=true f.Size=Vector3.new(400,1,400) f.Position=Vector3.new(-3000,-.5,0) f.Color=Color3.fromRGB(150,146,138) f.Material=Enum.Material.SmoothPlastic f.Parent=a local L=game.Lighting L.ClockTime=13 L.Brightness=2.4 L.Ambient=Color3.fromRGB(120,120,120) L.OutdoorAmbient=Color3.fromRGB(140,140,140) L.ExposureCompensation=0 for _,x in L:GetChildren() do if x:IsA("PostEffect") then x.Enabled=false end end return 1')
for q in ids:
    i,_,n=q.partition(':')
    try:
        if s.luau(f'return tostring(game.ServerStorage.Store:FindFirstChild("{i}")~=nil)').strip().strip('"')!='true':
            s.luau('_G.B={} for _,x in workspace:GetChildren() do _G.B[x]=1 end return 1')
            s.call('insert_asset',{'assetId':i,'assetName':f'S{i}','assetType':'Model','datamodel_type':'Edit'})
            s.luau(f'local m=Instance.new("Model") m.Name="{i}" for _,x in workspace:GetChildren() do if not _G.B[x] and not x:IsA("Terrain") and not x:IsA("Camera") then x.Parent=m end end for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return 1')
        r=s.luau(f'''local a=workspace.Aud local o=a:FindFirstChild("M") if o then o:Destroy() end local m=game.ServerStorage.Store["{i}"]:Clone() m.Name="M" m.Parent=a local cf,z=m:GetBoundingBox() m:PivotTo(CFrame.new(Vector3.new(-3000,z.Y/2,0)-cf.Position)*m:GetPivot())
local n,t,mm=0,0,{{}} for _,d in m:GetDescendants() do if d:IsA("BasePart") then n+=1 mm[d.Material.Name]=(mm[d.Material.Name] or 0)+1 if (d:IsA("MeshPart") and d.TextureID~="") or d:FindFirstChildOfClass("SurfaceAppearance") or d:FindFirstChildOfClass("Texture") or d:FindFirstChildOfClass("Decal") or (d:FindFirstChildOfClass("SpecialMesh") and d:FindFirstChildOfClass("SpecialMesh").TextureId~="") then t+=1 end end end
local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=40 local R=z.Magnitude/2 local p=Vector3.new(-3000,z.Y/2,0) c.CFrame=CFrame.lookAt(p+Vector3.new(.62,.42,.72).Unit*R*3.1,p)
local k={{}} for a,b in mm do table.insert(k,a..b) end return n.." parts, "..t.." textured, size "..string.format("%.1f %.1f %.1f",z.X,z.Y,z.Z).." "..table.concat(k," ")''')
        time.sleep(.5); s.luau('local z=select(2,workspace.Aud.M:GetBoundingBox()) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable local p=Vector3.new(-3000,z.Y/2,0) local d=Vector3.new(.62,.42,.72).Unit*z.Magnitude*1.55 c.CFrame=CFrame.lookAt(p+d,p) c.Focus=CFrame.new(p) return tostring(c.CFrame.LookVector)')
        time.sleep(1); im=Image.open(io.BytesIO(s.capture())).convert('RGB'); w,h=im.size; im=im.crop(((w-h)//2,0,(w+h)//2,h)).resize((400,400)); ImageDraw.Draw(im).text((6,6),f'{i} {n}',fill='red'); P.append(im); print(i,n,r[:230],flush=True)
    except Exception as e: print(i,n,'FAILED',str(e)[-160:],flush=True)
s.close(); S=Image.new('RGB',(400*min(6,len(P)),400*-(-len(P)//6)))
for k,im in enumerate(P): S.paste(im,(k%6*400,k//6*400))
S.save(V/f'out/asleep-first/look/{out}.jpg',quality=88)
