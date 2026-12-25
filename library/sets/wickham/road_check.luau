-- lists every dressed piece standing on the cobbles (zaiyh: "a random post in the middle of the road"). Run: run_wick.py road_check
local out, seen = {}, {}
for _, fn in { "Dress1", "Dress2", "Dress3", "Dress4", "Nature", "Life", "Lamps", "Buildings" } do
  local f = root:FindFirstChild(fn)
  if f then for _, d in f:GetDescendants() do
    if d:IsA("BasePart") then
      local x, z = toPlan(d.Position)
      local hx = math.max(d.Size.X, d.Size.Z) / 2 * 0.6
      local onMain = math.abs(x) < 7 + 0 and z > -14 and z < 226 and math.abs(x) - hx < 6.6
      local onRow = z > 147.5 and z < 157.5 and x > 7 and x < 104
      if (onMain or onRow) and d.Position.Y < gy(x, z) + 14 and d.Name ~= "Smoke" then
        local top = d; while top.Parent and top.Parent ~= f do top = top.Parent end
        local key = fn .. "/" .. top.Name .. "/" .. d.Name
        if not seen[key] then seen[key] = true; out[#out + 1] = ("%s (%.0f, %.0f)"):format(key, x, z) end
      end
    end
  end end
end
table.sort(out); return #out .. " on the road:\n" .. table.concat(out, "\n")
