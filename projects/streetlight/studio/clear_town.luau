-- zaiyh 2026-12-24: "Ok and we don't need the current town". Removes SetLampLane and its terrain (x 51600..52400).
local O = Vector3.new(52000, 0, 0)
local s = workspace:FindFirstChild("SetLampLane"); local n = 0
if s then n = #s:GetDescendants(); s:Destroy() end
for z = -480, 620, 100 do
  workspace.Terrain:FillBlock(CFrame.new(O + Vector3.new(0, 50, z + 50)), Vector3.new(800, 340, 100), Enum.Material.Air); task.wait()
end
return "cleared: " .. n .. " instances and the terrain"
