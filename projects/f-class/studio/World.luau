-- Every Scaredy-Cat set, built once by build_world.py and swapped in whole with its own light. W.use("BANK") -> origin. One set in the world at a time: far lamps shine through otherwise.
local SS, L, W = game.ServerStorage, game.Lighting, {}
W.AT = { STREET = Vector3.new(1200, 0, 4000), LANE = Vector3.new(1200, 0, 4000), HOME = Vector3.new(2400, 0, 4000), SCHOOL = Vector3.new(3200, 0, 4000), SEA = Vector3.new(4400, 0, 4000), ZOO = Vector3.new(5600, 0, 4000), BEDROOM = Vector3.new(2800, 0, 4000), HERS = Vector3.new(2800, 0, 4000), PAST = Vector3.new(2800, 0, 4000), NIGHT = Vector3.new(0, 0, 4000), GOLD = Vector3.new(0, 0, 4000) }
local H = { "Density", "Offset", "Haze", "Glare", "Color", "Decay" }   -- the haze is part of a set's light too
local P = { "ClockTime", "GeographicLatitude", "Brightness", "Ambient", "OutdoorAmbient", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation", "ShadowSoftness", "ColorShift_Top" }
local Q = { BloomEffect = { "Intensity", "Size", "Threshold" }, ColorCorrectionEffect = { "TintColor", "Contrast", "Saturation", "Brightness" } }
function W.folder(n) return workspace:FindFirstChild("SET_" .. n) or SS.Worlds:FindFirstChild("SET_" .. n) or (SS:FindFirstChild("Hidden") and SS.Hidden:FindFirstChild("SET_" .. n)) end   -- frame.py puts sets away in Hidden
function W.save(f) for _, p in P do f:SetAttribute(p, L[p]) end for c, l in Q do for _, p in l do f:SetAttribute(c .. p, L:FindFirstChildOfClass(c)[p]) end end local a = L:FindFirstChildOfClass("Atmosphere") if a then for _, p in H do f:SetAttribute("Haze_" .. p, a[p]) end end end
function W.light(n) local f = W.folder(n) L.GlobalShadows = true for _, p in P do L[p] = f:GetAttribute(p) end for _, x in L:GetChildren() do if x:IsA("PostEffect") then x.Enabled = Q[x.ClassName] ~= nil elseif x:IsA("Atmosphere") then x.Density = 0 x.Haze = 0 end end for c, l in Q do for _, p in l do L:FindFirstChildOfClass(c)[p] = f:GetAttribute(c .. p) end end local a = L:FindFirstChildOfClass("Atmosphere") if a and f:GetAttribute("Haze_Density") then for _, p in H do a[p] = f:GetAttribute("Haze_" .. p) end end end
function W.use(n) for _, x in workspace:GetChildren() do if x.Name:sub(1, 4) == "REF_" and SS:FindFirstChild("Hidden") then x.Parent = SS.Hidden end end for m in W.AT do local f = W.folder(m) if f then local to = m == n and workspace or SS.Worlds if f.Parent ~= to then f.Parent = to end end end W.light(n) return W.AT[n] end
-- THE LINE: one path for the rails and the train. s = studs along it; on the bridge it is straight and s = z. Past the hut it turns left to the halt, beyond the far end it bends right into the tunnel (mouth at W.TUNNEL). The result's +Z points where s grows.
W.TUNNEL = -189 function W.rail(s) local p, d = Vector3.new(0, 0, s), Vector3.zAxis
	if s > 140 then local q = 45 * math.pi / 2 local u, r = math.min(s - 140, q) / 45, math.max(0, s - 140 - q) p, d = Vector3.new(-45 * (1 - math.cos(u)) - r, 0, 140 + 45 * math.sin(u)), Vector3.new(-math.sin(u), 0, math.cos(u))
	elseif s < -124 then local q = -124 - W.TUNNEL local u, r = math.min(-124 - s, q) / 60, math.max(0, -124 - s - q) d = Vector3.new(-math.sin(u), 0, math.cos(u)) p = Vector3.new(60 * (1 - math.cos(u)), 0, -124 - 60 * math.sin(u)) - d * r end
	return CFrame.lookAt(p, p - d) end
-- the train with its front at z, every carriage on the rails; no z: out of the world
function W.train(m, z) for _, v in m:GetChildren() do v:PivotTo(z and CFrame.new(W.AT.NIGHT) * W.rail(z + v:GetAttribute("At")) or CFrame.new(0, -900, v:GetAttribute("At") * 1.5)) end end
return W
