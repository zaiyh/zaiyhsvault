local out = {}
for _, c in game.ServerStorage.SetKit:GetChildren() do
  local s = c:IsA("Model") and c:GetExtentsSize() or (c:IsA("BasePart") and c.Size or Vector3.zero)
  table.insert(out, string.format("%s %s %dx%dx%d", c.Name, c.ClassName, s.X, s.Y, s.Z))
end
table.insert(out, "decoration=" .. tostring(workspace.Terrain.Decoration))
return table.concat(out, "; ")
