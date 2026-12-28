-- Test stage: the monster at full height beside Dad in his costume. Plain ground, daylight.
local SS, W, L = game.ServerStorage, workspace, game.Lighting
for _, n in { "BeastTest" } do local o = W:FindFirstChild(n) if o then o:Destroy() end end
local F = Instance.new("Folder", W) F.Name = "BeastTest"
local B = require(SS.Beast:Clone()).build(F, 2.7) B:place(CFrame.new(0, 0, 0))
B:pose { uarmL = CFrame.Angles(-.15, 0, -.22), uarmR = CFrame.Angles(.35, 0, .28), farmL = CFrame.Angles(.35, 0, 0), farmR = CFrame.Angles(.75, 0, 0), head = CFrame.Angles(-.12, 0, 0) }
local st = W:FindFirstChild("SuitTest") if st then local d = st:FindFirstChild("Rig0") for _, c in st:GetChildren() do if c ~= d and c.Name ~= "Floor" then c:Destroy() end end
	st.Floor.Size = Vector3.new(500, 1, 500) st.Floor.Color = Color3.fromRGB(104, 140, 84) st.Floor.Material = Enum.Material.Grass d.HumanoidRootPart.CFrame = CFrame.new(-11, 3, -17) * CFrame.Angles(0, -.5, 0) end
for _, c in L:GetChildren() do c:Destroy() end
L.GlobalShadows = true L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true L.ShadowSoftness = .15 L.ClockTime = 15.2 L.GeographicLatitude = 25 L.Brightness = 3.2 L.ExposureCompensation = .3 L.EnvironmentDiffuseScale = .6 L.EnvironmentSpecularScale = .5 L.Ambient = Color3.fromRGB(95, 95, 112) L.OutdoorAmbient = Color3.fromRGB(125, 125, 145)
local a = Instance.new("Atmosphere", L) a.Density = .28 a.Color = Color3.fromRGB(200, 215, 235) a.Haze = 1
local c = Instance.new("ColorCorrectionEffect", L) c.Contrast = .08 c.Saturation = .05 local b = Instance.new("BloomEffect", L) b.Intensity = .3 b.Size = 20 b.Threshold = 1.6
L:SetMinutesAfterMidnight(15.2 * 60)
SS:SetAttribute("n", #F:GetDescendants()) _G.Beast = B
return ("descendants %d viewport %s sun %s"):format(#F:GetDescendants(), tostring(W.CurrentCamera.ViewportSize), tostring(L:GetSunDirection()))
