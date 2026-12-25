-- Wickham street lamps for the look gate (2026-12-24): tune_check on the street stills read warmth 0.02 (target 0.08-0.15)
-- and highlights low (p95 0.65, target 0.69-0.87). Lamp pools and glows up; the dead lamps (Enabled = false) are left alone.
-- Rerun after buildings.luau (it rebuilds Wickham.Lamps). Values are absolute, so running twice changes nothing.
local n = 0
for _, d in workspace.Wickham.Lamps:GetDescendants() do   -- the lights sit in parts named Pool and Glow
  if d:IsA("SpotLight") and d.Parent.Name == "Pool" then d.Brightness = 3.4; d.Range = 36; d.Color = Color3.fromRGB(255, 176, 96); n += 1
  elseif d:IsA("PointLight") and d.Parent.Name == "Glow" then d.Brightness = 1.8; d.Range = 34; d.Color = Color3.fromRGB(255, 184, 104); n += 1 end
end
return "lamp lights set: " .. n
