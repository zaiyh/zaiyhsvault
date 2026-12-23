-- One More Second: the wrist grab (s59, frame 45) posed as a STILL on grey, to prove the reach solve and the grip
-- before any animation is made. Eli faces +X, The Man faces -X, the lens stands on +Z (Eli's right, The Man's left).
-- Arms are aimed by rotating each R6 arm about its shoulder; the gauntlet is placed so its closed channel is centred
-- on the grip band of Eli's sleeve, then The Man's root is moved until his shoulder is one arm from the wrist.
-- Returns the errors of the solve in studs. T (grip 0..1) can be changed at the top for the open-hand frame.
local T = 1
local SS = game.ServerStorage
local Rig = require(SS.OMSRig)
local props = workspace.OMS_Props
local old = props:FindFirstChild("GrabTest"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "GrabTest"; root.Parent = props
local O = Vector3.new(46040, 0, 6075)
local pad = Instance.new("Part"); pad.Anchored = true; pad.Size = Vector3.new(40, 1, 30); pad.CFrame = CFrame.new(O + Vector3.new(0, -0.5, 0)); pad.Color = Color3.fromRGB(128, 128, 132); pad.Name = "Pad"; pad.Parent = root
local wall = pad:Clone(); wall.Size = Vector3.new(40, 16, 1); wall.CFrame = CFrame.new(O + Vector3.new(0, 8, -9)); wall.Name = "Backdrop"; wall.Parent = root

local function stand(name, cf)
  local m = SS.OMS_Cast[name]:Clone(); m.Parent = root; m:PivotTo(cf + Vector3.new(0, 10, 0))
  local low = math.huge
  for _, p in m:GetDescendants() do if p:IsA("BasePart") and (p.Name:find("Leg") or p.Parent.Name == "Shoe") then low = math.min(low, p.Position.Y - p.Size.Y / 2) end end
  m:PivotTo(m:GetPivot() * CFrame.new(0, -low, 0)); return m
end
local function shoulder(m, side) local j = m.Torso[side .. " Shoulder"]; return (m.Torso.CFrame * j.C0).Position, m.Torso.CFrame * j.C0 * j.C1:Inverse() end
local function aim(m, side, target)   -- point the arm's long axis from the shoulder at target; returns hand end, axis
  local p, rest = shoulder(m, side); local arm = m[side .. " Arm"]
  local d0 = -rest.UpVector; local d = (target - p).Unit
  local axis = d0:Cross(d); local rot = axis.Magnitude < 1e-4 and CFrame.new() or CFrame.fromAxisAngle(axis.Unit, math.acos(math.clamp(d0:Dot(d), -1, 1)))
  arm.CFrame = CFrame.new(p) * rot * CFrame.new(-p) * rest
  local pivotToEnd = arm.Size.Y - (p - (rest.Position + rest.UpVector * arm.Size.Y / 2)).Magnitude   -- shoulder joint sits a little below the arm's top
  return p + d * pivotToEnd, d, p
end
local function facing(x, look) return CFrame.lookAt(O + Vector3.new(x, 0, 0), O + Vector3.new(x + look, 0, 0)) end

local eli = stand("Eli", facing(0, 1))
local k = eli:GetScale()
local tc = eli.Torso.CFrame
-- the device in the LEFT fist, low and forward on the far side, its face turned to his right hand; the right hand
-- stops 0.35 short of the button. The device model stands upright: pivot at its base, button at (0, 0.92, -0.22), face -Z.
local rshP = select(1, shoulder(eli, "Right"))
local reachR = eli["Right Arm"].Size.Y * 0.87
local Bdir = (tc * (Vector3.new(-0.55, -0.55, -1.35) * k) - rshP).Unit        -- torso frame: +X his right, -Z forward
local B = rshP + Bdir * (reachR + 0.35)                                       -- the button
local rhEnd, rdir, rsh = aim(eli, "Right", B)
local n = -rdir                                                               -- the device's face looks back up his arm
local top = Vector3.new(1, 0, 0); top = (top - n * top:Dot(n)).Unit           -- screen end points away from him
local devRot = CFrame.fromMatrix(Vector3.zero, top:Cross(-n), top, -n)
local dev = props.OMS_Button:Clone(); dev.Parent = root
dev:PivotTo(CFrame.new(B - devRot * Vector3.new(0, 0.92, -0.22)) * devRot)
aim(eli, "Left", B - n * 0.3 - top * 0.35)
local gap = (rhEnd - B).Magnitude
-- grip band: 0.5 stud up the sleeve from the end of Eli's right arm
local G = rhEnd - rdir * 0.5

local man = stand("Man", facing(3.9, -1) * CFrame.new(0.9, 0, 0))   -- set back from the lens (his own right is -Z) so his body leaves Eli's face clear
man:PivotTo(man:GetPivot() * CFrame.Angles(math.rad(-7), 0, 0))       -- leans in over the boy
local g = SS.OMS_Kit.Gauntlet:Clone(); g.Parent = root
local s = g:GetAttribute("Sleeve"); local PH, FT = 1.05, 0.27
local chan = Vector3.new(0, -PH + FT - 0.02 + 1.02 * s / 2, 0.18 + 1.02 * s / 2)   -- centre of the closed channel in the wrist frame
local W, err, ref = nil, 0, G
local rf = rdir * Vector3.new(1, 0, 1)
for i = 1, 30 do   -- two things must both be true: his shoulder lies square to the sleeve at the wrist, and one arm away from it
  local msh = select(1, shoulder(man, "Left"))
  local u = (msh - ref); u = (u - rdir * u:Dot(rdir)).Unit           -- forearm direction, square to the sleeve
  local X = rdir; local Z = X:Cross(u); if Z.Z < 0 then X = -X; Z = -Z end   -- palm toward the lens (+Z): the sleeve lies on the palm and the fingers wrap over it in clear view (palm-up hid them behind the back plate)
  local rotW = CFrame.fromMatrix(Vector3.zero, X, u, Z)
  W = CFrame.new(G - rotW * chan) * rotW; ref = W.Position
  local off = (msh - W.Position):Dot(rdir)                            -- how far his shoulder is from the square plane
  man:PivotTo(man:GetPivot() - rf.Unit * (off / rf.Magnitude) * 0.7)
  msh = select(1, shoulder(man, "Left"))
  local reach = man["Left Arm"].Size.Y * 0.86                         -- the cuff swallows the last part of his arm
  local need = (msh - W.Position).Magnitude - reach
  local side = Vector3.new(-rf.Z, 0, rf.X).Unit; if side:Dot((W.Position - msh) * Vector3.new(1, 0, 1)) < 0 then side = -side end
  man:PivotTo(man:GetPivot() + side * need * 0.7)                     -- slide along the plane, so the first rule stays true
  err = math.abs(need) + math.abs(off)
  if err < 0.01 then break end
end
aim(man, "Left", W.Position)
Rig.gauntlet(g, W, T)
-- Eli looks up at the mask: head and everything on it turn together
do
  local head = eli.Head; local neck = (eli.Torso.CFrame * eli.Torso.Neck.C0).Position
  local turn = CFrame.new(neck) * CFrame.Angles(0, 0, math.rad(20)) * CFrame.new(-neck)
  for _, p in eli:GetDescendants() do
    if p:IsA("BasePart") and (p == head or (p.Parent:IsA("Accessory") and (p:FindFirstChild("AccessoryWeld") and p.AccessoryWeld.Part0 == head))) then p.CFrame = turn * p.CFrame end
  end
end
root:SetAttribute("Grip", G); root:SetAttribute("Mid", (eli.Torso.Position + man.Torso.Position) / 2)
return string.format("gap hand-button %.2f | shoulder-wrist error %.3f | roots %.2f apart | grip at %s", gap, err, (eli:GetPivot().Position - man:GetPivot().Position).Magnitude, tostring(G - O))
