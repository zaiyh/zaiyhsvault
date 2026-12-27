-- The real boy in the night kitchen, standing still: a style check, not a passed character. Pyjamas are cream body colour plus red parts until the clothes are made.
local o = workspace:FindFirstChild("BOY_TEST"); if o then o:Destroy() end
local st = workspace:FindFirstChild("STAND_IN"); if st then for _, p in st:GetChildren() do if p.Name == "b" or p.Name == "Head" or p.Name == "Hair" or p.Name == "Eye" then p:Destroy() end end end
local r = game.ServerStorage.CA_Cast.Boy4:Clone(); r.Name = "BOY_TEST"; r.Parent = workspace
local PJ, RED, SKIN = C(232, 222, 202), C(176, 40, 40), r.Head.Color
local bc = r:FindFirstChildOfClass("BodyColors"); for _, k in { "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = PJ end
for _, n in { "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do r[n].Color = PJ end
local _, sz = r:GetBoundingBox(); local foot = math.huge; for _, p in r:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 then foot = math.min(foot, p.Position.Y - p.Size.Y / 2) end end
r:PivotTo(CF(r:GetPivot().Position - V(0, foot, 0) + V(0, 0, 0)))
local piv = r:GetPivot(); r:PivotTo(CF(at(0, 2.35, 1.2) + V(0, piv.Position.Y, 0)) * CFrame.Angles(0, rad(180), 0))   -- faces the lens (south)
local function on(p, name, off, s, col) local q = P(r, name, s, p.CFrame * off, col); return q end
local t = r.Torso; local tz = t.Size
for _, s in { -1, 1 } do
  on(t, "Collar", CF(s * tz.X * 0.17, tz.Y * 0.4, -tz.Z / 2 - 0.02) * CFrame.Angles(0, 0, rad(s * 38)), V(0.46, 0.16, 0.05), RED)
  local a = r[s == -1 and "Left Arm" or "Right Arm"]; local az = a.Size
  on(a, "Cuff", CF(0, -az.Y * 0.36, 0), V(az.X + 0.05, 0.14, az.Z + 0.05), RED); on(a, "Hand", CF(0, -az.Y * 0.455, 0), V(az.X + 0.02, az.Y * 0.1, az.Z + 0.02), SKIN)
end
on(t, "Placket", CF(0, -0.08, -tz.Z / 2 - 0.01), V(0.07, tz.Y * 0.8, 0.04), RED); for k = 0, 2 do local b = on(t, "Button", CF(0, 0.3 - k * 0.42, -tz.Z / 2 - 0.05) * CFrame.Angles(0, rad(90), 0), V(0.05, 0.13, 0.13), C(240, 236, 224)); b.Shape = Enum.PartType.Cylinder end
on(t, "Pocket", CF(-tz.X * 0.27, 0.12, -tz.Z / 2 - 0.02), V(0.36, 0.36, 0.05), PJ:Lerp(RED, 0.12)); on(t, "Pocket edge", CF(-tz.X * 0.27, 0.3, -tz.Z / 2 - 0.03), V(0.38, 0.06, 0.06), RED)
return "boy " .. tostring(r.Head.Position)
