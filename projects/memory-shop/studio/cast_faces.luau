-- Memory Shop: puts the drawn faces (town_faces.py) on the grown-ups. Each gets a copy of Mr. Dunn's face shell ("TownFace"),
-- same place on the head; the shots swap its TextureID. Run once after cast.luau; safe to run again.
local IDS = { F1_pity = "rbxassetid://103199512978475", F1_down = "rbxassetid://97135570888895", F2_pity = "rbxassetid://73457015870162", F2_down = "rbxassetid://134469563881828", F3_pity = "rbxassetid://93806909798329", F3_down = "rbxassetid://119808248498772", Husband_glad = "rbxassetid://98616603794804", Husband_lost = "rbxassetid://113337502384354", QMan_calm = "rbxassetid://77841009223840", QOldMan_calm = "rbxassetid://81792705787616" }
local CAST = game:GetService("ServerStorage").MS_Cast
local src = CAST.Dunn["Accessory (Meshes/nladeAccessory)"]; local dh = CAST.Dunn.Head; local ds = CAST.Dunn:GetScale()
local rel = dh.CFrame:ToObjectSpace(src.Handle.CFrame); local out = {}
for who, first in { Fisher1 = "F1_pity", Fisher2 = "F2_pity", Fisher3 = "F3_pity", Husband = "Husband_glad", QMan = "QMan_calm", QOldMan = "QOldMan_calm" } do
  local r = CAST[who]
  for _, a in r:GetChildren() do if a:IsA("Accessory") and (a.Name:lower():find("face") or a.Name:find("NormalheadXX") or a.Name == "TownFace" or a.Name:find("139190864365936")) then a:Destroy() end end
  local k = r:GetScale() / ds; local a = Instance.new("Accessory"); a.Name = "TownFace"
  local h = src.Handle:Clone(); for _, d in h:GetChildren() do if not d:IsA("SpecialMesh") then d:Destroy() end end
  h.Name = "Handle"; h.Size = src.Handle.Size * k; h.TextureID = IDS[first]; h.Color = Color3.new(1, 1, 1)
  h.CFrame = r.Head.CFrame * (CFrame.new(rel.Position * k) * rel.Rotation); h.Parent = a; a.Parent = r
  local w = Instance.new("Weld"); w.Name = "FaceWeld"; w.Part0 = r.Head; w.Part1 = h; w.C0 = r.Head.CFrame:ToObjectSpace(h.CFrame); w.Parent = h
  out[#out + 1] = who .. " head " .. tostring(r.Head.Color)
end
return table.concat(out, "\n")
