-- Reads (changes nothing) the place-wide values Memory Shop's terrain.luau and peek.py overwrite, and what already
-- stands near x = 60000. Save the printout to out/memory-shop/globals_before.txt before the first build.
local T, L = workspace.Terrain, game:GetService("Lighting")
local out = {}
local function add(o, props) for _, p in props do
  local ok, v = pcall(function() return o[p] end)
  table.insert(out, o:GetFullName() .. " [" .. o.ClassName .. "]." .. p .. " = " .. (ok and tostring(v) or "unreadable"))
end end
add(T, { "WaterWaveSize", "WaterWaveSpeed", "WaterTransparency", "WaterReflectance", "WaterColor", "Decoration" })
add(L, { "ClockTime", "GeographicLatitude", "Brightness", "ExposureCompensation", "Ambient", "OutdoorAmbient" })
for _, c in L:GetChildren() do
  if c:IsA("ColorCorrectionEffect") then add(c, { "Brightness", "Contrast", "Saturation", "TintColor" }) end
  if c:IsA("Atmosphere") then add(c, { "Density", "Haze", "Color", "Decay" }) end
end
local cam = workspace.CurrentCamera
add(cam, { "CameraType", "FieldOfView", "CFrame" })
for _, m in workspace:GetChildren() do
  if (m:IsA("Model") or m:IsA("Folder")) then
    local n, near = 0, 0
    for _, p in m:GetDescendants() do if p:IsA("BasePart") then n += 1; if math.abs(p.Position.X - 60000) < 1500 then near += 1 end end end
    table.insert(out, "workspace." .. m.Name .. " parts " .. n .. ", near x 60000: " .. near)
  end
end
return table.concat(out, "\n")
