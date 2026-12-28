-- Builds the practice stage. Everything lives in one folder, Workspace.OldSoulsStudy.
local old=workspace:FindFirstChild("OldSoulsStudy") if old then old:Destroy() end
local F=Instance.new("Folder") F.Name="OldSoulsStudy"
local V,C,RGB,rad=Vector3.new,CFrame.new,Color3.fromRGB,math.rad
local M=Enum.Material
local function part(parent,name,size,cf,col,mat,tr,shape)
	local p=Instance.new("Part") p.Name=name p.Size=size p.CFrame=cf p.Color=col p.Material=mat or M.SmoothPlastic
	p.Transparency=tr or 0 p.Anchored=true p.CanCollide=false p.TopSurface=0 p.BottomSurface=0
	if shape then p.Shape=shape end p.Parent=parent return p end
local function folder(n,p) local f=Instance.new("Folder") f.Name=n f.Parent=p or F return f end
local Ball,Cyl=Enum.PartType.Ball,Enum.PartType.Cylinder
local function light(p,b,r,c) local l=Instance.new("PointLight") l.Brightness=b l.Range=r l.Color=c l.Parent=p return l end

---------------- nursery (origin 300,0,0)
local N=folder("Nursery") local O=C(300,0,0)
local wood,cream=RGB(214,160,98),RGB(250,240,222)
for x=-5,5 do for z=-5,5 do part(N,"Tile",V(3.96,.4,3.96),O*C(x*4,-.2,z*4),(x+z)%2==0 and RGB(226,178,120) or RGB(216,166,108)) end end
part(N,"WallBack",V(1,16,46),O*C(16,8,0),RGB(236,176,104)) part(N,"Rail",V(1.2,4,46),O*C(15.9,2,0),RGB(74,112,86))
part(N,"WallSide",V(46,16,1),O*C(0,8,-20),RGB(236,176,104)) part(N,"Rail2",V(46,4,1.2),O*C(0,2,-19.9),RGB(74,112,86))
part(N,"Shelf",V(1.4,.3,9),O*C(15,9.5,-3),wood)
for i=0,4 do part(N,"Toy",V(1.1,1.1,1.1),O*C(15,10.2,-6+i*1.5),({RGB(200,90,70),RGB(90,140,190),RGB(230,190,90)})[i%3+1],nil,0,Ball) end
local function crib(cf,blanket)
	local f=folder("Crib",N)
	part(f,"Base",V(4,.35,6.4),cf*C(0,2.4,0),wood) part(f,"Base2",V(3.7,.3,6.1),cf*C(0,2.05,0),RGB(184,128,74))
	part(f,"Mattress",V(3.7,.3,6.1),cf*C(0,2.7,0),cream,M.Fabric) part(f,"Pillow",V(3,.22,1.7),cf*C(0,2.92,-2),blanket,M.Fabric)
	for _,s in {-1,1} do
		part(f,"Side",V(.08,1.5,6.4),cf*C(s*2,3.3,0),RGB(215,240,235),M.SmoothPlastic,.72) part(f,"End",V(4,1.5,.08),cf*C(0,3.3,s*3.2),RGB(215,240,235),M.SmoothPlastic,.72)
		part(f,"RimS",V(.16,.14,6.5),cf*C(s*2,4.08,0),cream) part(f,"RimE",V(4.1,.14,.16),cf*C(0,4.08,s*3.2),cream)
		for _,z in {-1,1} do part(f,"Leg",V(.25,2,.25),cf*C(s*1.6,1.1,z*2.7),RGB(180,185,190),M.Metal) part(f,"Wheel",V(.25,.5,.5),cf*C(s*1.6,.27,z*2.7),RGB(45,45,50),nil,0,Cyl) end
	end
	part(f,"Tray",V(3.3,.2,5.4),cf*C(0,.9,0),cream) return f end
crib(O,RGB(150,205,190))
for _,d in {{7,-3,8},{8,6,-6},{-1,-10,4},{-7,-8,0},{7.5,-12,0}} do crib(O*C(d[1],0,d[2])*CFrame.Angles(0,rad(d[3]),0),RGB(240,170,180)) end
part(N,"Pole",V(.2,7,.2),O*C(12,3.5,-7),RGB(200,200,205),M.Metal) part(N,"Mon",V(.3,1.6,2.2),O*C(11.9,7.3,-7),RGB(30,34,40))
part(N,"MonLine",V(.05,.12,1.6),O*C(11.72,7.4,-7),RGB(90,255,170),M.Neon) part(N,"MonLine2",V(.05,.5,.12),O*C(11.72,7.5,-7.2),RGB(90,255,170),M.Neon)
local lamp=part(N,"Lamp",V(1,.6,1),O*C(14.6,10,3),RGB(255,225,170),M.Neon) light(lamp,1.6,26,RGB(255,190,110))
local key=part(N,"Key",V(.2,.2,.2),O*C(-4,11,4),RGB(255,255,255),nil,1) light(key,1.1,30,RGB(255,214,160))

---------------- baby: R6 names and Motor6Ds, so it is a normal animatable rig
local function rig(name,k,skin,suit)
	local m=Instance.new("Model") m.Name=name m.Parent=F
	local function limb(n,sz,col) local p=part(m,n,sz*k,C(),col) p.Anchored=false p.Massless=true return p end
	local root=limb("HumanoidRootPart",V(2,2,1),suit) root.Transparency=1 root.Anchored=true
	local T=limb("Torso",V(2,1.7,1),suit) local H=limb("Head",V(2,1,1),skin)
	local sm=Instance.new("SpecialMesh") sm.MeshType=Enum.MeshType.Head sm.Scale=V(1.8,1.6,1.8) sm.Parent=H
	local RA,LA=limb("Right Arm",V(.9,1.6,.9),suit),limb("Left Arm",V(.9,1.6,.9),suit)
	local RL,LL=limb("Right Leg",V(.95,1.6,.95),suit),limb("Left Leg",V(.95,1.6,.95),suit)
	local function j(n,a,b,c0,c1) local w=Instance.new("Motor6D") w.Name=n w.Part0=a w.Part1=b w.C0=C(c0*k) w.C1=C(c1*k) w:SetAttribute("Rest",w.C0) w.Parent=a end
	j("RootJoint",root,T,V(0,0,0),V(0,0,0)) j("Neck",T,H,V(0,.85,0),V(0,-.72,0))
	j("Right Shoulder",T,RA,V(1,.6,0),V(-.45,.55,0)) j("Left Shoulder",T,LA,V(-1,.6,0),V(.45,.55,0))
	j("Right Hip",T,RL,V(.5,-.85,0),V(0,.8,0)) j("Left Hip",T,LL,V(-.5,-.85,0),V(0,.8,0))
	local r=.90*k
	local function feat(set,sz,a,h,roll,col,sh) local p=part(m,"Face_"..set,V(sz.X*1.25,sz.Y*1.25,sz.Z)*k,C(),col,nil,1,sh) p.Anchored=false p.Massless=true p.CastShadow=false
		local w=Instance.new("Weld") w.Part0=H w.Part1=p w.C0=CFrame.Angles(0,a,0)*C(0,(h*1.25-.06)*k,-r)*CFrame.Angles(0,0,roll) w.Parent=p end
	local blk,red=RGB(52,34,28),RGB(200,42,44)
	for _,s in {-1,1} do
		feat("smile",V(.15,.24,.06),s*.36,.16,0,blk) feat("oh",V(.17,.28,.06),s*.36,.18,0,blk)
		for _,d in {-1,1} do feat("laugh",V(.07,.24,.06),s*.38+d*.085,.18,d*-.62,blk) feat("blink",V(.07,.17,.06),s*.38+d*.07,.12,d*-1.1,blk) end
		for _,q in {"smile","blink"} do feat(q,V(.18,.065,.06),s*.115,-.19,s*.45,blk) end
	end
	feat("laugh",V(.46,.09,.06),0,-.08,0,blk) feat("laugh",V(.42,.13,.07),0,-.15,0,red) feat("laugh",V(.28,.1,.07),0,-.25,0,red)
	feat("oh",V(.24,.24,.07),0,-.17,0,red)
	local hum=Instance.new("AnimationController") hum.Parent=m Instance.new("Animator").Parent=hum
	m.PrimaryPart=root
	root.CFrame=O*CFrame.fromMatrix(V(0,3.22,-.35),V(-1,0,0),V(0,0,-1),V(0,-1,0)) return m end
rig("Baby",.72,RGB(250,214,120),RGB(98,168,196))

---------------- ward (origin 400,0,0)
local W=folder("Ward") local P=C(400,0,0)
part(W,"Floor",V(40,.4,40),P*C(0,-.2,0),RGB(190,136,84),M.WoodPlanks) part(W,"Ceil",V(40,.4,40),P*C(0,12.2,0),RGB(236,226,206))
part(W,"WallL",V(1,12,40),P*C(-9,6,0),RGB(120,146,130)) part(W,"Stripe",V(1.1,.8,40),P*C(-9,5.4,0),RGB(226,214,186))
part(W,"WallB",V(40,12,1),P*C(0,6,-10),RGB(232,214,184))
part(W,"Cab",V(4,2.6,1.4),P*C(-3.6,9.2,-9),RGB(214,180,136)) part(W,"CabLine",V(.08,2.4,1.45),P*C(-3.6,9.2,-9),RGB(150,116,80))
part(W,"Frame",V(8.4,7,.4),P*C(5,6.4,-9.5),cream) part(W,"Night",V(7.8,6.4,.42),P*C(5,6.4,-9.45),RGB(20,26,54))
local rnd=Random.new(4) for i=1,46 do part(W,"Win",V(.28,.4,.05),P*C(1.6+.55*rnd:NextInteger(0,12),3.8+.75*rnd:NextInteger(0,6),-9.2),RGB(255,232,160),M.Neon) end
part(W,"CeilLamp",V(3,.1,2),P*C(1.5,11.9,-2),RGB(255,250,235),M.Neon)
local wl=part(W,"WL",V(.2,.2,.2),P*C(1,10,2),cream,nil,1) light(wl,1,28,RGB(255,220,176))
part(W,"MonPole",V(.2,8,.2),P*C(-4.4,4,-6),RGB(90,90,95),M.Metal) part(W,"Mon",V(2.6,2,.3),P*C(-4.4,7.4,-6),RGB(24,28,34))
for i=0,2 do part(W,"Flat",V(1.6,.08,.05),P*C(-4.7,7.9-i*.5,-5.8),({RGB(90,255,150),RGB(90,200,255),RGB(255,110,90)})[i+1],M.Neon) end
part(W,"Bed",V(8.4,.6,4.4),P*C(0,2.2,0),RGB(120,150,150)) part(W,"BedMat",V(8.2,.5,4.2),P*C(0,2.7,0),cream,M.Fabric) part(W,"BedPillow",V(1.7,.5,3),P*C(-3.2,3.1,0),RGB(255,250,240),M.Fabric)
for _,s in {-1,1} do part(W,"Rail",V(5,.18,.18),P*C(.6,3.5,2.25*s),cream) part(W,"Rail",V(5,.18,.18),P*C(.6,2.7,2.25*s),cream)
	for i=0,3 do part(W,"RailPost",V(.18,.9,.18),P*C(-1.8+i*1.6,3.1,2.25*s),cream) end
	for _,x in {-3.6,3.6} do part(W,"BedLeg",V(.3,2,.3),P*C(x,1,1.8*s),RGB(90,95,100),M.Metal) end end
-- patient: a still blanket-covered figure
local bl=RGB(94,120,168)
part(W,"PTorso",V(2,1,2),P*C(-1.1,3.4,0),bl,M.Fabric) for _,s in {-1,1} do part(W,"PArm",V(2,.95,.95),P*C(-1.1,3.35,1.5*s),bl,M.Fabric) part(W,"PHand",V(.5,.9,.9),P*C(.1,3.3,1.5*s),RGB(214,160,118)) part(W,"PLeg",V(2.2,.95,.95),P*C(1.1,3.35,.5*s),bl,M.Fabric) end
local ph=part(W,"PHead",V(1,2,1),P*C(-2.7,3.7,0)*CFrame.Angles(0,0,rad(90))*CFrame.Angles(0,rad(-90),0),RGB(214,160,118)) ph.Size=V(2,1,1) local hm=Instance.new("SpecialMesh") hm.MeshType=Enum.MeshType.Head hm.Scale=V(1.25,1.25,1.25) hm.Parent=ph
-- visitor, back three-quarter
local vis=folder("Visitor",W) local vc=P*C(3.4,0,-3.6)*CFrame.Angles(0,rad(150),0)
part(vis,"Torso",V(2,2,1),vc*C(0,3.4,0),RGB(236,232,224)) for _,s in {-1,1} do part(vis,"Arm",V(1,2,1),vc*C(1.5*s,3.4,0),RGB(236,232,224)) part(vis,"Leg",V(1,2,1),vc*C(.5*s,1.4,0),RGB(70,80,110)) end
local vh=part(vis,"Head",V(2,1,1),vc*C(0,4.95,0),RGB(226,176,132)) local vm=Instance.new("SpecialMesh") vm.MeshType=Enum.MeshType.Head vm.Scale=V(1.25,1.25,1.25) vm.Parent=vh
part(vis,"Hair",V(1.5,1.5,1.5),vc*C(0,5.15,.12),RGB(74,52,92),nil,0,Ball) part(vis,"Bun",V(.8,.8,.8),vc*C(0,5.95,.4),RGB(74,52,92),nil,0,Ball)

---------------- soul and burst pieces (posed by the animation script)
local X=folder("Soul")
part(X,"Shell",V(1,1,1),C(300,-40,0),RGB(190,245,225),M.Glass,.55,Ball) local core=part(X,"Core",V(1,1,1),C(300,-40,0),RGB(255,255,245),M.Neon,0,Ball) light(core,2.2,9,RGB(255,250,220))
for i=1,3 do part(X,"Glint"..i,V(1,1,1),C(300,-40,0),RGB(255,255,255),M.Neon,.1,Ball) end
for i=1,26 do part(X,"Mote"..i,V(.1,.1,.1),C(300,-40,0),RGB(255,250,210),M.Neon,0,Ball) end
for i=1,6 do part(X,"SparkA"..i,V(1,1,1),C(300,-40,0),RGB(255,255,240),M.Neon) part(X,"SparkB"..i,V(1,1,1),C(300,-40,0),RGB(255,255,240),M.Neon) end
for i=1,12 do part(X,"Ray"..i,V(1,1,1),C(300,-40,0),RGB(255,255,235),M.Neon) end
for i=1,64 do part(X,"Ring"..i,V(1,1,1),C(300,-40,0),RGB(255,255,235),M.Neon) end
for _,p in X:GetDescendants() do if p:IsA("BasePart") then p.CastShadow=false end end
F.Parent=workspace
return "built "..#F:GetDescendants()
