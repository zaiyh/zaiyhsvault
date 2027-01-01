-- The eight sets, built once by build_world.py, kept in ServerStorage.Worlds and swapped in whole with their own light. W.use("HOME") -> origin. One set in the world at a time.
local SS, L, W = game.ServerStorage, game.Lighting, {}
W.AT = { HOME = Vector3.new(0, 0, 0), PORCH = Vector3.new(1200, 0, 0), ROOMS = Vector3.new(2400, 0, 0), CLASS = Vector3.new(3600, 0, 0), PARK = Vector3.new(4800, 0, 0), SHOP = Vector3.new(6000, 0, 0), PHOTO = Vector3.new(7200, 0, 0), OTHER = Vector3.new(8400, 0, 0) }
local H = { "Density", "Offset", "Haze", "Glare", "Color", "Decay" }
local P = { "ClockTime", "GeographicLatitude", "Brightness", "Ambient", "OutdoorAmbient", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation", "ShadowSoftness", "ColorShift_Top" }
local Q = { BloomEffect = { "Intensity", "Size", "Threshold" }, ColorCorrectionEffect = { "TintColor", "Contrast", "Saturation", "Brightness" } }
function W.folder(n) return workspace:FindFirstChild("SET_" .. n) or SS.Worlds:FindFirstChild("SET_" .. n) end
function W.save(f) for _, p in P do f:SetAttribute(p, L[p]) end for c, l in Q do for _, p in l do f:SetAttribute(c .. p, L:FindFirstChildOfClass(c)[p]) end end local a = L:FindFirstChildOfClass("Atmosphere") for _, p in H do f:SetAttribute("Haze_" .. p, a[p]) end end
function W.light(n) local f = W.folder(n) L.GlobalShadows = true local g = L:FindFirstChildOfClass("ColorGradingEffect") if g then g.TonemapperPreset = Enum.TonemapperPreset.Default end for _, p in P do L[p] = f:GetAttribute(p) end for c, l in Q do local x = L:FindFirstChildOfClass(c) x.Enabled = true for _, p in l do x[p] = f:GetAttribute(c .. p) end end local a = L:FindFirstChildOfClass("Atmosphere") for _, p in H do a[p] = f:GetAttribute("Haze_" .. p) end end
function W.use(n) for m in W.AT do local f = W.folder(m) if f then local to = m == n and workspace or SS.Worlds if f.Parent ~= to then f.Parent = to end end end W.light(n) return W.AT[n] end
return W
