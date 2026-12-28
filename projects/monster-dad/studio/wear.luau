-- Puts the painted costume on an R6 rig: every piece is welded to its body part, so any R6 pose carries it.
local SS = game.ServerStorage local PM = require(SS.PaintedMesh:Clone()) local W = workspace
local old = W:FindFirstChild("SuitTest") if old then old:Destroy() end local F = Instance.new("Folder", W) F.Name = "SuitTest"
local MAP = { head = "Head", torso = "Torso", armL = "Left Arm", armR = "Right Arm", legL = "Left Leg", legR = "Right Leg" }
local d = Instance.new("HumanoidDescription") for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = Color3.fromRGB(232, 184, 148) end
local function rig(x, worn)
	local r = game.Players:CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) r.Name = "Rig" .. x r.Parent = F
	r.HumanoidRootPart.Anchored = true r:PivotTo(CFrame.new(x, 3, 0) * r.HumanoidRootPart.CFrame:ToObjectSpace(r:GetPivot())) local n = 0
	if worn then
		local parts = PM.build(SS.MeshData.suit, r)
		for o, L in parts do local limb = r[MAP[o]] for _, p in L do
			p.CFrame = r.Torso.CFrame * CFrame.new(0, -3, 0) * CFrame.new(p:GetAttribute("Mid")) p.Material = Enum.Material.SmoothPlastic
			local w = Instance.new("WeldConstraint") w.Part0 = limb w.Part1 = p w.Parent = p p.Anchored = false n += 1 end if o ~= "head" then limb.Transparency = 1 end end
	end return r, n
end
local a = rig(-4, false) local b, n = rig(0, true) local c = rig(5, true)
local function turn(m, j, r) m.Torso[j].C0 *= r end
turn(c, "Right Shoulder", CFrame.Angles(0, 0, 1.9)) turn(c, "Left Shoulder", CFrame.Angles(0, 0, -1.2)) turn(c, "Right Hip", CFrame.Angles(0, 0, .45)) turn(c, "Left Hip", CFrame.Angles(0, 0, .4)) turn(c, "Neck", CFrame.Angles(0, 0, .3))
local g = Instance.new("Part") g.Name = "Floor" g.Size = Vector3.new(60, 1, 60) g.Position = Vector3.new(0, -.5, 0) g.Anchored = true g.Color = Color3.fromRGB(120, 140, 120) g.Material = Enum.Material.SmoothPlastic g.Parent = F
local L = game.Lighting L.ClockTime = 14 L.Brightness = 2.2 L.Ambient = Color3.fromRGB(110, 110, 125) L.OutdoorAmbient = Color3.fromRGB(120, 120, 135)
pcall(function() settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21 end)
local cam = W.CurrentCamera cam.CameraType = Enum.CameraType.Scriptable cam.FieldOfView = 40 cam.CFrame = CFrame.lookAt(Vector3.new(-2, 4.2, -17), Vector3.new(.8, 3.2, 0))
return n .. " meshes worn; size of head mesh " .. tostring(b.head_cloth.Size)
