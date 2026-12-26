-- Look stills for Dunn's: the cast stands where s1-s5 put them (plain standing, no animation yet). Models in MS_Props.ShopCast.
local P0 = workspace.MS_Props; local old = P0:FindFirstChild("ShopCast"); if old then old:Destroy() end
local F = Instance.new("Model"); F.Name = "ShopCast"; F.Parent = P0
local cast = game.ServerStorage.MS_Cast; local floor = 12.366; local o = {}
-- name, plan x, plan z, looks at plan x, z
for _, q in { { "Boy", -23.6, 134.6, -30, 134.6 }, { "Dunn", -30.4, 134.4, -23, 134.6 }, { "Lady", -19.6, 131.6, -30, 133.4 }, { "QOldMan", -16.6, 132.6, -30, 133.6 }, { "QGirl", -14.6, 130.4, -30, 133 } } do
  local m = cast[q[1]]:Clone(); m.Parent = F
  local hrp = m:FindFirstChild("HumanoidRootPart") or m.PrimaryPart
  local low = math.huge
  for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; if d.Name:find("Leg") then low = math.min(low, d.Position.Y - d.Size.Y / 2) end end end
  local y = floor + (hrp.Position.Y - low); local p = Vector3.new(60000 - q[2], y, q[3])
  m:PivotTo(CFrame.lookAt(p, Vector3.new(60000 - q[4], y, q[5])) * (hrp.CFrame:Inverse() * m:GetPivot()))
  table.insert(o, q[1] .. " feet " .. string.format("%.2f", y - (hrp.Position.Y - low) * 0 - floor))
end
return table.concat(o, ", ")
