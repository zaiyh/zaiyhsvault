import sys,json; sys.path[:0]=['library/mesh','scripts/roblox']
from push import find
s=find('three-words'); s.timeout=110; src=open('library/camera/AngleFinder.lua',encoding='utf8').read()
s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("AngleFinder") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="AngleFinder" m.Source=[=====[{src}]=====] m.Parent=S return 1')
O='local K=workspace.REF_KITCHEN local O=Vector3.new(0,0,4000) local A=require(game.ServerStorage.AngleFinder:Clone()) local o={set=K,hero=K.Dad,other=K.Alfie,prop=K.Dad.Skin,walls={{K.BackWall,Vector3.zAxis},{K.RightWall,Vector3.xAxis}},inside={O+Vector3.new(-9.4,.4,-7.2),O+Vector3.new(8.4,10,12.4)},head=HEAD,seed=SEED} '
if sys.argv[1]=='test':
    import re
    for n,c in [a.split('=') for a in sys.argv[2:]]:
        m=re.match(r'(.+)>(.+)@([\d.]+)(?:r(-?[\d.]+))?',c)
        print(n,s.luau(O.replace('HEAD','.19').replace('SEED','1')+f'local a,b=A.score(o,CFrame.lookAt(O+Vector3.new({m[1]}),O+Vector3.new({m[2]}))*CFrame.Angles(0,0,math.rad({m[4] or 0})),{m[3]}) return a and string.format("%.0f  %s",a,b._) or b'))
else:
    head,seed,tries,keep=sys.argv[2:6]
    print(s.luau(O.replace('HEAD',head).replace('SEED',seed)+f"""local t0=os.clock() local b,i=A.find(o,{tries},{keep}) local r={{}} for _,q in b do local p,l=q.cf.Position-O,q.cf.Position+q.cf.LookVector*8-O local flat=CFrame.lookAt(q.cf.Position,q.cf.Position+q.cf.LookVector) local z=select(3,flat:ToObjectSpace(q.cf):ToEulerAnglesXYZ()) table.insert(r,string.format("%.2f,%.2f,%.2f>%.2f,%.2f,%.2f@%.0fr%.1f | %.0f %s | %s",p.X,p.Y,p.Z,l.X,l.Y,l.Z,q.fov,math.deg(z),q.score,q.kind,q.parts._)) end local w={{}} for k,v in i.why do table.insert(w,k.." "..v) end return table.concat(r,"\\n").."\\ntried "..i.tried..", passed "..i.passed.." in "..string.format("%.1f s",os.clock()-t0).." | "..table.concat(w,", ")"""))
s.close()
