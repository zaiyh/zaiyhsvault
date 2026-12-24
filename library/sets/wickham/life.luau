-- Wickham, signs of life that need no cast (zaiyh 2026-12-24: "needs to look a bit more lively ... night looks good but
-- empty"). Run LAST: run_wick.py props+life. Chimney smoke where someone is home, a lantern at lived-in doors, a
-- figure in a lit window, animals, fireflies over the stream. Nothing on the shut bakery or the empty no. 6.
local L = reset("Life")
local home = { "H1_Ferryman", "Store", "Inn", "H3_Widow", "H4_Carpenter", "H5_Family", "H7_Boy", "H9_Baby", "H8_Teacher", "H10_Forge", "Works_PikeCottage",
  "Farmhouse", "Orchard_Keeper", "Cobbler", "Midwife", "Weavers_1", "Weavers_2", "Weavers_3", "Tailor", "Chandler", "Doctor", "Sexton", "Washerwoman",
  "Clockmender", "Bellringer", "Woodcutter", "TollHouse", "MillerCottage", "Mill", "Alley_WashHouse" }
local smokes, lanterns, figures = 0, 0, 0
for i, name in home do
  local m = Blds:FindFirstChild(name)
  if m then
    -- smoke: one chimney per house (the first), thin and slow
    local cap = m:FindFirstChild("ChimCap")
    if cap then
      local _, e = smoke(L, cap.CFrame * CF(0, 1.6, 0), 0.7 + (i % 3) * 0.1, V(-0.3, 0, 0.12)); smokes += 1
      -- thin grey wood smoke, not a black plume (first try read as soot blobs from above)
      e.Rate = 5; e.Color = ColorSequence.new(C(150, 150, 158), C(196, 198, 208)); e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(0.4, 0.72), NumberSequenceKeypoint.new(1, 1) }); e.LightInfluence = 0.8
    end
    -- a lantern over the door (not every house: two in three)
    local dh = m:FindFirstChild("DoorHead")
    if dh and i % 3 ~= 0 then
      local c = dh.CFrame * CF(0, 0.95, -0.55)
      P(L, "DoorLanternArm", V(0.12, 0.12, 0.7), c * CF(0, 0.55, 0.3), iron, M.Metal)
      local body = P(L, "DoorLantern", V(0.6, 0.8, 0.6), c, C(255, 204, 132), M.Neon); body.Transparency = 0.25; body.CastShadow = false
      P(L, "DoorLanternCap", V(0.8, 0.15, 0.8), c * CF(0, 0.48, 0), iron, M.Metal).CastShadow = false
      local l = light(body, C(255, 186, 110), 0.9, 15); l.Name = "Light"; lanterns += 1
    end
    -- someone at a lit window: head and shoulders against the pane (every other house)
    if i % 2 == 0 then
      for _, d in m:GetChildren() do
        if d.Name == "Pane" and d.Size.Y > 3 and d.Size.X > 2.2 then
          local s = d.Size; local off = ((i % 4) - 1.5) * 0.25 * s.X * 0.5
          local col = C(46, 30, 22)
          local sh = P(L, "Figure", V(1.25, s.Y * 0.42, 0.03), d.CFrame * CF(off, -s.Y / 2 + s.Y * 0.21, -0.07), col, M.SmoothPlastic)
          local hd = P(L, "FigureHead", V(0.8, 0.8, 0.03), d.CFrame * CF(off, -s.Y / 2 + s.Y * 0.42 + 0.4, -0.07), col, M.SmoothPlastic)
          for _, q in { sh, hd } do q.CastShadow = false; q.CanCollide = false; q.Transparency = 0.15 end
          figures += 1; break
        end
      end
    end
  end
end
-- ----- animals -----
local An = G("Animals", L)
local function cat(c, col, sit)
  local m = G("Cat", An)
  P(m, "Body", V(0.7, sit and 1.0 or 0.7, sit and 0.9 or 1.6), c * CF(0, sit and 0.5 or 0.55, 0), col, M.Fabric); P(m, "Head", V(0.75, 0.7, 0.7), c * CF(0, sit and 1.25 or 0.95, -0.75 + (sit and 0.35 or 0)), col, M.Fabric)
  for _, e in { -0.24, 0.24 } do P(m, "Ear", V(0.2, 0.3, 0.2), c * CF(e, (sit and 1.25 or 0.95) + 0.45, -0.75 + (sit and 0.35 or 0)), col, M.Fabric) end
  local t = P(m, "Tail", V(0.18, 1.1, 0.18), c * CF(0, 0.9, sit and 0.55 or 0.85) * A(rad(sit and 60 or 25), 0, 0), col, M.Fabric); t:SetAttribute("Sway", 1)
  for _, e in { -0.16, 0.16 } do local ey = P(m, "Eye", V(0.12, 0.12, 0.05), c * CF(e, (sit and 1.3 or 1.0), -1.11 + (sit and 0.35 or 0)), C(190, 230, 120), M.Neon); ey.CastShadow = false end
end
local function hen(c, col)
  local m = G("Hen", An); P(m, "Body", V(0.7, 0.7, 1.0), c * CF(0, 0.65, 0), col, M.Fabric); P(m, "Head", V(0.4, 0.5, 0.4), c * CF(0, 1.15, -0.5), col, M.Fabric)
  P(m, "Comb", V(0.12, 0.2, 0.3), c * CF(0, 1.5, -0.5), C(196, 50, 50), M.Fabric); P(m, "Beak", V(0.14, 0.12, 0.2), c * CF(0, 1.1, -0.78), C(230, 170, 60), M.SmoothPlastic)
  P(m, "Tail", V(0.5, 0.6, 0.2), c * CF(0, 1.0, 0.55) * A(rad(-20), 0, 0), col, M.Fabric); for _, e in { -0.15, 0.15 } do P(m, "Leg", V(0.08, 0.35, 0.08), c * CF(e, 0.17, 0), C(230, 170, 60), M.SmoothPlastic) end
end
local function duck(x, z, yaw, col)
  local y = gy(x, z); local c = CF(W(x, z, y)) * A(0, rad(yaw), 0); local m = G("Duck", An)
  P(m, "Body", V(0.8, 0.5, 1.2), c * CF(0, 0.2, 0), col, M.Fabric); P(m, "Neck", V(0.3, 0.6, 0.3), c * CF(0, 0.65, -0.4), col, M.Fabric); P(m, "Head", V(0.4, 0.35, 0.45), c * CF(0, 1.0, -0.5), C(40, 90, 60), M.Fabric)
  P(m, "Bill", V(0.25, 0.1, 0.3), c * CF(0, 0.95, -0.85), C(230, 180, 60), M.SmoothPlastic); m:SetAttribute("Drift", 1)
end
local function dog(c, col)
  local m = G("Dog", An); P(m, "Body", V(1.0, 0.8, 2.2), c * CF(0, 0.45, 0), col, M.Fabric); P(m, "Head", V(0.8, 0.7, 0.9), c * CF(0.2, 0.5, -1.5), col, M.Fabric); P(m, "Snout", V(0.45, 0.35, 0.5), c * CF(0.2, 0.35, -2.1), col:Lerp(C(0, 0, 0), 0.3), M.Fabric)
  for _, e in { -0.3, 0.3 } do P(m, "Ear", V(0.2, 0.45, 0.35), c * CF(0.2 + e * 1.2, 0.55, -1.3), col:Lerp(C(0, 0, 0), 0.3), M.Fabric); P(m, "Paw", V(0.3, 0.25, 0.9), c * CF(e, 0.13, -1.5), col, M.Fabric) end
  P(m, "Tail", V(0.2, 0.2, 1.1), c * CF(-0.4, 0.3, 1.5) * A(0, rad(30), 0), col, M.Fabric).Name = "Tail"
end
local function horse(c, col)
  local m = G("Horse", An); P(m, "Body", V(1.8, 2.0, 4.6), c * CF(0, 4.2, 0), col, M.Fabric); P(m, "Neck", V(1.1, 2.6, 1.3), c * CF(0, 5.6, -2.5) * A(rad(-32), 0, 0), col, M.Fabric)
  P(m, "Head", V(1.0, 1.1, 2.2), c * CF(0, 6.4, -3.7) * A(rad(28), 0, 0), col, M.Fabric); P(m, "Mane", V(0.3, 2.4, 0.8), c * CF(0, 6.1, -2.0) * A(rad(-32), 0, 0), C(40, 28, 22), M.Fabric)
  for _, e in { -0.6, 0.6 } do for _, f in { -1.8, 1.8 } do P(m, "Leg", V(0.5, 3.3, 0.5), c * CF(e, 1.65, f), col, M.Fabric); P(m, "Hoof", V(0.56, 0.4, 0.56), c * CF(e, 0.2, f), C(30, 26, 24), M.Fabric) end; P(m, "HorseEar", V(0.2, 0.5, 0.2), c * CF(e * 0.5, 7.2, -3.2), col, M.Fabric) end
  local t = P(m, "Tail", V(0.4, 2.6, 0.4), c * CF(0, 3.9, 2.5) * A(rad(14), 0, 0), C(40, 28, 22), M.Fabric); t:SetAttribute("Sway", 2)
end
local function crow(c)
  local m = G("Crow", An); P(m, "Body", V(0.5, 0.5, 1.0), c * CF(0, 0.4, 0) * A(rad(20), 0, 0), C(22, 22, 28), M.Fabric); P(m, "Head", V(0.4, 0.4, 0.4), c * CF(0, 0.75, -0.45), C(22, 22, 28), M.Fabric)
  P(m, "Beak", V(0.12, 0.12, 0.35), c * CF(0, 0.7, -0.8), C(60, 60, 64), M.SmoothPlastic)
end
local h5, h7, h3, hh, st = B("H5_Family"), B("H7_Boy"), B("H3_Widow"), B("Alley_HenHouse"), B("H10_Stable")
local function onWall(b, lx, lz, yaw, h) return bl(b, lx, lz, yaw) * CF(0, h, 0) end
cat(onWall(h7, 11, -9, 90, 3.6), C(20, 19, 24), true)                                  -- the black cat on the wall between 5 and 7, watching the lamp
cat(g(h3.face("F") * CF(1.6, 0, -2.2) * A(0, rad(160), 0)) * CF(0, 0.5, 0), C(214, 150, 70), false)   -- the widow's ginger cat on her porch
cat(gp(-12, 16, 200), C(150, 150, 150), true)                                          -- a grey one under the market stall
for k, q in { { -2, 3.6, 40 }, { 0.6, 5.4, 190 }, { 2.4, 4.2, 300 }, { -3, 6.6, 120 }, { 1.4, 7.4, 250 } } do hen(g(hh.face("F") * CF(q[1], 0, -q[2]) * A(0, rad(q[3]), 0)), ({ C(170, 110, 60), C(236, 228, 208), C(60, 50, 46) })[k % 3 + 1]) end
local fh = B("Farmhouse"); for k, q in { { 6, 5, 80 }, { 8, 7, 200 }, { 4, 8, 320 } } do hen(g(fh.face("F") * CF(q[1], 0, -q[2]) * A(0, rad(q[3]), 0)), ({ C(170, 110, 60), C(236, 228, 208), C(60, 50, 46) })[k]) end
duck(22, -22, 100, C(120, 96, 70)); duck(26, -21.4, 110, C(236, 232, 222)); duck(30, -22.6, 95, C(120, 96, 70)); duck(-52, -32, 250, C(236, 232, 222)); duck(-70, -30.6, 240, C(120, 96, 70))
dog(bl(h5, 7.4, 16.6, 220), C(170, 130, 80))                                           -- asleep by its kennel
dog(g(fh.face("F") * CF(-4.4, 0, -2.4) * A(0, rad(100), 0)), C(60, 50, 46))
horse(bl(st, 2, 11, 70), C(120, 80, 50)); horse(gp(-70, -140, 30), C(200, 190, 170)); horse(gp(-58, -148, 300), C(90, 60, 44))
local lamps = root.Lamps
for _, n in { "Lamp_6", "Lamp_Bakery" } do local lm = lamps:FindFirstChild(n); local cap = lm and lm:FindFirstChild("Finial"); if cap then crow(cap.CFrame * CF(0, 0.2, 0) * A(0, rad(n == "Lamp_6" and 40 or 200), 0)) end end   -- crows sit on the dead lamps, never the lit ones
local ch = B("Chapel"); for k = 0, 2 do crow(ch.cf * CF(0, ch.h + 9.4, -6 + k * 2.2) * A(0, rad(80 + k * 30), 0)) end
-- ----- fireflies over the stream, the green and the meadow: small, few, in drifts -----
local Ff = G("Fireflies", L); local R2 = Random.new(77)
for _, q in { { 30, -30, 14, 9 }, { -60, -26, 14, 8 }, { 3, 100, 8, 5 }, { 60, -100, 20, 7 }, { 120, 60, 18, 6 }, { -20, 196, 10, 4 } } do
  for i = 1, q[4] do
    local x, z = q[1] + R2:NextNumber(-q[3], q[3]), q[2] + R2:NextNumber(-q[3], q[3])
    local f = ball(Ff, "Firefly", 0.22, CF(W(x, z, gy(x, z) + R2:NextNumber(2, 7))), C(210, 255, 140), M.Neon); f.CastShadow = false; f.CanCollide = false; f:SetAttribute("Drift", i)
  end
end
-- ----- the market at night: stall lanterns left burning, the inn's door open and loud with light -----
for _, q in { { -13, 8 }, { -15, 15 } } do
  local c = gp(q[1], q[2], 0) * CF(1.6, 6.2, 0)
  local body = P(L, "StallLantern", V(0.7, 0.9, 0.7), c, C(255, 204, 132), M.Neon); body.Transparency = 0.25; body.CastShadow = false; body:SetAttribute("Sway", 2)
  P(L, "StallLanternHook", V(0.08, 0.9, 0.08), c * CF(0, 0.9, 0), iron, M.Metal); light(body, C(255, 186, 110), 1.0, 16).Name = "Light"
end
local inn = B("Inn"); local spill = P(L, "InnDoorSpill", V(3.2, 6.8, 0.1), inn.face("F") * CF(-6.4, 3.9, -0.26), C(255, 196, 120), M.Neon); spill.CastShadow = false
light(spill, C(255, 190, 120), 1.3, 22, true).Name = "Light"
for k = 0, 2 do local sh = P(L, "InnFigure", V(1.2, 3.6 + (k % 2) * 0.5, 0.04), inn.face("F") * CF(-7.2 + k * 0.9, 2.3, -0.34), C(46, 30, 22), M.SmoothPlastic); sh.CastShadow = false
  P(L, "InnFigureHead", V(0.8, 0.8, 0.04), inn.face("F") * CF(-7.2 + k * 0.9, 4.6 + (k % 2) * 0.3, -0.34), C(46, 30, 22), M.SmoothPlastic).CastShadow = false end
return ("life: %d smokes, %d door lanterns, %d figures at windows, %d animals"):format(smokes, lanterns, figures, #An:GetChildren())
