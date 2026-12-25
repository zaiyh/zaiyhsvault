-- Wickham night sky: a dome of small stars (2026-12-24). Studio's own stars vanish in the haze the town needs, and
-- tune_check counted 4 small lights a frame against Old Souls' 40-70. Standalone: run with run_luau.py, no prelude.
local W = workspace.Wickham
local old = W:FindFirstChild("Stars"); if old then old:Destroy() end
local f = Instance.new("Folder"); f.Name = "Stars"; f.Parent = W
local R = Random.new(77); local O = Vector3.new(52000, 0, 120)
for i = 1, 820 do
  local az, el = R:NextNumber(0, math.pi * 2), math.rad(R:NextNumber(7, 80))
  local d = 620
  local p = Instance.new("Part"); p.Name = "Star"; p.Shape = Enum.PartType.Ball; p.Material = Enum.Material.Neon
  local s = R:NextNumber(1.7, 3.5); p.Size = Vector3.new(s, s, s)   -- was 2.2-4.6: a third of them read as discs, too big to count as small lights (tune_check, 2026-12-24)
  p.Color = Color3.fromRGB(255, R:NextInteger(236, 255), R:NextInteger(200, 255))
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false
  p.Position = O + Vector3.new(math.cos(az) * math.cos(el), math.sin(el), math.sin(az) * math.cos(el)) * d
  p.Parent = f
end
return "stars: " .. #f:GetChildren()
