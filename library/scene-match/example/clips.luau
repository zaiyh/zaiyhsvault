-- Saves the scripted acting as normal Roblox clips on the rig (Baby.AnimSaves), then plays one on a copy and measures every joint against the script.
local M=require(game:GetService("ServerStorage").OldSoulsAnims:Clone()) local B=workspace.OldSoulsStudy.Baby
local o=B:FindFirstChild("AnimSaves") if o then o:Destroy() end local sv=Instance.new("Model") sv.Name="AnimSaves" sv.Parent=B
for _,sh in {"dive","laugh"} do local k=Instance.new("KeyframeSequence") k.Name=sh=="dive" and "SoulHit" or "LaughKick" k.Loop=sh=="laugh" k.Priority=Enum.AnimationPriority.Action
 local len=sh=="laugh" and 1.44 or M.length[sh] local n=math.floor(len*30+.5)
 for i=0,n do local t=i/30 local p=M.baby(sh,t) local f=Instance.new("Keyframe") f.Time=t
  local function P(nm,cf,par) local q=Instance.new("Pose") q.Name=nm q.CFrame=cf q.Weight=1 q.EasingStyle=Enum.PoseEasingStyle.Linear if par:IsA("Keyframe") then par:AddPose(q) else par:AddSubPose(q) end return q end
  local r=P("HumanoidRootPart",CFrame.new(),f) local T=P("Torso",p.RootJoint,r) P("Head",p.Neck,T) for _,x in {"Right","Left"} do P(x.." Arm",p[x.." Shoulder"],T) P(x.." Leg",p[x.." Hip"],T) end k:AddKeyframe(f) end k.Parent=sv end

local T=B:Clone() T.Name="ClipTest" T.Parent=workspace local ac=T:FindFirstChildWhichIsA("AnimationController") local an=Instance.new("Animation") an.AnimationId=game:GetService("KeyframeSequenceProvider"):RegisterKeyframeSequence(sv.LaughKick)
local A=ac.Animator local tr=A:LoadAnimation(an) local w=os.clock() while tr.Length==0 and os.clock()-w<5 do task.wait() end tr:Play(0,1,0) tr.TimePosition=.5 A:StepAnimations(0)
local p=M.baby("laugh",.5) local worst=0 for _,m in T:GetDescendants() do if m:IsA("Motor6D") then local _,a=p[m.Name]:ToObjectSpace(m.Transform):ToAxisAngle() worst=math.max(worst,math.deg(math.abs(a))) end end T:Destroy()
return ("clips saved %d+%d keys, worst joint %.2f deg"):format(#sv.SoulHit:GetKeyframes(),#sv.LaughKick:GetKeyframes(),worst)
