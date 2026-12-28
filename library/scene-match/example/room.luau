-- OldSoulsRoom: rebuilds the Blender props from the data stored in ServerStorage.OldSoulsProps, then lays out both rooms.
-- Blender meshes made this way only live while Studio is open, so after reopening the place run: require(game.ServerStorage.OldSoulsRoom:Clone()).build()
local R={} local SS=game:GetService("ServerStorage") local AS=game:GetService("AssetService")
local V,C,RGB,rad,M=Vector3.new,CFrame.new,Color3.fromRGB,math.rad,Enum.Material
local MAP={} for i=1,64 do MAP[("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"):byte(i)]=i-1 end
local function mesh(f)
	local n={} for _,c in f:GetChildren() do table.insert(n,c) end table.sort(n,function(a,b) return a.Name<b.Name end)
	local t={} for _,c in n do table.insert(t,c.Value) end local s=table.concat(t) local n3=#s//4 local b=buffer.create(n3*3+4)
	for i=0,n3-1 do local a1,a2,a3,a4=s:byte(i*4+1,i*4+4) local v=MAP[a1]*262144+MAP[a2]*4096+(MAP[a3] or 0)*64+(MAP[a4] or 0)
		buffer.writeu8(b,i*3,v//65536) buffer.writeu8(b,i*3+1,(v//256)%256) buffer.writeu8(b,i*3+2,v%256) end
	local vn,fn,lo,k,mid=f:GetAttribute("vn"),f:GetAttribute("fn"),f:GetAttribute("lo"),f:GetAttribute("k"),f:GetAttribute("mid")
	local em=AS:CreateEditableMesh() local vi,ni,o={},{},0
	for i=1,vn do vi[i]=em:AddVertex(lo+V(buffer.readu16(b,o),buffer.readu16(b,o+2),buffer.readu16(b,o+4))*k-mid) ni[i]=em:AddNormal(V(buffer.readi8(b,o+6),buffer.readi8(b,o+7),buffer.readi8(b,o+8))/127) o+=9 end
	for _=1,fn do local x,y,z=buffer.readu16(b,o)+1,buffer.readu16(b,o+2)+1,buffer.readu16(b,o+4)+1 o+=6
		local ok,q=pcall(em.AddTriangle,em,vi[x],vi[y],vi[z]) if ok and q then em:SetFaceNormals(q,{ni[x],ni[y],ni[z]}) end end
	local p=AS:CreateMeshPartAsync(Content.fromObject(em),{CollisionFidelity=Enum.CollisionFidelity.Box})
	p.Name=f.Name:sub(4) p.Anchored=true p.CanCollide=false p.Material=M[f:GetAttribute("mat")] p.Color=f:GetAttribute("col") p.Transparency=f:GetAttribute("tr") p.Reflectance=f:GetAttribute("refl") p.CFrame=C(mid) return p end
function R.props()
	local old=SS:FindFirstChild("OldSoulsPropsBuilt") if old then old:Destroy() end local B=Instance.new("Folder") B.Name="OldSoulsPropsBuilt" B.Parent=SS
	for _,p in SS.OldSoulsProps:GetChildren() do local m=Instance.new("Model") m.Name=p.Name for _,f in p:GetChildren() do mesh(f).Parent=m end m.WorldPivot=C() m.Parent=B end shared.OldSoulsMeshes=true return B end
local function part(par,n,s,cf,col,mat,tr,sh) local p=Instance.new("Part") p.Name=n p.Size=s p.CFrame=cf p.Color=col p.Material=mat or M.SmoothPlastic p.Transparency=tr or 0 p.Anchored=true p.CanCollide=false p.TopSurface=0 p.BottomSurface=0 if sh then p.Shape=sh end p.Parent=par return p end
local function pl(p,b,r,c,sh) local l=Instance.new("PointLight") l.Brightness=b l.Range=r l.Color=c l.Shadows=sh or false l.Parent=p return l end
local function gui(p,face,w,h,li) local g=Instance.new("SurfaceGui") g.Face=face g.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize=Vector2.new(w,h) g.LightInfluence=li or 1 g.ZOffset=.02 g.Parent=p return g end
local function fr(g,x,y,w,h,col,rot,cor,z) local f=Instance.new("Frame") f.AnchorPoint=Vector2.new(.5,.5) f.Position=UDim2.fromOffset(x,y) f.Size=UDim2.fromOffset(w,h) f.BackgroundColor3=col f.BorderSizePixel=0 f.Rotation=rot or 0 f.ZIndex=z or 1 f.Parent=g if cor then local c=Instance.new("UICorner") c.CornerRadius=UDim.new(0,cor) c.Parent=f end return f end
local function txt(g,s,x,y,w,h,col,font) local t=Instance.new("TextLabel") t.BackgroundTransparency=1 t.Position=UDim2.fromOffset(x,y) t.Size=UDim2.fromOffset(w,h) t.Text=s t.TextScaled=true t.Font=font or Enum.Font.GothamBlack t.TextColor3=col t.ZIndex=5 t.Parent=g return t end
local function line(g,pts,th,col,z) for i=1,#pts-1 do local a,b=pts[i],pts[i+1] local dx,dy=b[1]-a[1],b[2]-a[2] fr(g,(a[1]+b[1])/2,(a[2]+b[2])/2,math.sqrt(dx*dx+dy*dy)+th*.96,th,col,math.deg(math.atan2(dy,dx)),th/2,z) end end
local function arc(g,cx,cy,w,h,th,col) local p={} for i=0,12 do local u=i/12*2-1 p[i+1]={cx+u*w/2,cy+h*(1-u*u)} end line(g,p,th,col) end

-- faces: sizes measured from the original (fractions of head width W: eye gap .27, eyes .13x.17, mouth .27, all high on the head)
function R.faces(rig,k)
	for _,c in rig:GetChildren() do if c.Name:match("^Face") then c:Destroy() end end
	local H=rig.Head local W=1.8*k local D=RGB(58,30,22) local r=W/2 local u=500/.8 -- pixels per head width
	local UP,EX=.09,.135 -- face centre above the head's middle, and half the eye gap, in head widths
	-- each eye and the mouth has its own plate lying on the head's curve, so nothing floats off the edge from a side view
	local function plate(x,y) local p=part(rig,"FacePlate",V(.8*W,.8*W,.02),C(),RGB(255,255,255),nil,1) p.Anchored=false p.Massless=true p.CastShadow=false
		local w=Instance.new("Weld") w.Part0=H w.Part1=p w.C0=C(0,y*W,0)*CFrame.Angles(0,-math.asin(x/.5),0)*C(0,0,-r-.012) w.Parent=p
		return function(n) local g=gui(p,Enum.NormalId.Front,500,500,1) g.Name=n g.Enabled=n=="smile" return g end end
	for _,s in {-1,1} do local new=plate(s*EX,UP+.075)
		fr(new("smile"),250,250,.125*u,.17*u,D,0,.0625*u) arc(new("blink"),250,250,.17*u,-.06*u,.036*u,D)
		line(new("laugh"),{{250-.1*u,250+.055*u},{250,250-.06*u},{250+.1*u,250+.055*u}},.05*u,D)
		local g=new("oh") fr(g,250,250,.125*u,.175*u,D,0,.0625*u) arc(g,250,250-.108*u,.12*u,-.03*u,.024*u,D) end
	local new=plate(0,UP-.085) local my=250
	for _,n in {"smile","blink"} do arc(new(n),250,my,.25*u,.085*u,.036*u,D) end
	local g=new("laugh")
	local function D2(col,w0,h0,z,dy) fr(g,250,my+.05*u+(dy or 0),w0,h0,col,0,h0*.48,z) fr(g,250,my+.05*u-h0*.25+(dy or 0),w0,h0*.5,col,0,h0*.16,z) end
	D2(D,.34*u,.19*u,1,-.02*u) D2(RGB(206,26,30),.26*u,.115*u,2,-.02*u)
	g=new("oh") fr(g,250,my+.03*u,.2*u,.17*u,D,0,.085*u) fr(g,250,my+.035*u,.135*u,.105*u,RGB(206,26,30),0,.05*u,2)
end
function R.build()
	local F=workspace.OldSoulsStudy local B=R.props()
	for _,n in {"Nursery","Ward"} do local f=F:FindFirstChild(n) if f then f:Destroy() end end
	local N=Instance.new("Folder") N.Name="Nursery" N.Parent=F local W=Instance.new("Folder") W.Name="Ward" W.Parent=F
	local function put(par,n,cf,s) local m=B[n]:Clone() if s then m:ScaleTo(s) end m:PivotTo(cf) m.Parent=par return m end
	local function tint(m,n,c) for _,p in m:GetDescendants() do if p:IsA("BasePart") and p.Name==n then p.Color=c end end return m end
	---------------- NURSERY: O is the centre of the hero crib's rim; floor at O.y-6.5
	local O=C(300,6.5,0) local fy=-6.5
	local rnd=Random.new(7) local T=5.6
	part(N,"Grout",V(74,.3,60),O*C(8,fy-.10,2),RGB(120,84,56)) 
	for i=-4,8 do for j=-5,5 do local v=rnd:NextNumber(-5,5) part(N,"Tile",V(T-.06,.3,T-.06),O*C(i*T,fy-.07,j*T+(i%2)*T*.45),RGB(232+v,206+v,172+v),M.SmoothPlastic).Reflectance=.025 end end
	-- back wall: painted wainscot, wood ledge, night mural with hills and clouds
	local bz=-24.4 local X=26.6
	part(N,"Wainscot",V(60,5,.6),O*C(0,fy+2.5,bz),RGB(98,98,58)) for i=-13,13 do part(N,"Board",V(.09,4.6,.1),O*C(i*2.2,fy+2.4,bz+.32),RGB(78,80,46)) end
	part(N,"Skirting",V(60,.7,.3),O*C(0,fy+.35,bz+.4),RGB(170,112,64),M.Wood) part(N,"Ledge",V(60,.9,1.1),O*C(0,fy+5.3,bz+.3),RGB(122,100,56),M.Wood) part(N,"LedgeTrim",V(60,.2,1.3),O*C(0,fy+5.85,bz+.3),RGB(140,114,64),M.Wood)
	part(N,"Night",V(47,18,.4),O*C(-3.5,fy+14.6,bz-.5),RGB(22,18,42))
	for i=1,40 do part(N,"Star",V(.12,.12,.05),O*C(rnd:NextNumber(-22,18),fy+rnd:NextNumber(11,22),bz-.27),RGB(255,240,200),M.Neon) end
	local B2=B.Hill for _,h in {{-12,9,5.2},{-1,11,6.2},{11.5,8.5,5.0},{-21,9,6}} do local p=B2.Hill:Clone() p.Size=V(h[2]*2,h[3]*2,.7) p.CFrame=O*C(h[1],fy+5.6,bz+.05) p.Color=RGB(40+h[2],76+h[3]*2,28) p.Parent=N end
	for _,c in {{-14,16.4,1},{-4.5,15,1.05},{5.5,15.9,1.2},{14.5,13.6,.95}} do put(N,"Cloud",O*C(c[1],fy+c[2],bz+.25),c[3]) end
	part(N,"Pilaster",V(6.8,18,.7),O*C(X-3.2,fy+14.6,bz),RGB(206,160,104))
	-- right wall with toy shelves
	part(N,"WallR",V(.6,24,60),O*C(X+.3,fy+12,4),RGB(208,160,102)) part(N,"WainR",V(.7,5,60),O*C(X+.25,fy+2.5,4),RGB(104,78,42)) part(N,"LedgeR",V(1,.5,60),O*C(X,fy+5.2,4),RGB(150,112,64),M.Wood)
	put(N,"ShelfBoard",O*C(X-.8,6.55,-9.5)*CFrame.Angles(0,rad(90),0)).Board.Size=V(12.5,.28,1.7)
	for i,c in {{RGB(222,128,48),RGB(206,110,40)},{RGB(206,92,84),RGB(186,76,72)},{RGB(126,122,132),RGB(108,106,118)},{RGB(132,130,72),RGB(112,112,60)}} do local m=put(N,"Stacker",O*C(X-.9,6.7,-14.3+(i-1)*2.05)) m.A.Color=c[2] m.B.Color=c[1] end
	put(N,"ShelfBoard",O*C(23.6,6.6,bz+1.1)).Board.Size=V(5.4,.28,1.6)
	put(N,"BookSet",O*C(22.6,6.75,bz+1)) put(N,"Tower",O*C(25.6,6.75,bz+1))
	local lamp=part(N,"LampCube",V(1.9,1.8,1.2),O*C(23.1,8.9,bz+1),RGB(255,236,196),M.Neon) pl(lamp,.8,18,RGB(255,196,120))
	put(N,"Dresser",O*C(X-1.6,fy,-19.2)*CFrame.Angles(0,rad(-90),0))
	-- bassinets
	local names={"BABY MILO","BABY ROSA","BABY JUNE","BABY THEO","BABY NOOR","BABY FINN"}
	local function crib(cf,i,girl,card,bundle) local m=put(N,"Crib",cf)
		if card then local h=put(N,"CardHolder",cf*card) local g=gui(h.Holder,Enum.NormalId.Back,360,270,1) g.ZOffset=.05
			fr(g,180,135,344,254,RGB(250,248,246),0,14) fr(g,180,48,344,80,girl and RGB(222,72,112) or RGB(64,156,214),0,14,2) txt(g,girl and "IT'S A GIRL!" or "IT'S A BOY!",30,18,300,60,RGB(255,255,255)) txt(g,names[i],24,104,312,70,RGB(34,30,40)) for q=0,1 do fr(g,120,196+q*26,170,10,RGB(196,192,200),0,5,2) end for _,q in {0,34} do fr(g,270+q,212,20,42,girl and RGB(222,72,112) or RGB(64,156,214),0,10,2) end end
		if bundle then tint(put(N,"Bundle",cf*C(0,-.95,0)),"Blanket",bundle) end return m end
	local endCard=C(.35,-1.0,3.12) local sideCard=C(1.98,-1.0,1.35)*CFrame.Angles(0,rad(90),0)
	crib(O,1,false,sideCard) crib(O*C(5.42,0,.35),2,true,C(1.98,-1,1.35)*CFrame.Angles(0,rad(90),0))
	crib(O*C(10.05,0,-13.2),3,true,endCard,RGB(240,200,196)) crib(O*C(-3.2,0,-14.2),4,false,endCard,RGB(168,200,220))
	crib(O*C(17.2,0,-19.4),5,true,endCard,RGB(150,196,160)) crib(O*C(3.6,0,-21),6,false,endCard,RGB(236,176,120)) crib(O*C(17.8,0,-10.2),1,true,endCard,RGB(240,180,186)) crib(O*C(-9.8,0,-20.5),2,true,endCard,RGB(240,180,186)) crib(O*C(-6.2,0,.2),3,false,nil,RGB(168,200,220))
	local function stand(cf) local m=put(N,"Stand",cf) local g=gui(m.Screen,Enum.NormalId.Back,370,270,.1) local G=RGB(92,255,180) line(g,{{20,110},{90,110},{108,90},{122,150},{140,40},{158,128},{172,110},{220,110}},9,G) txt(g,"142",236,40,120,76,G) txt(g,"98%",250,128,100,50,RGB(96,206,230)) for i=0,11 do local h=22+34*math.abs(math.sin(i*1.7)) fr(g,32+i*17,236-h/2,11,h,RGB(96,206,230)) end return m end
	stand(O*C(15.6,fy,-17.4)*CFrame.Angles(0,rad(-24),0)) stand(O*C(3.0,fy,-18)*CFrame.Angles(0,rad(-4),0))
	-- nursery light: a warm lamp high on the left, a pale pool over the hero crib, amber on the toy wall
	local function spot(par,n,at,to,b,r,a,c,sh) local p=part(par,n,V(.2,.2,.2),CFrame.lookAt(at,to),RGB(255,255,255),nil,1) local l=Instance.new("SpotLight") l.Face=Enum.NormalId.Front l.Brightness=b l.Range=r l.Angle=a l.Color=c l.Shadows=sh~=false l.Parent=p return l end
	spot(N,"Key",(O*C(-5,13,5)).Position,(O*C(4,-3,-5)).Position,1.5,44,86,RGB(255,222,182)) spot(N,"ToyWall",(O*C(12,12,-2)).Position,(O*C(X,4,-12)).Position,1.25,32,70,RGB(255,172,84)) spot(N,"Mural",(O*C(0,12,-12)).Position,(O*C(0,7,bz)).Position,.55,26,110,RGB(255,190,120),false)
	pl(part(N,"Fill",V(.2,.2,.2),O*C(-3,3.5,6),RGB(255,255,255),nil,1),.28,16,RGB(255,226,196))
	---------------- WARD: P is the mattress top at the patient's hips; floor at P.y-2.9
	local P=C(420,2.9,0) local wf=-2.9 local hx,wz,cy=-5.4,-12.4,13.9
	part(W,"Grout",V(30,.3,30),P*C(8,wf-.10,1),RGB(110,72,46)) for i=-3,4 do for j=-3,3 do local v=rnd:NextNumber(-5,5) part(W,"Tile",V(4.4,.3,4.4),P*C(i*4.46+4,wf-.07,j*4.46),RGB(206+v,164+v,122+v)).Reflectance=.03 end end
	part(W,"WallHead",V(.6,17,30),P*C(hx-.3,wf+8.4,2),RGB(228,200,164)) part(W,"Green",V(.2,17,20.4),P*C(hx+.05,wf+8.4,6.4),RGB(116,126,96)) part(W,"GreenTrim",V(.24,17,.14),P*C(hx+.08,wf+8.4,-3.85),RGB(92,100,78))
	part(W,"Stripe",V(.3,1.45,20.4),P*C(hx+.12,5.2,6.4),RGB(228,206,172)) part(W,"StripeLipT",V(.36,.1,20.4),P*C(hx+.14,5.95,6.4),RGB(196,170,136)) part(W,"StripeLipB",V(.36,.1,20.4),P*C(hx+.14,4.46,6.4),RGB(196,170,136)) part(W,"Skirt",V(.4,.8,30),P*C(hx+.1,wf+.4,2),RGB(170,130,94),M.Wood)
	local knob=part(W,"Knob",V(.2,.55,.55),P*C(hx+.3,5.2,1.2),RGB(62,104,186),nil,0,Enum.PartType.Cylinder)
	local strip=part(W,"StripLamp",V(.3,.42,5.2),P*C(hx+.3,8.0,1.3),RGB(255,244,220),M.Neon) pl(strip,.35,10,RGB(255,220,170)) part(W,"StripBack",V(.24,.7,5.5),P*C(hx+.16,8.0,1.3),RGB(206,190,164))
	put(W,"Cabinet",P*C(hx+.85,9.35,-7.9)) put(W,"Outlets",P*C(hx+.1,5.75,-7.3)) put(W,"Sharps",P*C(hx+.4,5.6,-9.65))
	local mon=put(W,"VitalsMonitor",P*C(-4.2,5.95,-3.5)) local g=gui(mon.Glass,Enum.NormalId.Right,520,330,.05) mon.Glass.Name="MonGlass"
	line(g,{{24,96},{350,96}},6,RGB(90,255,140)) line(g,{{24,172},{350,172}},6,RGB(90,220,220)) line(g,{{24,250},{350,250}},6,RGB(240,220,90)) fr(g,130,34,150,38,RGB(210,30,40),0,6) txt(g,"ALARM",66,18,128,32,RGB(255,255,255)) txt(g,"0",400,24,100,84,RGB(90,255,140)) txt(g,"--",400,112,100,60,RGB(90,220,220)) txt(g,"--/--",396,184,110,44,RGB(230,90,150)) fr(g,412,290,50,26,RGB(90,255,120)) fr(g,470,290,50,26,RGB(250,220,60))
	-- window wall
	part(W,"WinWallL",V(3.8,17,.6),P*C(-3.8,wf+8.4,wz-.3),RGB(172,154,150)) for i=0,4 do part(W,"Blind",V(.05,7.2,.1),P*C(-4.9+i*.72,6,wz+.03),RGB(140,124,122)) end
	part(W,"WinTop",V(26,5,.6),P*C(7.5,11.6,wz-.3),RGB(196,174,152)) part(W,"WinLow",V(26,5.2,.6),P*C(7.5,-.3,wz-.3),RGB(214,194,172)) part(W,"WinR",V(8,17,.6),P*C(14,wf+8.4,wz-.3),RGB(214,196,178))
	part(W,"Valance",V(26,.5,1.1),P*C(7.4,12.75,wz+.4),RGB(120,102,92)) part(W,"ValanceB",V(26,1.6,.5),P*C(7.4,10.3,wz+.2),RGB(204,184,160)) part(W,"Sill",V(12.6,.35,1.3),P*C(4.2,2.45,wz+.4),RGB(236,216,190))
	for _,x in {-2.0,-.15,4.2,8.3,10} do part(W,"Mullion",V(.28,7.4,.4),P*C(x,6,wz),RGB(236,216,190)) end
	part(W,"Sky",V(40,26,.4),P*C(6,6,wz-5),RGB(20,27,50)) for c=0,26 do for q=0,13 do if rnd:NextNumber()<((c//4+q//5)%2==0 and .32 or .05) then part(W,"Lit",V(.36,.46,.1),P*C(-4+c*.62,1.4+q*.8,wz-4.75),RGB(255,236,170),M.Neon) end end end
	part(W,"Ceiling",V(30,.4,30),P*C(8,cy+.2,1),RGB(150,102,48)) put(W,"CeilingPanel",P*C(-1.75,cy-.05,-10.2)*CFrame.Angles(0,rad(0),0)) put(W,"CeilingPanel",P*C(4.6,cy-.05,-2)) part(W,"WallFar",V(.6,17,30),P*C(20,wf+8.4,2),RGB(214,190,160))
	put(W,"Bed",P) put(W,"Patient",P) put(W,"Nightstand",P*C(-.9,1.45,-4.7)) put(W,"Flowers",P*C(-.3,1.45,-4.2),.82) part(W,"Card",V(.7,.9,.06),P*C(-1.5,1.95,-4.1)*CFrame.Angles(rad(-10),rad(20),0),RGB(250,226,150))
	-- visitor, seated, looking at the patient
	local vc=P*C(2.15,2.5,-3.75)*CFrame.Angles(0,rad(62),0) local vf=Instance.new("Folder") vf.Name="Visitor" vf.Parent=W local coat,skin=RGB(246,238,226),RGB(236,182,138)
	part(vf,"Torso",V(2,2,1),vc*C(0,-1.75,0),coat,M.Fabric) for _,s in {-1,1} do part(vf,"Arm",V(1,2,1),vc*C(1.5*s,-1.7,-.25)*CFrame.Angles(rad(24),0,0),coat,M.Fabric) part(vf,"Leg",V(1,1,2),vc*C(.5*s,-2.6,-1),RGB(84,92,128),M.Fabric) end
	local h=part(vf,"Head",V(2,1,1),vc*C(0,-.1,0),skin) local sm=Instance.new("SpecialMesh") sm.MeshType=Enum.MeshType.Head sm.Scale=V(1.25,1.25,1.25) sm.Parent=h
	put(vf,"Hair",vc*C(0,.22,.14)*CFrame.Angles(0,rad(90),0)) part(vf,"Seat",V(2.6,.4,2.4),vc*C(0,-3.3,0),RGB(196,186,178),M.Fabric) part(vf,"SeatBack",V(2.6,2.4,.3),vc*C(0,-2.1,1.05),RGB(196,186,178),M.Fabric)
	spot(W,"Key",(P*C(2,12.5,-4)).Position,(P*C(-1,0,0)).Position,.55,30,120,RGB(255,222,178)) pl(part(W,"FillW",V(.2,.2,.2),P*C(3,4.5,6),RGB(255,255,255),nil,1),.22,20,RGB(255,214,168)) pl(part(W,"PanelGlow",V(.2,.2,.2),P*C(-1.7,12.4,-9.5),RGB(255,255,255),nil,1),.4,15,RGB(255,200,140))
	---------------- babies
	local k=.72 local Bb=F.Baby
	-- fresh joints and animator, so no pose from an earlier animation preview stays stuck in them
	local ac=Bb:FindFirstChildWhichIsA("AnimationController") if ac then ac:Destroy() end
	for _,m in Bb:GetDescendants() do if m:IsA("Motor6D") then local w=Instance.new("Motor6D") w.Name=m.Name w.Part0=m.Part0 w.Part1=m.Part1 w.C0=m:GetAttribute("Rest") w.C1=m.C1 w:SetAttribute("Rest",w.C0) local par=m.Parent m:Destroy() w.Parent=par end end
	ac=Instance.new("AnimationController") Instance.new("Animator").Parent=ac ac.Parent=Bb
	 for _,n in {"Pink"} do local q=F:FindFirstChild(n) if q then q:Destroy() end end
	Bb.HumanoidRootPart.CFrame=O*CFrame.fromMatrix(V(-.12,-.85,.35),V(-1,0,0),V(0,0,-1),V(0,-1,0))
	for _,p in Bb:GetChildren() do if p:IsA("BasePart") then if p.Name=="Head" then p.Color=RGB(255,226,164) p.Material=M.SmoothPlastic elseif p.Name~="FacePlate" then p.Color=RGB(122,168,200) end end end
	R.faces(Bb,k) local pk=Bb:Clone() pk.Name="Pink" if pk:FindFirstChild("AnimSaves") then pk.AnimSaves:Destroy() end
	for _,m in pk:GetDescendants() do if m:IsA("Motor6D") then m.C0=m:GetAttribute("Rest") if m.Name:find("Shoulder") then m.C0*=CFrame.Angles(0,0,rad(m.Name:find("Right") and 14 or -14)) elseif m.Name=="Neck" then m.C0*=CFrame.Angles(0,rad(-14),0) end end end
	for _,p in pk:GetChildren() do if p:IsA("BasePart") and p.Name~="Head" and p.Name~="FacePlate" then p.Color=RGB(232,140,150) end end for _,g in pk:GetDescendants() do if g:IsA("SurfaceGui") and g.Parent.Name=="FacePlate" then g.Enabled=g.Name=="blink" end end
	pk.Parent=F pk.HumanoidRootPart.CFrame=O*C(5.42,0,.35)*CFrame.fromMatrix(V(-.1,-.85,.35),V(-1,0,0),V(0,0,-1),V(0,-1,0))
	-- pillow in the two front cribs
	for _,x in {0,5.42} do put(N,"PillowRib",O*C(x,-1.06,x>0 and -1.35 or -1.7)) end local sh=F.Soul.Shell sh.Material=M.SmoothPlastic sh.Reflectance=0 local rim=F.Soul:FindFirstChild("Rim") or sh:Clone() rim.Name="Rim" rim.Material=M.ForceField rim.Transparency=0 rim.Parent=F.Soul
	return "room built: "..#N:GetDescendants().." + "..#W:GetDescendants()
end
return R
