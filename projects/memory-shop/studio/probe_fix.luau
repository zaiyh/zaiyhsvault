local TB = workspace.TernBay; local SS = game:GetService("ServerStorage"); local o = {}
local function p(s) o[#o + 1] = s end
local function box(m) local c, s; if m:IsA("Model") then c, s = m:GetBoundingBox() else c, s = m.CFrame, m.Size end; return string.format("%s x%.2f z%.2f y%.2f size %.2f %.2f %.2f", m.Name, 60000 - c.Position.X, c.Position.Z, c.Position.Y, s.X, s.Y, s.Z) end
p("--BENCH"); for _, m in TB.Shed.Bench:GetChildren() do p(box(m)) end
p("--SHED other"); for _, m in TB.Shed:GetChildren() do if m.Name ~= "Bikes" and m.Name ~= "Bench" and m.Name ~= "Shell" and (m:IsA("Model") or m:IsA("BasePart")) then p(box(m)) end end
local ok = TB.Shed.Bench:FindFirstChild("Sway_Oilskin"); if ok then p("--OILSKIN hinge " .. tostring(ok:GetAttribute("Hinge"))); for _, m in ok:GetDescendants() do if m:IsA("BasePart") then p(box(m) .. " " .. m.Color:ToHex()) end end end
local KB = SS.MS_Kit.Bike; p("--BIKE"); for _, m in KB:GetChildren() do if m:IsA("BasePart") then p(string.format("%s c %.2f %.2f %.2f s %.2f %.2f %.2f", m.Name, m.Position.X, m.Position.Y, m.Position.Z, m.Size.X, m.Size.Y, m.Size.Z)) end end
local reds = {}; for _, m in TB:GetDescendants() do if m:IsA("BasePart") and not m:IsDescendantOf(TB.Shed) then local h, s, v = m.Color:ToHSV(); if (h < 0.035 or h > 0.95) and s > 0.55 and v > 0.45 then local k = m.Parent.Name .. "/" .. m.Name .. " " .. m.Color:ToHex(); reds[k] = (reds[k] or 0) + 1 end end end
p("--RED outside the shed"); for k, n in reds do p(k .. " x" .. n) end
for _, r in { "Boy", "Mum", "Dunn", "QOldMan" } do local a = workspace.MSActors:FindFirstChild(r); if a then p(r .. " scale " .. a:GetScale()) end end
p("--WINDOW"); for _, m in TB:GetDescendants() do if m:IsA("BasePart") and (m.Name:lower():find("glass") or m.Name:lower():find("pane")) then local x, z = 60000 - m.Position.X, m.Position.Z; if x > -14 and x < -8 and z > 126 and z < 142 then p(box(m) .. " tr " .. m.Transparency) end end end
p("--JAR"); local J; for _, m in TB:GetDescendants() do if m:IsA("Model") and m:FindFirstChild("Marbles") then J = m end end; if J then p(J:GetFullName()); for _, m in J:GetChildren() do if m:IsA("BasePart") then p(box(m) .. " tr " .. m.Transparency) end end; for _, l in J:GetDescendants() do if l:IsA("SurfaceGui") then p("label on " .. l.Parent.Name .. " " .. tostring(l.Face)) end end end
p("--KITCHEN"); for _, m in TB.Home:GetChildren() do if m:IsA("Model") then p(box(m)) end end
return table.concat(o, "\n")
