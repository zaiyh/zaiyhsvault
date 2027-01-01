"""upright stills, cropped 9:16: still.py <outname> s11:1.3 ...   env EXTRA=<lua file run after pose>"""
import io,os,sys,time; sys.path[:0]=["library/mesh","scripts/roblox","projects/scaredy-cat/studio"]
from PIL import Image; from push import find; from scenes import MODS,SCENES,src
def src2(n):
    t=src(n)
    return t.replace('function O.pose(', open('projects/scaredy-cat/studio/redo.luau',encoding='utf8').read()+'\nfunction O.pose(') if n=='Rough' else t.replace('function O.pose(', open('projects/scaredy-cat/studio/redo4.luau',encoding='utf8').read()+'\nfunction O.pose(') if n=='Rough4' else t
s=find("scaredy-cat"); s.timeout=40; out=sys.argv[1]; I=[]
for n in MODS: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{src2(n)}]=====] m.Parent=S return 1')
s.luau("_G.P={} for _,n in {"+",".join(f"'{n}'" for n in SCENES)+"} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1")
for x in sys.argv[2:]:
    n,t=x.split(":"); print(n,s.luau(f'_G.P["{n}"].pose("{n}",{t}) local c=workspace.CurrentCamera local L=game.Lighting local q={{}} for _,x in L:GetChildren() do table.insert(q,x.ClassName..(x:IsA("PostEffect") and tostring(x.Enabled) or "")) end return tostring(c.CameraType).." vp "..tostring(c.ViewportSize).." clock "..L.ClockTime.." br "..L.Brightness.." exp "..L.ExposureCompensation.." amb "..tostring(L.Ambient).." style "..tostring(L.LightingStyle).." | "..table.concat(q,",")')); time.sleep(1.5)
    im=Image.open(io.BytesIO(s.capture())).convert("RGB"); w=im.height*9//16; im=im.crop(((im.width-w)//2,0,(im.width-w)//2+w,im.height)); print(im.size); im=im.resize((540,960),Image.LANCZOS); im.save(f"out/scaredy-cat/redo/{out}_{n}.png"); I.append(im)
s.close()
