"""how far shoes slide while on the ground: projects/asleep-first/studio/feet.py s1 s2 ... (run from the vault; about 5 s a shot). Every frame, each foot's sole centre, studs.
OFF BALANCE: somebody on their legs whose hips are more than .9 of their size away from the middle of their feet (legs stretched out behind or before them), with hips x and feet x, z at the worst frame"""
import sys,json,subprocess; from pathlib import Path
V=Path('.').resolve(); D=V/"projects/asleep-first/studio"; sys.path[:0]=[str(D),str(V/"library/mesh"),str(V/"scripts/roblox")]
from push import find; from scenes import MODS,OF,LEN,src
s=find("asleep-first"); s.timeout=60
put=lambda n,t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
for n in MODS: put(n,src(n))
for q in sys.argv[1:]:
    r=s.luau('''local m=require(game.ServerStorage["%s"]:Clone()) m.build() local L,O,B={},{},{} for f=0,%d do m.pose("%s",f/30) for _,r in workspace.Actors:GetChildren() do for _,n in {"Left Leg","Right Leg"} do local l=r:FindFirstChild(n) if l then local k=r.Name.." "..n:sub(1,1) local lo,at=1e9,nil for _,x in {-1,1} do for _,z in {-1,1} do local w=(l.CFrame*CFrame.new(l.Size.X/2*x,-l.Size.Y/2,l.Size.Z/2*z)).Position if w.Y<lo then lo=w.Y end end end local c=(l.CFrame*CFrame.new(0,-l.Size.Y/2,0)).Position L[k]=L[k] or {} table.insert(L[k],{lo,c.X,c.Z}) end end local T,l1,l2=r:FindFirstChild("Torso"),r:FindFirstChild("Left Leg"),r:FindFirstChild("Right Leg") if T and l1 and l2 then local z=r:GetScale() local h=(T.CFrame*CFrame.new(0,-T.Size.Y/2,0)).Position local q=((l1.CFrame*CFrame.new(0,-l1.Size.Y/2,0)).Position+(l2.CFrame*CFrame.new(0,-l2.Size.Y/2,0)).Position)/2 local g=Vector3.new(h.X-q.X,0,h.Z-q.Z).Magnitude/z if h.Y-q.Y>1.1*z and g>.9 and g>(B[r.Name] or {0})[1] then B[r.Name]={g,f,h,q} end end end end
    for k,b in B do table.insert(O,string.format("%%s OFF BALANCE %%.2f at frame %%d: hips %%.1f %%.1f feet %%.1f %%.1f",k,b[1],b[2],b[3].X,b[3].Z,b[4].X,b[4].Z)) end
    for k,v in L do local fl=1e9 for _,a in v do fl=math.min(fl,a[1]) end local d,mx,at=0,0,0 for i=2,#v do if v[i][1]-fl<.12 and v[i-1][1]-fl<.12 then local e=math.sqrt((v[i][2]-v[i-1][2])^2+(v[i][3]-v[i-1][3])^2) d+=e if e>mx then mx=e at=i-1 end end end table.insert(O,string.format("%%s slides %%.2f, worst %%.2f in one frame (frame %%d)",k,d,mx,at)) end table.sort(O) return table.concat(O,"\\n")'''%(OF[q],LEN[q]-1,q)); print("==",q); print(r)
s.close()
