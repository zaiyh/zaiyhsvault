local out = {}
for _, c in ipairs(workspace:GetChildren()) do
  local n = #c:GetDescendants()
  local pos = ""
  if c:IsA("Model") or c:IsA("Folder") then
    local ok, cf = pcall(function() return c:GetBoundingBox() end)
    if ok and cf then pos = string.format(" @(%d,%d,%d)", cf.Position.X, cf.Position.Y, cf.Position.Z) end
  end
  table.insert(out, c.Name .. "[" .. n .. "]" .. pos)
end
local L = game:GetService("Lighting")
return table.concat(out, "; "):sub(1, 2500) .. " || Clock " .. L.ClockTime
