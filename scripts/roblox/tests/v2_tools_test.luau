-- Known-answer test for ShotFinder and Contact. Builds blocks high above the map and removes them. No pictures, no recording.
local F = Instance.new("Folder"); F.Name = "V2ToolsTest"
local O = Vector3.new(0, 3000, 0)
local function mod(src) local m = Instance.new("ModuleScript"); m.Source = src; m.Parent = F; return require(m) end
local function part(n, size, cf, col, parent) local p = Instance.new("Part"); p.Name = n; p.Size = size; p.CFrame = cf + O; p.Anchored = true; p.Color = col or Color3.new(.5, .5, .5); p.Parent = parent or F; return p end
local function rig(cf)
  local m = Instance.new("Model"); m.Name = "Rig"
  local function b(n, s, c) return part(n, s, cf * c, Color3.new(.8, .7, .6), m) end
  local t = b("Torso", Vector3.new(2, 2, 1), CFrame.new(0, 3, 0)); b("Head", Vector3.new(1.2, 1.2, 1.2), CFrame.new(0, 4.6, 0))
  b("Right Arm", Vector3.new(1, 2, 1), CFrame.new(1.5, 3, 0)); b("Left Arm", Vector3.new(1, 2, 1), CFrame.new(-1.5, 3, 0))
  b("Right Leg", Vector3.new(1, 2, 1), CFrame.new(.5, 1, 0)); b("Left Leg", Vector3.new(1, 2, 1), CFrame.new(-.5, 1, 0))
  m.PrimaryPart = t; m.Parent = F
  for _, q in { { "Right Shoulder", "Right Arm", 1 }, { "Left Shoulder", "Left Arm", -1 } } do
    local j = Instance.new("Motor6D"); j.Name = q[1]; j.Part0 = t; j.Part1 = m[q[2]]; j.C0 = CFrame.new(q[3], .5, 0); j.C1 = CFrame.new(-.5 * q[3], .5, 0); j.Parent = t
  end
  return m
end
local out = {}
local function check(name, ok, note) out[#out + 1] = (ok and "ok    " or "FAIL  ") .. name .. (note and ("  " .. tostring(note)) or "") end
local ok, err = pcall(function()
  F.Parent = workspace
  local S, C = mod(SHOTFINDER), mod(CONTACT)
  ---------------- Contact
  local r = rig(CFrame.new(0, 0, 0)); local arm = r["Right Arm"]
  local tgt = O + Vector3.new(1.5, 3.2, -1.9)
  local good, info = C.solve(r, { R = tgt }, { step = 1 }); check("reaches a near thing", good, good and "" or info)
  local tip = (arm.CFrame * CFrame.new(0, -1, 0)).Position; check("arm end is on it", (tip - tgt).Magnitude < 0.15, string.format("%.3f studs", (tip - tgt).Magnitude))
  local j = r.Torso["Right Shoulder"]; local byJoint = r.Torso.CFrame * j.C0 * j.C1:Inverse()
  check("joint agrees with the arm", (byJoint.Position - arm.Position).Magnitude < 0.01)
  local before = r:GetPivot(); local far, why = C.solve(r, { R = O + Vector3.new(1.5, 3, -9) }, { step = 1 })
  check("refuses a far thing", not far, why); check("a refusal moves nothing", (r:GetPivot().Position - before.Position).Magnitude < 0.001)
  local hi, why2 = C.solve(r, { R = O + Vector3.new(1.5, 9, -1) }, { step = 3 }); check("refuses a thing too high", not hi, why2)
  local two, w3 = C.solve(r, { R = O + Vector3.new(.8, 3, -2.2), L = O + Vector3.new(-.8, 3, -2.2) }, { step = 1 }); check("both arms on one box", two, two and string.format("R %.2f L %.2f", w3.gap.R, w3.gap.L) or w3)
  C.solve(r, { R = r.Torso.Position + Vector3.new(1.5, .5, -1.5) }, { step = 1 })
  local coin = part("Coin", Vector3.new(.6, .1, .6), CFrame.new(0, 0, 0)); local flat = C.shelf(r, "R", coin)
  local rel = arm.CFrame:PointToObjectSpace(coin.Position); check("coin lies on the arm end", flat and coin.Position.Y > arm.Position.Y + .5 and coin.Position.Y < arm.Position.Y + .65 and rel.Y < -.4, string.format("%.2f above", coin.Position.Y - arm.Position.Y))
  check("arm hides the coin from below", C.hidden(r, arm.Position + Vector3.new(0, -5, -.8), coin) == "Right Arm"); check("arm does not hide it from above", C.hidden(r, coin.Position + Vector3.new(0, 5, 0), coin) == nil)
  ---------------- ShotFinder
  local a = rig(CFrame.new(100, 0, 0)); local far0 = O + Vector3.new(100, 4, 0)
  part("Floor", Vector3.new(80, 1, 80), CFrame.new(100, -.5, 0)); part("BackWall", Vector3.new(40, 20, 1), CFrame.new(100, 10, 18), Color3.new(.15, .15, .2))
  local best, w = S.find({ see = { a }, fill = .6, face = { rig = a } })
  check("open set gives three", #best == 3, #best)
  local allFront, apart = true, true
  for i, c in best do if (c.cf.Position - a.Head.Position).Unit:Dot(a.Head.CFrame.LookVector) < .34 then allFront = false end
    for k = i + 1, #best do if c.cf.LookVector:Dot(best[k].cf.LookVector) > math.cos(math.rad(24.9)) then apart = false end end end
  check("all see the face", allFront); check("the three really differ", apart)
  local q = best[1].cf:PointToObjectSpace(a.Torso.Position); local fill = 5.2 / (2 * -q.Z * math.tan(math.rad(17.5))); check("size is near the plan", math.abs(fill - .6) < .2, string.format("%.2f of 0.60", fill))
  local again = S.find({ see = { a }, fill = .6, face = { rig = a } }); check("same set, same answer", again[1].cf == best[1].cf)
  local plate = part("Plate", Vector3.new(3, 3, .2), CFrame.new(100, 4.6, -1.2)); local none, w2 = S.find({ see = { a }, fill = .6, face = { rig = a } })
  check("covered face gives nothing", #none == 0, "covered " .. tostring(w2["face covered"])); plate:Destroy()
  part("BoxL", Vector3.new(.5, 12, 40), CFrame.new(98, 6, -21)); part("BoxR", Vector3.new(.5, 12, 40), CFrame.new(102, 6, -21)); part("Front", Vector3.new(5, 12, .5), CFrame.new(100, 6, -3))
  local shut = S.find({ see = { a }, fill = .6, face = { rig = a } }); check("walled-in actor gives nothing", #shut == 0, #shut)
  local b = rig(CFrame.new(200, 0, 0)); part("Halo", Vector3.new(6, 9, .5), CFrame.new(200, 4.5, 14), Color3.new(1, .9, .5)); local halo = O + Vector3.new(200, 4, 14)
  local hb = S.find({ see = { b }, fill = .5, face = { rig = b }, halo = halo })[1]
  check("halo lands behind the person", hb and (b.Torso.Position - hb.cf.Position).Unit:Dot((halo - b.Torso.Position).Unit) > .9)
  local n = S.find({ see = { b }, fill = .5, face = { rig = b }, prev = hb.cf })[1]; check("next shot differs from the last", n and n.parts.new_view > 5, n and string.format("%.1f of 10", n.parts.new_view))
  local dot = part("Speck", Vector3.new(.05, .05, .05), CFrame.new(201.5, 4, -1)); local sm, w4 = S.find({ see = { b, dot }, fill = .5 }); check("too-small second thing refused", #sm == 0, tostring(w4["must-see too small"]))
end)
F:Destroy()
if not ok then out[#out + 1] = "FAIL  crashed: " .. tostring(err) end
return table.concat(out, "\n")
