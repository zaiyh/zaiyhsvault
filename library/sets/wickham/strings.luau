-- Wickham: strings of small lamps across Lamp Street, house front to house front (2026-12-24). The town of streetlights
-- keeps little lights everywhere; tune_check counted 14 small lights a frame on the street against Old Souls' 40-70 and
-- the top highlights sat low (p99 0.82, target 0.84+). Standalone: run with run_luau.py, no prelude. Bulbs are tagged
-- Sway so SLMove swings them.
local W = workspace.Wickham
local old = W:FindFirstChild("Strings"); if old then old:Destroy() end
local f = Instance.new("Folder"); f.Name = "Strings"; f.Parent = W
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = { f, W:FindFirstChild("Stars"), W:FindFirstChild("Life") }
local n = 0
for z = 6, 222, 12 do
  local g = workspace:Raycast(Vector3.new(52000, 80, z), Vector3.new(0, -120, 0), rp); if not g then continue end
  local y = g.Position.Y + 12.5
  -- a wall each side to tie to, or no string here (slope gaps between rows stay open)
  local l = workspace:Raycast(Vector3.new(52000, y, z), Vector3.new(26, 0, 0), rp); local r = workspace:Raycast(Vector3.new(52000, y, z), Vector3.new(-26, 0, 0), rp)
  if not (l and r) then continue end
  local a, b = l.Position, r.Position; local len = (a - b).Magnitude; local k = math.max(7, math.floor(len / 2.6))
  local prev
  for i = 0, k do
    local t = i / k; local p = a:Lerp(b, t) - Vector3.new(0, math.sin(t * math.pi) * 2.2, 0)
    if prev then
      local w = Instance.new("Part"); w.Name = "Wire"; w.Anchored = true; w.CanCollide = false; w.CanQuery = false; w.CastShadow = false
      w.Material = Enum.Material.Metal; w.Color = Color3.fromRGB(28, 26, 26); w.Size = Vector3.new(0.07, 0.07, (p - prev).Magnitude)
      w.CFrame = CFrame.lookAt((p + prev) / 2, p); w.Parent = f
    end
    if i > 0 and i < k then
      local bl = Instance.new("Part"); bl.Name = "Bulb"; bl.Shape = Enum.PartType.Ball; bl.Material = Enum.Material.Neon
      bl.Color = Color3.fromRGB(255, 232, 170); bl.Size = Vector3.new(0.42, 0.42, 0.42); bl.Anchored = true; bl.CanCollide = false; bl.CanQuery = false; bl.CastShadow = false
      bl.Position = p - Vector3.new(0, 0.3, 0); bl:SetAttribute("Sway", (i % 3) + 1); bl.Parent = f; n += 1
    end
    prev = p
  end
end
return "string bulbs: " .. n
