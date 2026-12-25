local n = 0
for _, m in workspace.SetLampLane.Lamps:GetChildren() do
  local g, p = m:FindFirstChild("Glow"), m:FindFirstChild("Pool")
  if g and g:FindFirstChild("Light") then g.Light.Brightness = 0.9; g.Light.Range = 24; n += 1 end
  if p and p:FindFirstChild("Light") then p.Light.Brightness = 1.7; p.Light.Range = 24 end
end
return "dimmed " .. n
