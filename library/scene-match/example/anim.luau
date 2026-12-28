-- Three moves studied from the first 10 seconds of Old Souls. M.pose(shot, t) poses everything for time t (seconds).
-- shots: "dive" 1.90 s, "laugh" 1.33 s, "jump" 0.80 s
local M={} M.length={dive=1.9,laugh=1.3333,jump=.8}
local V,C,A,rad,sin,pi=Vector3.new,CFrame.new,CFrame.Angles,math.rad,math.sin,math.pi
local F=workspace.OldSoulsStudy local X,Baby=F.Soul,F.Baby
local function cl(x) return math.clamp(x,0,1) end
local function sm(x) x=cl(x) return x*x*(3-2*x) end
local function out(x) return 1-(1-cl(x))^3 end
local function inn(x) return cl(x)^2.4 end
local function lerp(a,b,x) return a+(b-a)*x end
local HIDE=C(300,-60,0)
local lights=game:GetService("Lighting")
local cc=lights:FindFirstChild("OldSoulsFlash") or Instance.new("ColorCorrectionEffect") cc.Name="OldSoulsFlash" cc.Parent=lights
M.cc=cc
local function put(n,cf,size,tr,col) local p=X[n] p.CFrame=cf if size then p.Size=size end p.Transparency=tr or 0 if col then p.Color=col end end
local function orb(pos,s,look,shell,tint)
	if s<.02 then for _,n in {"Shell","Rim","Core","Glint1","Glint2","Glint3"} do put(n,HIDE) end X.Core.PointLight.Enabled=false return end
	X.Core.PointLight.Enabled=true X.Core.PointLight.Color=tint
	local f=CFrame.lookAt(pos,look)
	put("Shell",f,V(1,1,1)*s,.58,shell:Lerp(Color3.new(.2,.24,.16),.35)) put("Rim",f,V(1,1,1)*s*1.015,0,shell) put("Core",f,V(1,1,1)*s*.46,0)
	put("Glint1",f*C(-.24*s,.27*s,-.33*s),V(1,1,1)*s*.13,.05) put("Glint2",f*C(-.34*s,.1*s,-.35*s),V(1,1,1)*s*.06,.1) put("Glint3",f*C(.3*s,-.28*s,-.28*s),V(1,1,1)*s*.07,.1) end
local function motes(c,t,look,amt,col) for i=1,26 do local a,b=i*2.4,(i*.618)%1 local r=1+1.9*((i*.37)%1)
	put("Mote"..i,C(c+V(math.cos(a+t*.5)*r,-1+2.8*b+.45*t,math.sin(a+t*.5)*r)),V(1,1,1)*(.05+.09*((i*.77)%1))*amt,0,col) end end
local function spark(i,pos,s,spin,look,col) if s<=.02 then put("SparkA"..i,HIDE) put("SparkB"..i,HIDE) return end
	local f=CFrame.lookAt(pos,look)*A(0,0,spin) put("SparkA"..i,f,V(s,s*.13,.04),0,col) put("SparkB"..i,f,V(s*.13,s,.04),0,col) end
local function noRays() for i=1,12 do put("Ray"..i,HIDE) end end local function noRing() for i=1,64 do put("Ring"..i,HIDE) end end
local function ring(cf,r,w,tr,col,half) for i=1,64 do local a=i/64*2*pi if half and math.cos(a)<-.05 then put("Ring"..i,HIDE) continue end put("Ring"..i,cf*A(0,0,a)*C(0,r,0),V(2*r*math.tan(pi/64)*1.04,w,.05),tr,col) end end
local function face(n) for _,g in Baby:GetDescendants() do if g:IsA("SurfaceGui") and g.Parent.Name=="FacePlate" then g.Enabled=g.Name==n end end end
local J={} for _,m in Baby:GetDescendants() do if m:IsA("Motor6D") then J[m.Name]=m end end
-- the baby's acting, as joint offsets, so it can also be saved as a normal Roblox animation
function M.baby(shot,t)
	local p={RootJoint=C(),Neck=C(),["Right Shoulder"]=A(0,0,rad(7)),["Left Shoulder"]=A(0,0,rad(-7)),["Right Hip"]=C(),["Left Hip"]=C()} local fc="smile"
	if shot=="dive" then
		local br=sin(t*2*pi/1.6)*1.5 p.Neck=A(rad(br-9*sm((t-.1)/.5)),rad(-14),0)
		if t>.62 and t<.76 then fc="blink" end
		if t>=1.2 then fc="oh" local h=t-1.2 local k=math.exp(-h*5)*math.cos(h*16) local on=out(h/.1)   -- hit: jolt, overshoot, settle
			p.RootJoint=A(rad(5*on*k),0,0) p.Neck=A(rad(-9-9*on-9*on*k),rad(-14+4*on),rad(4*on))
			p["Right Shoulder"]=A(rad(5*on+12*on*k),0,rad(7+7*on)) p["Left Shoulder"]=A(rad(5*on+12*on*k),0,rad(-7-7*on))
			p["Right Hip"]=A(rad(14*on*k),0,0) p["Left Hip"]=A(rad(10*on*k),0,0) end
	elseif shot=="laugh" then fc="laugh"
		local w=2*pi/.36 local s=sin(t*w+1.2+pi) local s2=sin(t*w+.5+pi)      -- one kick per 0.36 s, arms trail the legs
		p["Right Hip"]=A(rad(22+22*s),0,0) p["Left Hip"]=A(rad(22-22*s),0,0)
		p["Right Shoulder"]=A(rad(54-14*s2),0,rad(12+5*s2)) p["Left Shoulder"]=A(rad(54+14*s2),0,rad(-12+5*s2))
		p.RootJoint=A(0,0,rad(2.5*s2)) p.Neck=A(rad(-20+4*sin(t*w*2)),0,rad(-4*s2)) end
	return p,fc end
-- cameras solved from the original's own frames: x,y,z,yaw,pitch,roll,fov (radians), relative to each room's origin
local CAM={dive={{.10,{-8.1735,5.7042,4.7820,0.9875,-0.3890,0.0770,1.0028}},{1.633,{-5.3552,5.1213,5.6113,0.7080,-0.5491,-0.1069,1.0015}}},laugh={{0,{-1.3181,8.1937,4.9085,0.3305,-0.9904,0.0265,1.0305}},{.45,{-1.2922,8.0331,4.8122,0.3305,-0.9904,0.0865,0.9605}}},jump={{.10,{3.7288,2.1280,5.6510,-0.6631,-0.0725,-0.0400,1.4128}},{.40,{4.0374,2.7722,6.3484,-0.4970,-0.0141,0.0078,1.2801}},{.70,{4.1876,2.5533,7.1530,-0.3565,0.1256,-0.0292,1.1581}}}}
local ORG={dive=C(300,6.5,0),laugh=C(300,6.5,0),jump=C(420,2.9,0)}
local function camera(shot,t) local K=CAM[shot] local a,b=K[1],K[2] if K[3] and t>K[2][1] then a,b=K[2],K[3] end
	local u=math.clamp((t-a[1])/(b[1]-a[1]),-.35,1.3) if shot=="laugh" then u=out(u) elseif shot=="dive" then u=.35*u+.65*sm(u) end
	local q={} for i=1,7 do q[i]=lerp(a[2][i],b[2][i],u) end return ORG[shot]*C(q[1],q[2],q[3])*A(0,-q[4],0)*A(q[5],0,0)*A(0,0,q[6]),math.deg(q[7]) end
function M.pose(shot,t)
	noRays() noRing() local O=ORG[shot] local cf,fov=camera(shot,t) local eye=cf.Position
	if shot~="jump" then local p,fc=M.baby(shot,t) for n,c in p do J[n].Transform=C() J[n].C0=J[n]:GetAttribute("Rest")*c end face(fc) end
	if shot=="dive" then
		local chest=(O*C(0,-.55,.75)).Position local hover=(O*C(.2,2.95+.16*sm(t/.65),-.2)).Position
		local d=inn((t-.62)/.52) local pos=hover:Lerp(chest,d) local size=2.36*(1-.3*d)*(1-sm((t-1.02)/.14))
		orb(pos,size,eye,Color3.fromRGB(172,214,184),Color3.fromRGB(235,255,236)) motes(hover+V(1.2,.4,0),t,eye,.6,Color3.fromRGB(255,244,190))
		for i=1,3 do local a=i*2.1+t*.8 spark(i,pos+V(math.cos(a)*1.7,sin(a*1.3)*1.5,sin(a)*1.7),t<1.1 and (.72+.12*sin(t*9+i)) or 0,t*1.3+i,eye) end
		local h=t-1.2
		if h>=0 then local fade=1-cl(h/.62)
			for i=1,12 do local az=i/12*2*pi local dir=V(math.cos(az)*.7,1,sin(az)*.7).Unit local a,b=.8+4.4*out(h/.3),1+5.6*out(h/.16) local L=(b-a)*fade
				if L>.05 then local q=chest+dir*(a+L/2) put("Ray"..i,CFrame.lookAt(q,q+dir),V(.02+.09*fade,.02+.09*fade,L),1-math.min(1,fade*1.6),Color3.fromRGB(255,252,240)) end end
			if h<.6 then ring(C(chest+V(0,.35,0))*A(pi/2,0,0),.8+6.4*out(h/.6),.3*(1-h/.8),.05+.6*cl(h/.6-.4),Color3.fromRGB(255,252,240)) end
			for i=4,6 do local a=i*2.2 spark(i,chest+V(math.cos(a)*(1+2.8*out(h/.4)),1.5,sin(a)*(1+2.8*out(h/.4))),.7*fade,h*4,eye) end
		else for i=4,6 do spark(i,HIDE.Position,0,0,eye) end end
		local f=h>=0 and (cl(h/.07)*(1-.4*sm((h-.1)/.6))) or 0 cc.Brightness=.27*f cc.Contrast=.12-.2*f cc.Saturation=-.02-.2*f cc.TintColor=Color3.new(1,lerp(.96,.98,f),lerp(.88,.95,f))
	elseif shot=="laugh" then
		orb(HIDE.Position,0,eye,nil,nil) motes((O*C(0,.9,0)).Position,t,eye,.45,Color3.fromRGB(255,240,190))
		for i=1,6 do local a=i*1.05 local k=1-cl(t/.36) spark(i,(O*C(math.cos(a)*1,.0+t,sin(a)*.9)).Position,.36*k,t*4+i,eye) end
		local f=1-sm((t-.12)/.2) cc.Brightness=.1+.16*f cc.Contrast=.12-.2*f cc.Saturation=lerp(.12,-.2,f) cc.TintColor=Color3.new(1,lerp(.84,.98,f),lerp(.54,.95,f))
	else
		local chest=(O*C(-1,1.15,0)).Position local h=t-.06 local up=out(h/.27) local g=sm((t-.45)/.33)
		local q=chest:Lerp((O*C(-.5,4.65,-.3)).Position,up)+V(0,.12*sin(cl((h-.2)/.3)*pi),0) q=q:Lerp((O*C(-.7,6.7,-10)).Position,g*g)
		local s=h<0 and 0 or lerp(.8,1.42,up)*(1-.2*g)
		orb(q,s,eye,Color3.fromRGB(236,160,60),Color3.fromRGB(255,206,110)) motes(q-V(0,.4,0),t,eye,h<0 and .01 or .5*(1-.6*g),Color3.fromRGB(255,232,130))
		for i=1,6 do local a=i*1.05+t spark(i,q+V(math.cos(a)*1.1,sin(a)*1.1,.2),h<0 and 0 or .36*(1-g),t*5+i,eye,Color3.fromRGB(255,240,180)) end
		if h>=0 then local fade=1-cl(h/.46)
			for i=1,12 do local a=rad(-80+(i-1)*160/11) local dir=V(sin(a),math.cos(a),.12).Unit local L=2.1*out(h/.08)*fade local st=.35+1.5*out(h/.35)
				if L>.05 then local c=chest+dir*(st+L/2) put("Ray"..i,CFrame.lookAt(c,c+dir),V(.07,.07,L),0,i%2==0 and Color3.fromRGB(255,220,60) or Color3.fromRGB(255,244,214)) end end
			ring(C(chest+V(-.3,-.45,.1)),.4+2.9*out(h/.62),.11*(1-.4*cl(h/.7)),.05+.5*cl((h-.35)/.35),Color3.fromRGB(255,222,40),true) end
		local f=h>=0 and cl(h/.04)*(1-.6*sm((h-.08)/.5)) or 0 cc.Brightness=.02*f-.02 cc.Contrast=.14 cc.Saturation=.04+.12*f cc.TintColor=Color3.new(1,lerp(.95,.9,f),lerp(.86,.42,f)) end
	local pl=X.Core.PointLight local jf=shot=="jump" and t>=.1 and 1-sm((t-.12)/.4) or 0 pl.Brightness=(shot=="jump" and 1.1 or 1.5)+.9*jf pl.Range=9+9*jf
	local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=fov c.CFrame=cf c.Focus=cf*C(0,0,-8)
end

local L=lights
function M.look(on)  -- the lamp-lit look; off puts the place's own lighting back
	local want={ClockTime=0,Brightness=0,Ambient=Color3.fromRGB(66,54,46),OutdoorAmbient=Color3.fromRGB(66,54,46),ExposureCompensation=0}
	local key={ClockTime="clock",Brightness="bright",Ambient="amb",OutdoorAmbient="out",ExposureCompensation="exp"}
	if not L:GetAttribute("OS_saved") then L:SetAttribute("OS_saved",true) for k,v in key do L:SetAttribute("OS_"..v,L[k]) end
		L:SetAttribute("OS_bi",L.Bloom.Intensity) L:SetAttribute("OS_bs",L.Bloom.Size) L:SetAttribute("OS_bt",L.Bloom.Threshold) L:SetAttribute("OS_dof",L.DepthOfField.Enabled) end
	for k,v in key do L[k]=on and want[k] or L:GetAttribute("OS_"..v) end
	L.Bloom.Intensity=on and .35 or L:GetAttribute("OS_bi") L.Bloom.Size=on and 22 or L:GetAttribute("OS_bs") L.Bloom.Threshold=on and 1.9 or L:GetAttribute("OS_bt")
	L.DepthOfField.Enabled=(not on) and L:GetAttribute("OS_dof") cc.Enabled=on
	if not on then for k in L:GetAttributes() do if k:sub(1,3)=="OS_" then L:SetAttribute(k,nil) end end end
end
function M.play(only,times)  -- M.play() runs all three; M.play("laugh",4) loops one
	if not shared.OldSoulsMeshes then require(game:GetService("ServerStorage").OldSoulsRoom:Clone()).build() end
	local c=workspace.CurrentCamera local c0,f0,ty=c.CFrame,c.FieldOfView,c.CameraType M.look(true)
	local ok,err=pcall(function() for _=1,times or 1 do for _,s in only and {only} or {"dive","laugh","jump"} do
		local t0=os.clock() repeat M.pose(s,math.min(os.clock()-t0,M.length[s])) task.wait() until os.clock()-t0>=M.length[s] end end end)
	M.look(false) c.CameraType=ty c.CFrame=c0 c.FieldOfView=f0 if not ok then warn(err) end
end
return M
