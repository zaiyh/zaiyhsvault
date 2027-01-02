-- The sets, built once by build_world.py, kept in ServerStorage.Worlds and swapped in whole with their own light. W.use("HOUSE") -> origin. One set in the world at a time.
-- HOUSE holds HALL, LIVING, STAIRS, KITCHEN and BEDROOM (one joined house).
local SS, L, W = game.ServerStorage, game.Lighting, {}
W.AT = { STREET = Vector3.new(0, 0, 0), HOUSE = Vector3.new(1200, 0, 0), OTHER = Vector3.new(2400, 0, 0), BATH = Vector3.new(3600, 0, 0), SCHOOL = Vector3.new(4800, 0, 0), LOST = Vector3.new(6000, 0, 0), DREAM = Vector3.new(7200, 0, 0), HILL = Vector3.new(8400, 0, 0), SQUARE = Vector3.new(9600, 0, 0), LAKE = Vector3.new(10800, 0, 0), CLOUDS = Vector3.new(12000, 0, 0) }
local P = { "ClockTime", "GeographicLatitude", "Brightness", "Ambient", "OutdoorAmbient", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation", "ShadowSoftness", "ColorShift_Top" }
local Q = { BloomEffect = { "Intensity", "Size", "Threshold" }, ColorCorrectionEffect = { "TintColor", "Contrast", "Saturation", "Brightness" }, Atmosphere = { "Density", "Offset", "Haze", "Glare", "Color", "Decay" } }
for c in Q do if not L:FindFirstChildOfClass(c) then Instance.new(c).Parent = L end end
function W.folder(n) return workspace:FindFirstChild("SET_" .. n) or SS.Worlds:FindFirstChild("SET_" .. n) end
function W.save(f) for _, p in P do f:SetAttribute(p, L[p]) end for c, l in Q do for _, p in l do f:SetAttribute(c .. p, L:FindFirstChildOfClass(c)[p]) end end end
function W.light(n) local f = W.folder(n) L.GlobalShadows = true local cg = L:FindFirstChildOfClass("ColorGradingEffect") if cg then cg.TonemapperPreset = Enum.TonemapperPreset.Default end for _, p in P do L[p] = f:GetAttribute(p) end for c, l in Q do local x = L:FindFirstChildOfClass(c) for _, p in l do x[p] = f:GetAttribute(c .. p) end end end
function W.use(n) for m in W.AT do local f = W.folder(m) if f then local to = m == n and workspace or SS.Worlds if f.Parent ~= to then f.Parent = to end end end W.light(n) return W.AT[n] end
return W
