-- Every pie set, built once by build_world.py and swapped in whole with its own light. W.use("BANK") -> origin. One set in the world at a time: far lamps shine through otherwise.
local SS, L, W = game.ServerStorage, game.Lighting, {}
W.AT = { KITCHEN = Vector3.new(0, 0, 3000), BANK = Vector3.new(0, 0, 4000), OVEN = Vector3.new(400, 0, 4000), LANE = Vector3.new(800, 0, 4000), POND = Vector3.new(1600, 0, 4000), GARDEN = Vector3.new(2400, 0, 4000), ROAD = Vector3.new(3200, 0, 4000), HOME = Vector3.new(0, 0, 5000) }   -- HOME = home_ref.luau, a copy of KITCHEN with its lens side built
local P = { "ClockTime", "GeographicLatitude", "Brightness", "Ambient", "OutdoorAmbient", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation", "ShadowSoftness", "ColorShift_Top" }
local Q = { BloomEffect = { "Intensity", "Size", "Threshold" }, ColorCorrectionEffect = { "TintColor", "Contrast", "Saturation", "Brightness" } }
function W.folder(n) return workspace:FindFirstChild("SET_" .. n) or SS.Worlds:FindFirstChild("SET_" .. n) end
function W.save(f) for _, p in P do f:SetAttribute(p, L[p]) end for c, l in Q do for _, p in l do f:SetAttribute(c .. p, L:FindFirstChildOfClass(c)[p]) end end end
function W.light(n) local f = W.folder(n) L.GlobalShadows = true for _, p in P do L[p] = f:GetAttribute(p) end for _, x in L:GetChildren() do if x:IsA("PostEffect") then x.Enabled = Q[x.ClassName] ~= nil elseif x:IsA("Atmosphere") then x.Density = 0 x.Haze = 0 end end for c, l in Q do for _, p in l do L:FindFirstChildOfClass(c)[p] = f:GetAttribute(c .. p) end end end
function W.use(n) for m in W.AT do local f = W.folder(m) if f then local to = m == n and workspace or SS.Worlds if f.Parent ~= to then f.Parent = to end end end W.light(n) return W.AT[n] end
return W
