import sys,time,io; sys.path[:0]=['library/mesh','scripts/roblox']
from push import find
from PIL import Image
s=find('scaredy-cat'); s.timeout=120; name=sys.argv[1]; O=open(sys.argv[2],encoding='utf8').read(); rd=lambda f:open(next(p for p in ('projects/scaredy-cat/studio/'+f,'projects/three-words/studio/'+f,'projects/pie/studio/'+f) if __import__('os').path.exists(p)),encoding='utf8').read(); R=[]
for n,f in dict(Mood='mood.luau',Faces='Faces.luau').items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for t in [int(x) for x in sys.argv[3].split(',')]:
    print(s.luau(f'_G.TURN={t} _G.OUTFITS={O}\n'+rd('outfits.luau'))[:1500] if not R else s.luau(f'_G.TURN={t} _G.OUTFITS={O}\n'+rd('outfits.luau'))[:0])
    s.luau('local L=game.Lighting L.ClockTime=13 L.GeographicLatitude=-30 L.Brightness=2.2 L.Ambient=Color3.fromRGB(110,104,98) L.OutdoorAmbient=Color3.fromRGB(130,126,120) L.ExposureCompensation=0 for _,x in L:GetChildren() do if x:IsA("PostEffect") then x.Enabled=false end end local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=30 local n=math.max(4,#_G.OUTFITS) c.CFrame=CFrame.lookAt(Vector3.new(600,4,-n*4.6-3),Vector3.new(600,2.9,0)) c.Focus=CFrame.new(600,3,0) return 1')
    time.sleep(4 if not R else 2); R.append(Image.open(io.BytesIO(s.capture())).convert('RGB'))
s.luau('for _,x in game.Lighting:GetChildren() do if x:IsA("PostEffect") then x.Enabled=true end end return 1'); s.close()
w,h=R[0].size; S=Image.new('RGB',(w,int(h*.62)*len(R)))
for i,r in enumerate(R): S.paste(r.crop((0,int(h*.19),w,int(h*.81))),(0,i*int(h*.62)))
S.save(f'out/scaredy-cat/cast/{name}.jpg',quality=92)
