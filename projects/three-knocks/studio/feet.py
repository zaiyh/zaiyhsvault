"""how far shoes slide while on the ground: projects/three-knocks/studio/feet.py s1 s2 ... (run from the vault; about 5 s a shot). Every frame, each foot's sole centre, studs"""
import sys,json,subprocess; from pathlib import Path
V=Path('.').resolve(); D=V/"projects/three-knocks/studio"; sys.path[:0]=[str(D),str(V/"library/mesh"),str(V/"scripts/roblox")]
from push import find; from scenes import MODS,OF,LEN,src
s=find("three-knocks"); s.timeout=60
put=lambda n,t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
for n in MODS: put(n,src(n))
for q in sys.argv[1:]:
    r=s.luau('''local m=require(game.ServerStorage["%s"]:Clone()) m.build() local L,O={},{} for f=0,%d do m.pose("%s",f/30) for _,r in workspace.Actors:GetChildren() do for _,n in {"Left Leg","Right Leg"} do local l=r:FindFirstChild(n) if l then local k=r.Name.." "..n:sub(1,1) local lo,at=1e9,nil for _,x in {-1,1} do for _,z in {-1,1} do local w=(l.CFrame*CFrame.new(l.Size.X/2*x,-l.Size.Y/2,l.Size.Z/2*z)).Position if w.Y<lo then lo=w.Y end end end local c=(l.CFrame*CFrame.new(0,-l.Size.Y/2,0)).Position L[k]=L[k] or {} table.insert(L[k],{lo,c.X,c.Z}) end end end end
    for k,v in L do local fl=1e9 for _,a in v do fl=math.min(fl,a[1]) end local d,mx,at=0,0,0 for i=2,#v do if v[i][1]-fl<.12 and v[i-1][1]-fl<.12 then local e=math.sqrt((v[i][2]-v[i-1][2])^2+(v[i][3]-v[i-1][3])^2) d+=e if e>mx then mx=e at=i-1 end end end table.insert(O,string.format("%%s slides %%.2f, worst %%.2f in one frame (frame %%d)",k,d,mx,at)) end table.sort(O) return table.concat(O,"\\n")'''%(OF[q],LEN[q]-1,q)); print("==",q); print(r)
s.close()
