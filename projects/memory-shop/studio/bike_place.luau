-- The only red bike stands on the floor at the boy's side (s1-s6), front wheel to the counter. Uses the kit's Bike, or the stand-in until it is imported.
local S = workspace.TernBay.Dunns; for _, c in S:GetChildren() do if c.Name:find("^Bike") then c:Destroy() end end
local k = game.ServerStorage.MS_Kit; local b = (k:FindFirstChild("Bike") or k.BikeStandIn):Clone(); b.Name = "Bike"; b.Parent = S
local cf, s = b:GetBoundingBox(); local yaw = s.Z > s.X and 90 or 0
if b:GetAttribute("Flip") then yaw += 180 end
b:PivotTo(CFrame.new(60022.6, 12.42 + s.Y / 2, 136.7) * CFrame.Angles(0, math.rad(yaw), 0) * CFrame.new(cf.Position):Inverse() * b:GetPivot())
return "bike " .. tostring(select(2, b:GetBoundingBox()))
