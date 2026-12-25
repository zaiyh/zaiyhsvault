local O = Vector3.new(52000, 0, 0)
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }
local out = {}
for _, p in { {0,100}, {0,-22}, {-20,128}, {-36,128}, {-60,128}, {-100,128}, {-150,128}, {60,128}, {120,128}, {190,128}, {0,228}, {0,300}, {30,206}, {0,-70}, {70,-250} } do
  local r = workspace:Raycast(O + Vector3.new(p[1], 400, p[2]), Vector3.new(0, -600, 0), rp)
  table.insert(out, p[1] .. "," .. p[2] .. "=" .. (r and string.format("%.1f %s", r.Position.Y, r.Material.Name) or "none"))
end
return table.concat(out, "; ")
