---------------------------------------------------------------- Eyes Down: every shot (V1 = s1-s8b) (projects/eyes-down/shots.md v1, plan_yes 2026-12-19), 30 fps
-- Cuts = each row's first word in words.json (studio/cuts_from_words.py s1 s10): s1 0, s2 1.067, s3 2.592, s5 4.896,
-- s7 6.579, s8 7.888, end 10.05 (s10 "At school" starts there). Cameras: OSCam (library/camera/OSCam.lua), the cookbook
-- recipe per row. Everyone in frame moves; only Mom's quoted line moves a mouth (Eli's narration is inner voice).
local FPS = 30
-- the whole video (cuts_from_words.py s1 s98, the locked voice); shot k starts at CUTS[k], NAMES[k] is its row
local CUTS = { 0, 1.067, 2.592, 3.742, 4.896, 6.579, 7.888, 8.958, 10.05, 11.167, 12.808, 14.492, 16, 16.95, 17.992, 18.958, 20.267, 21.883, 23.292, 24.175, 25.742, 26.367, 27.4, 28.517, 30.158, 32.042, 33.317, 34.458, 36, 36.75, 38.842, 39.917, 40.892, 42.771, 43.496, 44.754, 46.396, 47.721, 49.146, 50.187, 51.096, 52.337, 53.221, 54.471, 55.679, 56.754, 58.496, 59.962, 60.912, 61.937, 62.987, 64.562, 65.121, 65.579, 66.371, 67.338, 68.996, 70.062, 71.496, 72.504, 73.571, 74.512, 75.362, 76.938, 77.679, 78.779, 80.438, 82.096, 82.954, 84.221, 85.788, 87.096, 88.479, 89.938, 91.796, 92.888, 94.563, 96.361, 97.721, 99.661, 100.761, 102.601, 104.101, 105.221, 105.641, 107.801, 108.681, 110.221, 112.081, 113.341, 114.961, 115.841, 117.281, 118.561, 119.261, 121.301, 123.471, 124.688, 127.205 }
local NAMES = { "s1", "s2", "s3", "s3b", "s5", "s7", "s8", "s8b", "s10", "s11", "s12", "s13", "s14", "s15", "s16", "s17", "s18", "s19", "s20", "s21", "s22", "s23", "s24", "s25", "s26", "s27", "s28", "s29", "s30", "s31", "s32", "s33", "s34", "s35", "s36", "s37", "s38", "s39", "s40", "s41", "s42", "s43", "s44", "s45", "s46", "s47", "s48", "s49", "s49b", "s50", "s51", "s52", "s53", "s54", "s55", "s56", "s57", "s58", "s59", "s60", "s61", "s62", "s63", "s64", "s65", "s66", "s67", "s68", "s69", "s70", "s71", "s72", "s73", "s74", "s75", "s76", "s77", "s78", "s79", "s80", "s81", "s82", "s83", "s84", "s85", "s86", "s87", "s88", "s89", "s90", "s91", "s92", "s93", "s94", "s95", "s96", "s97", "s98" }
local IDX = {}; for k, n in NAMES do IDX[n] = k end
local END = CUTS[#CUTS]
local O = V(32000, 0, 0)
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}   -- run after the rigs are solved: held props go on the solved hands
local function after(f) AFTER[#AFTER + 1] = f end

-- faces: a missing key puts the drawn face back (the head's face() left the last emotion on)
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function mouth(key, t) local ph = hash(key) * 7; if math.sin((t + ph) * 2.6) < -0.75 then return 0 end; return ({ 0, 1, 2, 1 })[math.floor((t + ph) * 9) % 4 + 1] end
local function talk(r, who, emo, t) face(r, who, (emo and emo .. "_" or "") .. "talk_" .. mouth(r.Name, t)) end
local function pose(r, Pz) Act.apply(r, Pz) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT

-- shot props (ShotProps: the lens may touch them, overlap_check skips them). Bump ED_V when they change.
local function mk(parent, name, size, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic
  if shape then p.Shape = shape end
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false; p.TopSurface = Enum.SurfaceType.Smooth; p.Parent = parent
  return p
end
local ED_V = 6
local function ensureProps()
  if P:GetAttribute("ED_V") == ED_V then return end
  for _, n in { "EDOrange", "EDSprinkler", "EDTuesday", "EDPlane", "EDCoffee", "EDTrayHeld", "EDTongs", "EDFill", "EDTally", "EDStream" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
  local o = mk(P, "EDOrange", V(0.62, 0.62, 0.62), Color3.fromRGB(240, 132, 30), Enum.Material.SmoothPlastic, Enum.PartType.Ball)
  o.CastShadow = true
  -- the sprinkler: a green base, a brass head, and 28 droplets the frame places along the sweeping arc
  local s = Instance.new("Model"); s.Name = "EDSprinkler"
  mk(s, "Base", V(0.9, 0.18, 0.9), Color3.fromRGB(46, 110, 52), Enum.Material.Plastic, Enum.PartType.Cylinder).CFrame = CFrame.new(0, 0.09, 0) * CFrame.Angles(0, 0, rad(90))
  mk(s, "Head", V(0.18, 0.5, 0.18), Color3.fromRGB(180, 150, 70), Enum.Material.Metal).CFrame = CFrame.new(0, 0.42, 0)
  for k = 1, 28 do local d = mk(s, "Drop", V(0.09, 0.09, 0.22), Color3.fromRGB(214, 234, 250), Enum.Material.Glass); d.Transparency = 0.35 end
  s.PrimaryPart = s.Base; s.WorldPivot = CFrame.new(); s.Parent = P
  -- TUESDAY: the front page in the news box window (faces the road, -Z)
  local t = mk(P, "EDTuesday", V(1.1, 1.0, 0.04), Color3.fromRGB(236, 232, 220))
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.CanvasSize = Vector2.new(220, 200); g.LightInfluence = 1; g.Parent = t
  local function txt(y, h, s2, font)
    local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Position = UDim2.fromScale(0.04, y); l.Size = UDim2.fromScale(0.92, h)
    l.Text = s2; l.Font = font; l.TextScaled = true; l.TextColor3 = Color3.fromRGB(24, 24, 24); l.Parent = g
  end
  txt(0.02, 0.16, "MAPLE CREEK GAZETTE", Enum.Font.Bodoni); txt(0.2, 0.32, "TUESDAY", Enum.Font.GothamBlack)
  txt(0.56, 0.14, "SUNNY ALL DAY", Enum.Font.GothamBold); txt(0.72, 0.24, "Keep your eyes down, says mayor", Enum.Font.Gotham)
  local pl = mk(P, "EDPlane", V(0.5, 0.08, 0.9), Color3.fromRGB(246, 246, 240), Enum.Material.SmoothPlastic)   -- paper plane (a folded sheet)
  local wing = Instance.new("SpecialMesh"); wing.MeshType = Enum.MeshType.Wedge; wing.Parent = pl
  local cf = mk(P, "EDCoffee", V(0.03, 0.4, 0.4), Color3.fromRGB(92, 56, 30), Enum.Material.Glass, Enum.PartType.Cylinder); cf.Transparency = 0.1
  local th = workspace.SetCafeteria.Tables.EliTable.EliTray:Clone(); th.Name = "EDTrayHeld"
  for _, x in th:GetDescendants() do if x:IsA("BasePart") then x.Anchored = true; x.CanCollide = false; x.CanQuery = false end end
  th.Parent = P
  mk(P, "EDTongs", V(0.08, 0.08, 1.2), Color3.fromRGB(190, 192, 196), Enum.Material.Metal)
  local fl = mk(P, "EDFill", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); fl.Transparency = 1
  local pl2 = Instance.new("PointLight"); pl2.Range = 3.2; pl2.Color = Color3.fromRGB(255, 240, 225); pl2.Shadows = false; pl2.Parent = fl
  local tp = mk(P, "EDTally", V(1.5, 1.1, 0.02), Color3.fromRGB(246, 244, 236))
  local tg = Instance.new("SurfaceGui"); tg.Face = Enum.NormalId.Front; tg.CanvasSize = Vector2.new(300, 220); tg.LightInfluence = 1; tg.Parent = tp
  local tl = Instance.new("TextLabel"); tl.Name = "L"; tl.BackgroundTransparency = 1; tl.Size = UDim2.fromScale(0.92, 0.9); tl.Position = UDim2.fromScale(0.04, 0.05)
  tl.RichText = true; tl.TextWrapped = true; tl.TextScaled = true; tl.Font = Enum.Font.PermanentMarker; tl.TextColor3 = Color3.fromRGB(40, 40, 46); tl.Parent = tg
  mk(P, "EDStream", V(0.08, 1, 0.08), Color3.fromRGB(92, 56, 30), Enum.Material.Glass).Transparency = 0.1
  P:SetAttribute("ED_V", ED_V)
end

-- the sprinkler: the head sweeps 100 deg each way; drops fly along a parabola from it, phased so the arc is always full
local function sprinkler(x, z, T)
  local s = P.EDSprinkler; used[s] = true
  local g = ground(x, z, 4)
  s:PivotTo(CFrame.new(x, g, z))
  local sweep = rad(-100 + 200 * (0.5 + 0.5 * math.sin(T * 1.4)))
  for k, d in s:GetChildren() do
    if d.Name == "Drop" then
      local f = ((k / 28) + T * 1.6) % 1
      local dir = V(math.sin(sweep), 0, math.cos(sweep))
      local p = V(x, g + 0.6, z) + dir * (6.5 * f) + V(0, 3.2 * f - 3.6 * f * f, 0)
      local p2 = V(x, g + 0.6, z) + dir * (6.5 * (f + 0.02)) + V(0, 3.2 * (f + 0.02) - 3.6 * (f + 0.02) ^ 2, 0)
      d.CFrame = CFrame.lookAt(p, p2); d.Transparency = (f > 0.92) and 1 or 0.35
    end
  end
end

-- the town walks with heads bowed (every street shot): continuous in global time T, so shots cut into the same walk
local WALKERS = {   -- { who, key, x at T=0, z, dir (+1 = toward the school), speed }
  { "A1", "W1", -10.8, 13.7, 1, 2.6 }, { "S1", "W2", -40, 13.0, 1, 2.9 }, { "A2", "W3", 60, -12.4, -1, 2.7 },
  { "A3", "W4", -60, -13.6, 1, 2.8 }, { "S3", "W5", -19.5, 13.7, 1, 2.5 },
}
local function walkers(T, skip)
  local list = {}
  for _, w in WALKERS do
    if not (skip and skip[w[2]]) then
      local x = w[3] + w[5] * w[6] * T
      local r = actor(w[1], w[2]); put(r, O.X + x, 4, w[4], O.X + x + 20 * w[5], w[4]); clip(r, "walk_in_place", T * w[6] / 2.8); eyesDown(r)
      list[#list + 1] = r
    end
  end
  return list
end

-- the market: Eli faces the open west end of the second crate stand (x -17.5, z 17.3-19.9) from 1.9 studs, palm held out
-- in front of him under it (a portrait waist frame is ~2 studs wide: a hand out to the side never fits; Old Souls 056 holds
-- the prop up in front of the face); the lens is 3/4 from the road side; the orange man works past the far end of the stand
local MAN = { x = -12.4, z = 16.3 }
local ELI = { x = -19.4, z = 18.6 }
-- where the right palm is, after solve (orange in it)
local function palm(r, side) local s = r:GetScale(); return (r[(side == "L" and "Left" or "Right") .. " Arm"].CFrame * CFrame.new(0, -1.0 * s, -0.15 * s)).Position + V(0, 0.32, 0) end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn, mood, tag) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn, mood = mood or "street", tag = tag } end
-- by row name: sh("s10", "establishing", "class", fn); tag = the REC_SETGRADE entry (default: the mood)
local function sh(n, title, mood, fn, tag) local k = IDX[n]; assert(k, n); shot(k, n .. " " .. title, fn, mood, tag) end

-- s1 I caught the orange: frame 0 = the event. Eli bored, palm already under the crate lip; an orange tips over and drops in
shot(1, "s1 orange caught", function(t, u, d, T)
  local e = actor("Eli"); put(e, O.X + ELI.x, 4, ELI.z, O.X + ELI.x + 20, ELI.z); clip(e, "breathing_idle", T)
  pose(e, { LA = { 78, 0 }, HU = -2, HT = 30 }); face(e, "Eli")   -- LEFT palm (the road side, nearest the lens: the right was behind the crate) under the crate's end; eyes off to the road
  local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x, 30); clip(m, "breathing_idle", T)
  pose(m, { RA = { 78 + 14 * math.sin(T * 5), 6 }, LA = { 70, 10 }, BF = 10, HU = -14 }); face(m, "OrangeMan")   -- stacking fruit
  local ws = walkers(T)
  local o = P.EDOrange; used[o] = true
  after(function()
    local h = palm(e, "L")
    local top, lip = V(O.X - 16.4, 3.75, 17.9), V(O.X - 17.45, 3.6, 17.7)   -- off the open end, no lip there
    local p
    if u < 0.3 then p = top:Lerp(lip, ease(u / 0.3))
    else local k = clamp((u - 0.3) / 0.3); p = lip:Lerp(h, k) + V(0, 0.5 * math.sin(k * math.pi) * (1 - k), 0) end
    o.CFrame = CFrame.new(p) * CFrame.Angles(u * 6, u * 3, 0)
  end)
  local avoid = { m }; for _, w in ws do avoid[#avoid + 1] = w end
  return OSCam.push("s1", { sub = e, size = "waist", yaw = 40, dist = 7, aim = 3.9, push = 0.18, avoid = avoid }, u, d, T)
end)
-- s2 before the man even dropped it: he turns from the crate, hand still reaching; the orange is already in Eli's hand;
-- Eli tosses it back to him without looking
shot(2, "s2 tossed back", function(t, u, d, T)
  local e = actor("Eli"); put(e, O.X + ELI.x, 4, ELI.z, O.X + ELI.x + 20, ELI.z); clip(e, "breathing_idle", T)
  local toss = ease((u - 0.5) / 0.25)
  pose(e, { LA = { 78 + 30 * toss, 0 }, HU = -2, HT = 30 }); face(e, "Eli")   -- an underhand flick toward the man, eyes still away
  local turn = ease(u / 0.35)
  local m = actor("OrangeMan"); local yaw = rad(180 + 90 * turn)   -- from facing the street (-Z), wiping his hands, to facing Eli (-X)
  put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x + 20 * math.sin(yaw), MAN.z + 20 * math.cos(yaw)); clip(m, "breathing_idle", T)
  local catch = ease((u - 0.72) / 0.18)
  pose(m, { RA = { 70 + 15 * turn - 10 * catch, -10 }, LA = { 30 * (1 - turn), 0 }, BF = 4, HU = -6 + 8 * turn, BT = -6 * (1 - catch) }); face(m, "OrangeMan")
  local ws = walkers(T, { W5 = true })   -- W5 crossed the lens in front of the man (v1b)
  local o = P.EDOrange; used[o] = true
  after(function()
    local a, b = palm(e, "L"), palm(m)
    local k = clamp((u - 0.55) / 0.3)
    local p = (k <= 0) and a or a:Lerp(b, k) + V(0, 1.2 * math.sin(k * math.pi), 0)
    o.CFrame = CFrame.new(p) * CFrame.Angles(u * 5, u * 2, 0)
  end)
  local avoid = { e }; for _, w in ws do avoid[#avoid + 1] = w end
  return OSCam.push("s2", { sub = m, size = "full", yaw = 40, aim = 4.45, push = 0.12, avoid = avoid, fg = "Crate" }, u, d, T)
end)
-- s3 That was forty-one times on the same Tuesday: the morning block from across the road; Eli walks on to school past
-- the news box (TUESDAY); every walker eyes down
local function block(T)
  local t = T - CUTS[3]
  local x = -8.3 + 2.8 * t   -- in frame from frame 0 (probe: x -8.3 lands ~90% across), W1 ahead + W5 behind him, same way (crossing walkers clipped through him)
  local e = actor("Eli"); put(e, O.X + x, 4, 14.4, O.X + x + 20, 14.4); clip(e, "walk_in_place", t); head(e, 6, 0); face(e, "Eli")
  local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x, 30); clip(m, "breathing_idle", T)
  pose(m, { RA = { 78 + 14 * math.sin(T * 5), 6 }, LA = { 70, 10 }, BF = 10, HU = -14 })
  local ws = walkers(T)
  local np = P.EDTuesday; used[np] = true; np.CFrame = CFrame.new(O.X - 5.6, 2.55, 10.66)   -- front page faces the road (-z), on the NewsBox's road face (z 10.7): turned 180 it sat inside the solid box
  local avoid = { m }; for _, w in ws do avoid[#avoid + 1] = w end
  return e, avoid, function(tt) return V(O.X - 8.3 + 2.8 * tt, 4, 14.4) end
end
shot(3, "s3 the block", function(t, u, d, T)
  local e, avoid = block(T)
  avoid[#avoid + 1] = e   -- across the road looking north (yaw 180): the market, the TUESDAY box and the block; nobody in front of the lens
  return OSCam.wide("s3", { center = V(O.X - 4, 0.5, 14), yaw = 180, dist = 29, lens = 3.4, fov = 40, aim = 3.35, push = 0.05, pan = 0.12, avoid = avoid }, u, d, T)
end)
-- s3b on the same Tuesday: insert (cookbook 013) on the TUESDAY front page in the news box; it faces the sidewalk (+z),
-- the lens on the road side, low, pushing in
shot(4, "s3b Tuesday box", function(t, u, d, T)
  local e, avoid = block(T); avoid[#avoid + 1] = e
  local pp = V(O.X - 5.6, 1.05, 10.66)   -- push aims at sub + 1.5 (close size): the paper centre, y 2.55
  return OSCam.push("s3b", { sub = CFrame.lookAt(pp, pp - V(0, 0, 1)), size = "close", yaw = -12, dist = 4.0, fov = 40, push = 0.22, avoid = avoid }, u, d, T)   -- from the road; Eli walks on behind the box
end)

-- the porch, along its depth: Mom by the door (the DoorTrim slab, z 29.85-30.07, x -107..-103 is a solid panel in front
-- of the real door: nobody can walk through it, so Eli starts on the mat, already out) and faces the street; Eli steps to
-- the top of the steps and turns back to her, so every lens on him sits in the step opening (z ~24, x -103..-107)
local MOM = { x = -106.1, z = 28.9 }
local ELIP = { x = -105.0, z = 26.6 }
local function porch(T, o)
  o = o or {}
  local e = actor("Eli")
  if o.step then
    local k = ease(o.step); local turn = ease((o.step - 0.75) / 0.25)
    local x, z = -103.9 + (ELIP.x + 103.9) * k, 28.5 + (ELIP.z - 28.5) * k
    local tx, tz = x + (MOM.x - x) * turn, (z - 20) + (MOM.z - (z - 20)) * turn   -- walks to the street, then turns to Mom
    put(e, O.X + x, 4, z, O.X + tx, tz); clip(e, k < 1 and "walk_in_place" or "breathing_idle", T)
  else put(e, O.X + ELIP.x, 4, ELIP.z, O.X + MOM.x, MOM.z); clip(e, "breathing_idle", T) end
  local m = actor("Mom"); put(m, O.X + MOM.x, 4, MOM.z, O.X + ELIP.x, ELIP.z); clip(m, "breathing_idle", T + 1)
  sprinkler(O.X - 99.5, 20.0, T)
  local nb = actor("A2", "Neighbour"); put(nb, O.X - 88, 4, 23, O.X - 84, 23); clip(nb, "breathing_idle", T + 3)   -- waters the roses next door, eyes down
  pose(nb, { RA = { 55 + 6 * math.sin(T * 2.1), 4 }, BF = 8, HU = -20 })
  return e, m, nb
end
-- s5 Every morning, Mom fixes my collar: Eli steps out onto the porch and turns back to Mom; she bends and straightens his
-- hoodie collar with both hands; the sprinkler sweeps the lawn
shot(5, "s5 collar", function(t, u, d, T)
  local e, m, nb = porch(T, { step = u / 0.45 })
  local k = ease((u - 0.45) / 0.3)
  pose(m, { RA = { 20 + 56 * k, -14 * k }, LA = { 20 + 56 * k, -14 * k }, BF = 14 * k,   -- 92 deg crossed her chin from the lens (v1f)
  HU = -10 * k + 3 * math.sin(T * 3) * k })
  face(m, "Mom", "happy"); face(e, "Eli")
  return OSCam.push("s5", { sub = m, size = "full", yaw = 38, dist = 11, aim = 4.45, push = 0.12, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end)
-- s7 and says the same thing: she smiles, about to say it, hands still on his collar
shot(6, "s7 Mom smiles", function(t, u, d, T)
  local e, m, nb = porch(T)
  pose(m, { RA = { 80 + 10 * math.sin(T * 5), -14 + 6 * math.sin(T * 3) }, LA = { 30 + 10 * math.sin(T * 1.7), 4 }, BF = 5, BT = 4 * math.sin(T * 1.1), HU = -6 + 4 * math.sin(T * 2), HT = 12 * math.sin(T * 1.2) })   -- smoothing the collar, head tilting: s7 measured near-static   -- nearly upright: a bent head filmed from above showed only floor
  pose(e, { HU = 6 + 2 * math.sin(T * 1.6) }); face(m, "Mom", "happy"); face(e, "Eli")
  -- over Eli's left shoulder (s8 takes the right): her hands land on his collar in frame, not on an empty lens
  return OSCam.ots("s7", { speaker = m, listener = e, side = -1, fov = 50, back = 3.6, off = 3.0, push = 0.18, avoid = { nb } }, u, d, T)   -- wider (zaiyh 2026-12-20): her hands and body act in view
end)
-- s8 Eyes down, Eli, the sun's bright today: over Eli's shoulder; she says it warmly, glances once at the sky and back,
-- tips his chin down with one finger; he turns to go
local function momLine(T)
  local u = (T - CUTS[7]) / (CUTS[9] - CUTS[7])   -- one action over both angles
  local e, m, nb = porch(T)
  local look = math.sin(clamp((u - 0.3) / 0.25) * math.pi)   -- up to the sky and back
  local tip = ease((u - 0.6) / 0.15) * (1 - ease((u - 0.82) / 0.1))
  local go = ease((u - 0.84) / 0.16)   -- Eli turns to go (the plan's last beat)
  pose(m, { RA = { 28 + 82 * tip, -10 }, LA = { 22 + 8 * math.sin(T * 2), 0 }, BF = 5, BT = 3 * math.sin(T * 1.3), HU = -8 + 34 * look, HT = 18 * look + 6 * go })
  pose(e, { HU = 6 - 20 * tip, HT = -40 * go, BT = -20 * go })   -- arms down: an OTS listener's arms must not cross the face line
  talk(m, "Mom", "happy", T - CUTS[7]); face(e, "Eli")
  return e, m, nb
end
-- s8 Eyes down, Eli: over Eli's shoulder, wider (her body in view); she says it warmly and glances at the sky
shot(7, "s8 Eyes down", function(t, u, d, T)
  local e, m, nb = momLine(T)
  return OSCam.ots("s8", { speaker = m, listener = e, side = 1, fov = 50, back = 3.6, off = 3.0, push = 0.28, slide = 0.6, avoid = { nb } }, u, d, T)   -- push 0.28: measured near-static at 0.12 (v1e)
end)
-- s8b the sun's bright today: side-on two-shot from the lawn, so the chin tip reads (from behind Eli her arm hid her
-- face) and Eli turns to go
shot(8, "s8b chin tip", function(t, u, d, T)
  local e, m, nb = momLine(T)   -- 3/4 front of Mom from her left, s5's side: her face and the tipping finger both read
  return OSCam.push("s8b", { sub = m, size = "full", yaw = 50, lens = 4.8, aim = 4.45, push = 0.14, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end)


---------------------------------------------------------------- CLASSROOM (SetClassUS, 35000): s10-s19, s28-s37, s47-s57
-- the class faces -Z: board z -17.9 (x -11..11), Kemp's spot (2.5, -14.5), her desk (-14, -13.4) with the mug, rows of
-- desks at z -7, -1.5, 4, 9.5 (seat 1.95 behind each), cols x -14.5 -9.5 -4.5 2.5 7.5 12.5; Eli's window seat (-15.5),
-- the empty desk (-9.5, row 3), Nate (-4.5, row 3); windows at x -22.5; clock (0, 12.4, -17.9) shows 9:14
local CO = V(35000, 0, 0)
local COLS, ROWS = { -14.5, -9.5, -4.5, 2.5, 7.5, 12.5 }, { -7, -1.5, 4, 9.5 }
local KIDS = { S1 = { 1, 2 }, S3 = { 1, 5 }, S6 = { 1, 4 }, S4 = { 2, 1 }, S10 = { 2, 3 }, S5 = { 2, 4 }, S8 = { 2, 6 },
  S7 = { 3, 4 }, S9 = { 4, 2 }, S2 = { 4, 4 } }   -- S2 back row behind S5 (the paper plane, s16-s17)
local function seatOf(k) local d = KIDS[k]; return V(CO.X + COLS[d[2]], 1.9, ROWS[d[1]] + 1.95) end
-- everyone writes, heads bowed; ph per kid so nobody moves in step; skip = kids a shot poses itself
local function classKids(T, skip, look, k01)
  local list = {}
  for k in KIDS do
    if not (skip and skip[k]) then
      local p = seatOf(k); local r = actor(k, "C" .. k); sit(r, p.X, p.Y, p.Z, p.X, -40, T + hash(k) * 3)
      local ph = hash(k) * 10
      local Pz = { RA = { 38 + 4 * math.sin(T * 7 + ph), -8 }, LA = { 30, 6 }, BF = 14, HU = -22 + 3 * math.sin(T * 1.3 + ph), HT = 6 * math.sin(T * 0.7 + ph) }
      if look then   -- every head turns to the same point together, eyes up, then holds dead still (only breathing)
        local a = math.deg(math.atan2(-(look.X - p.X), -(look.Z - p.Z))); local q = k01 or 1
        local ht = math.clamp(a, -70, 70); local bt = math.clamp(a - ht, -40, 40)
        Pz = { RA = { 34, -8 }, LA = { 28, 6 }, BF = 14 * (1 - q), BT = bt * q, HU = -22 * (1 - q) + 4 * q, HT = Pz.HT * (1 - q) + ht * q }
      end
      pose(r, Pz)
      list[#list + 1] = r
    end
  end
  return list
end
local function eliDesk(T, o)
  o = o or {}
  local es = workspace.SetClassUS:GetAttribute("EliSeat")
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, -40, T); face(e, "Eli", o.emo or "worried2")
  return e
end
local function nateDesk(T, o)
  local ns = workspace.SetClassUS:GetAttribute("NateSeat")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, T + 0.6)
  pose(n, { RA = { 50 + 6 * math.sin(T * 5), -6 }, LA = { 40, 4 }, BF = 12, HU = -20 })   -- doodling, eyes down
  face(n, "Nate", (o and o.emo) or "happy")
  return n
end
-- a hand-placed move (dense rooms, where the solver lands behind desks and heads): lens p -> aim l in set coords (base B),
-- pushed o.push of the way in, panned o.pan studs sideways, Old Souls handheld; logged like OSCam so the checks see it
local function fix(key, B, p, l, o, u, d, T)
  o = o or {}; local P0, L0 = B + V(unpack(p)), B + V(unpack(l))
  local right = (L0 - P0):Cross(Vector3.yAxis).Unit * (o.pan or 0.3) * 0.5
  local mv = { p0 = P0, p1 = P0:Lerp(L0, o.push or 0.12), l0 = L0 - right, l1 = L0 + right - V(0, o.tilt or 0, 0), fov = o.fov or 40 }
  OSCam.LOG[key] = "fixed"
  return OSCam.handheld(OSCam.at(mv, u), T, o.hand or 0.3), mv.fov, (L0 - P0).Magnitude
end
local function kemp(T, x, z, tx, tz) local k = actor("Kemp"); put(k, CO.X + x, 4, z, CO.X + tx, tz); clip(k, "breathing_idle", T); return k end
local function avoidAll(...) local l = {}; for _, x in { ... } do if typeof(x) == "table" then for _, r in x do l[#l + 1] = r end else l[#l + 1] = x end end; return l end
local function clockAt(minute, second)   -- the wall clock's hands (set parts, posed every class frame)
  local c = CFrame.new(CO + V(0, 12.4, -17.62)); local hs = {}
  for _, h in workspace.SetClassUS.Front:GetChildren() do if h.Name == "Hand" then hs[#hs + 1] = h end end
  table.sort(hs, function(a, b) return a.Size.X > b.Size.X end)   -- hour (widest), minute, second
  local ang = { -(9 * 30 + minute * 0.5), -(minute * 6), -(second * 6) }
  for k, h in hs do h.CFrame = c * CFrame.Angles(0, 0, rad(ang[k])) * CFrame.new(0, h.Size.Y / 2 - 0.06, 0.02 * k) end
end

-- s10 At school, Mrs. Kemp: establishing from low behind the back row, heads down writing, Kemp chalking the sun
sh("s10", "class wide", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  local k = kemp(T, 2.5, -15.2, 2.5, -40); pose(k, { RA = { 140 + 12 * math.sin(T * 6), 10 }, HU = 8, HT = 10 * math.sin(T * 2) }); face(k, "Kemp", "happy")
  return fix("s10", CO, { 13.5, 5.4, 15.2 }, { -3, 4.0, -12 }, { fov = 44, push = 0.08, pan = 1.2 }, u, d, T)
end)
-- s11 teaches the same sun lesson: she taps the chalk sun, turns to the class smiling, talking
sh("s11", "Kemp turns", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T)
  local turn = ease((u - 0.35) / 0.3); local yaw = rad(180 * turn)
  local k = actor("Kemp"); put(k, CO.X + 2.5, 4, -15.2, CO.X + 2.5 + 20 * math.sin(yaw), -15.2 - 20 * math.cos(yaw)); clip(k, "talking_general", T)
  local tap = 1 - turn
  pose(k, { RA = { 70 + 70 * tap + 8 * math.sin(T * 9) * tap, 8 }, HU = 6 * tap }); talk(k, "Kemp", "happy", T)
  return fix("s11", CO, { 5.0, 5.0, -6.6 }, { 2.5, 4.4, -15.2 }, { fov = 38, push = 0.18 }, u, d, T)
end)
-- s12 It's ninety-three million miles away: the chalk underlines 93,000,000 MILES AWAY, her face at the frame top
sh("s12", "board insert", "class", function(t, u, d, T)
  clockAt(13, 20 + T)
  local k = actor("Kemp"); put(k, CO.X + 0.6, 4, -16.0, CO.X + 0.6, -40); clip(k, "talking_general", T)
  local sweep = ease(u / 0.8)
  pose(k, { RA = { 108 + 4 * math.sin(T * 3), -30 + 60 * sweep }, HU = -4, HT = -12 }); talk(k, "Kemp", "happy", T)
  local bc = CO + V(2.2, 3.9, -17.8)   -- the line's middle (board x 2.2, y 6.9) at HRP height for push (aim = sub + 1.5)
  return fix("s12", CO, { 6.2, 6.4, -11.6 }, { 1.2, 7.0, -17.8 }, { fov = 44, push = 0.2 }, u, d, T)
end)
-- s13 and it keeps us safe: Kemp faces the class, hands together; kids keep eyes down
sh("s13", "keeps us safe", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  local k = kemp(T, -1, -14.2, -1, 20); clip(k, "talking_general", T)
  pose(k, { RA = { 16 + 3 * math.sin(T * 2), -9 }, LA = { 16 + 3 * math.sin(T * 2), -9 }, BT = 6 * math.sin(T * 1.2), HU = 4, HT = 14 * math.sin(T * 0.9) }); talk(k, "Kemp", "happy", T)
  return fix("s13", CO, { -1.2, 5.1, 2.5 }, { -1, 3.9, -14.2 }, { fov = 38, push = 0.14 }, u, d, T)
end)
-- s14 At nine fourteen: the wall clock, the minute hand clicks onto 9:14, the second hand sweeps
sh("s14", "clock", "class", function(t, u, d, T)
  clockAt(u < 0.55 and 13 or 14, 52 + 8 * u / 0.55)
  local cc = CO + V(0, 10.9, -17.9)
  return fix("s14", CO, { 0.6, 11.2, -13.6 }, { 0, 12.4, -17.9 }, { fov = 40, push = 0.12, hand = 0.2 }, u, d, T)
end)
-- s15 she spills her coffee: her elbow knocks the mug at her desk, coffee floods the papers, she gasps
sh("s15", "coffee", "class", function(t, u, d, T)
  clockAt(14, 2 + T - CUTS[IDX.s15]); local ks = classKids(T)
  local k = kemp(T, -14, -15.0, -14, 0)
  local knock = ease(u / 0.3)
  pose(k, { RA = { 30 + 40 * knock, 40 - 30 * knock }, LA = { 30 + 40 * ease((u - 0.35) / 0.15), 10 }, BF = 10, HU = -16, BT = -8 * knock }); face(k, "Kemp", u > 0.3 and "shocked" or "happy")
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug; local m0 = mug:GetAttribute("Home") or mug:GetPivot(); mug:SetAttribute("Home", m0)
  local tip = ease((u - 0.2) / 0.2)
  mug:PivotTo(m0 * CFrame.new(0.15 * tip, 0, 0) * CFrame.Angles(0, 0, -rad(92) * tip))
  local pd = P.EDCoffee; used[pd] = true; local r = 0.2 + 1.3 * ease((u - 0.3) / 0.6)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.5)) * CFrame.Angles(0, 0, rad(90))
  return fix("s15", CO, { -7.6, 5.2, -8.4 }, { -14.6, 4.9, -14.4 }, { fov = 42, push = 0.15 }, u, d, T)
end)
-- s16 The same paper plane: a back-row kid launches it, arm follows through
local function plane(T)
  local a, b = CUTS[IDX.s16], CUTS[IDX.s17 + 1]
  local f = clamp((T - a - 0.45) / 1.05)   -- leaves his hand at 0.45 s, hits S5 1.05 s later
  local s2, s5 = seatOf("S2"), seatOf("S5")
  local p0, p1 = s2 + V(0.4, 3.4, -1.0), s5 + V(0, 4.6, 0.55)
  local p = p0:Lerp(p1, f) + V(0, 1.6 * math.sin(f * math.pi), 0)
  local pl = P.EDPlane; used[pl] = true
  if T - a < 0.45 then p = s2 + V(0.55, 3.6 + 0.3 * ((T - a) / 0.45), -0.6) end
  if f >= 1 then p = s5 + V(0.3, 2.1, 1.2) end   -- bounced off his head onto the desk behind
  pl.CFrame = CFrame.lookAt(p, p + (p1 - p0).Unit + V(0, 0.2 * math.cos(f * math.pi), 0)) * CFrame.Angles(0, 0, rad(10 * math.sin(T * 9)))
  return f
end
sh("s16", "plane thrown", "class", function(t, u, d, T)
  clockAt(14, 3 + T - CUTS[IDX.s15]); local ks = classKids(T, { S2 = true })
  local p = seatOf("S2"); local r = actor("S2", "CS2"); sit(r, p.X, p.Y, p.Z, p.X, -40, T)
  local th = ease(u / 0.45); local fol = ease((u - 0.45) / 0.3)
  pose(r, { RA = { 100 + 50 * th - 80 * fol, 10 }, BF = 6 + 10 * fol, HU = 6, BT = -10 + 16 * fol }); face(r, "S2")
  plane(T)
  return fix("s16", CO, { 6.6, 5.2, 15.6 }, { 0.5, 4.2, 5.5 }, { fov = 42, push = 0.12 }, u, d, T)
end)
-- s17 hits the same kid: the plane bonks the back of S5's head; he does not even turn
sh("s17", "plane hits", "class", function(t, u, d, T)
  clockAt(14, 4 + T - CUTS[IDX.s15]); local ks = classKids(T, { S5 = true })
  local p = seatOf("S5"); local r = actor("S5", "CS5"); sit(r, p.X, p.Y, p.Z, p.X, -40, T)
  local f = plane(T)
  local bonk = (f >= 1) and math.max(0, 1 - (T - (CUTS[IDX.s16] + 1.5)) / 0.25) or 0
  pose(r, { RA = { 38 + 4 * math.sin(T * 7), -8 }, LA = { 30, 6 }, BF = 14 + 8 * bonk, HU = -22 - 10 * bonk })
  return fix("s17", CO, { 5.0, 5.0, -7.6 }, { 2.4, 4.2, 0.7 }, { fov = 40, push = 0.14 }, u, d, T)
end)
-- s18 The desk next to mine is always empty: Eli glances at the empty desk beside him, turning his pencil
sh("s18", "empty desk", "class", function(t, u, d, T)
  clockAt(14, 6 + T - CUTS[IDX.s15]); local ks = classKids(T); local n = nateDesk(T)
  local e = eliDesk(T); local g = ease((u - 0.25) / 0.25) * (1 - ease((u - 0.8) / 0.2) * 0.5)
  pose(e, { RA = { 50 + 10 * math.sin(T * 4), -6 }, LA = { 38, 4 }, BF = 10, HU = -8, HT = -55 * g })
  return fix("s18", CO, { -11.6, 4.3, 0.2 }, { -14.6, 3.9, 6.0 }, { fov = 38, push = 0.15 }, u, d, T)
end)
-- s19 and nobody says why: the room from the front corner, one empty desk in a full class, nobody looks at it
sh("s19", "class front", "class", function(t, u, d, T)
  clockAt(14, 8 + T - CUTS[IDX.s15]); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  pose(e, { RA = { 50 + 6 * math.sin(T * 6), -6 }, BF = 12, HU = -20 })
  return fix("s19", CO, { 8.5, 4.6, -15.8 }, { -7, 3.4, 5 }, { fov = 44, push = 0.08, pan = 1.0 }, u, d, T)
end)

-- the catch (s28-s37): Eli at Kemp's desk front, the mug in his hands; the class turns to stare
local function tally(T, n)   -- Eli's page of tally marks (42 on day forty-two)
  local pg = P.EDTally; used[pg] = true
  pg.CFrame = CFrame.new(CO + V(-15.3, 3.235, 4.25)) * CFrame.Angles(-math.pi / 2, 0, 0)
  local g = pg.SurfaceGui.L; local full = math.floor(n / 5); local t = string.rep("<s>IIII</s> ", full) .. string.rep("I", n % 5)
  g.Text = t
end
local function catcher(T, o)   -- Eli standing at the front of Kemp's desk, mug in both hands
  local e = actor("Eli"); put(e, CO.X - 14.2, 4, -10.1, CO.X - 14.2, -40, { y = 0 }); clip(e, "breathing_idle", T)
  pose(e, { RA = { 62, -12 }, LA = { 62, -12 }, HU = (o and o.hu) or 4, HT = (o and o.ht) or 0 }); face(e, "Eli", (o and o.emo) or "worried2")
  if not (o and o.noMug) then
    local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
    after(function() mug:PivotTo(Act.handsCF(e, 0.05) * CFrame.new(0, 0.05, -0.15)) end)
  end
  return e
end
local function kempDesk(T, emo) local k = kemp(T, -14, -15.0, -14, 0); face(k, "Kemp", emo or "happy"); return k end
sh("s28", "tally 42", "class", function(t, u, d, T)
  clockAt(14, 0 + T - CUTS[IDX.s28]); local e = eliDesk(T, { emo = "worried2" }); tally(T, 41 + (u > 0.55 and 1 or 0))
  pose(e, { RA = { 56 + 4 * math.sin(u * 30) * (u < 0.6 and 1 or 0), -10 }, LA = { 30, 4 }, BF = 16, HU = -26 })
  return fix("s28", CO, { -13.9, 4.3, 2.9 }, { -15.3, 3.3, 4.3 }, { fov = 40, push = 0.14, hand = 0.2 }, u, d, T)
end)
sh("s29", "the catch", "class", function(t, u, d, T)
  clockAt(14, 2 + T - CUTS[IDX.s29]); local ks = classKids(T, nil, nil)
  local k = kempDesk(T); local sw = ease(u / 0.3)
  pose(k, { RA = { 30 + 40 * sw, 40 - 30 * sw }, BF = 10, HU = -16, BT = -8 * sw })
  local e = catcher(T, { emo = "worried2", hu = -8 })
  for _, r in ks do if r.Name == "CS1" or r.Name == "CS6" or r.Name == "CS3" then pose(r, { RA = { 34, -8 }, LA = { 28, 6 }, BF = 4, HU = 2 * ease((u - 0.4) / 0.3) }) end end
  return fix("s29", CO, { -4.0, 5.2, -4.0 }, { -14.0, 4.3, -11.8 }, { fov = 42, push = 0.15 }, u, d, T)
end)
sh("s30", "Kemp froze", "class", function(t, u, d, T)
  clockAt(14, 4 + T - CUTS[IDX.s29]); local k = kempDesk(T, "shocked"); pose(k, { RA = { 46, 20 }, HU = -10 })
  local e = catcher(T)
  return OSCam.push("s30", { sub = k, size = "close", yaw = -18, push = 0.1, avoid = { e } }, u, d, T)
end)
sh("s31", "class stares", "class", function(t, u, d, T)
  clockAt(14, 5 + T - CUTS[IDX.s29]); local e = catcher(T)
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), ease(u / 0.22)); local n = nateDesk(T)
  local k = kempDesk(T, "shocked"); pose(k, { RA = { 46, 20 }, HU = -10 })
  return fix("s31", CO, { -11.4, 4.6, -16.4 }, { -4, 3.6, 4 }, { fov = 44, push = 0.06, pan = 0.6 }, u, d, T)
end)
sh("s32", "nobody blinked", "class", function(t, u, d, T)
  clockAt(14, 7 + T - CUTS[IDX.s29]); local e = catcher(T)
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1)
  return fix("s32", CO, { -11.6, 4.5, -9.2 }, { 4, 4.0, 0.45 }, { fov = 40, push = 0.1 }, u, d, T)
end)
sh("s33", "she smiled", "class", function(t, u, d, T)
  clockAt(14, 8 + T - CUTS[IDX.s29]); local k = kempDesk(T, u > 0.35 and "happy" or "shocked"); pose(k, { RA = { 30, 14 }, HU = -8 })
  local e = catcher(T)
  return OSCam.ots("s33", { speaker = k, listener = e, side = 1, fov = 44, back = 3.2, off = 2.4, push = 0.14 }, u, d, T)
end)
sh("s34", "poured out", "class", function(t, u, d, T)
  clockAt(14, 9 + T - CUTS[IDX.s29]); local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1)
  local k = kempDesk(T, "happy"); local take = ease(u / 0.35); local tip = ease((u - 0.45) / 0.35)
  pose(k, { RA = { 40 + 40 * take - 10 * tip, 10 }, BF = 6, HU = -14 })
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 62 - 50 * take, -12 }, LA = { 62 - 50 * take, -12 }, HU = 2 })
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
  after(function()
    local hand = (k["Right Arm"].CFrame * CFrame.new(0, -1.0, -0.1)).Position
    local held = (u < 0.3) and (Act.handsCF(e, 0.05) * CFrame.new(0, 0.05, -0.15)).Position or hand
    mug:PivotTo(CFrame.new(held) * CFrame.Angles(0, 0, -rad(110) * tip))
  end)
  local pd = P.EDCoffee; used[pd] = true; local r = 0.1 + 0.6 * ease((u - 0.6) / 0.4)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  return fix("s34", CO, { -4.0, 5.2, -4.2 }, { -14.0, 4.3, -12.0 }, { fov = 42, push = 0.14 }, u, d, T)
end)
sh("s35", "splash", "class", function(t, u, d, T)
  local k = kempDesk(T, "happy"); pose(k, { RA = { 70, 10 }, BF = 6, HU = -14 })
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
  after(function() mug:PivotTo(CFrame.new(CO + V(-13.8, 4.6, -12.6)) * CFrame.Angles(0, 0, -rad(115))) end)
  local pd = P.EDCoffee; used[pd] = true; local r = 0.6 + 0.35 * ease(u)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  local st = P.EDStream; used[st] = true; local h = 0.25 + 1.6 * ease(u)
  st.Size = V(0.08, h, 0.08); st.CFrame = CFrame.new(CO + V(-13.0, 3.45 - h / 2, -11.85))
  return fix("s35", CO, { -11.6, 4.6, -10.0 }, { -13.6, 3.5, -12.5 }, { fov = 40, push = 0.12, hand = 0.2 }, u, d, T)
end)
sh("s36", "try again", "class", function(t, u, d, T)
  local k = kempDesk(T); pose(k, { RA = { 22, 6 }, HU = -8, BF = 4 }); talk(k, "Kemp", "happy", T)
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 10, -4 }, LA = { 10, -4 }, HU = 4 })
  local pd = P.EDCoffee; used[pd] = true; pd.Size = V(0.03, 1.9, 1.9); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  return fix("s36", CO, { -12.6, 5.4, -7.9 }, { -14.0, 5.5, -15.0 }, { fov = 40, push = 0.14 }, u, d, T)
end)
sh("s37", "they knew", "class", function(t, u, d, T)
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 10, -4 }, LA = { 10, -4 }, HU = 4, HT = 20 })
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1); local n = nateDesk(T)
  local k = kempDesk(T); pose(k, { RA = { 18, 6 }, HU = -4 })
  return fix("s37", CO, { 15.5, 5.4, 14.0 }, { -12, 4.0, -11 }, { fov = 44, push = 0.06, pan = 0.6 }, u, d, T)
end)

---------------------------------------------------------------- CAFETERIA (SetCafeteria, 37000): s20-s25, s38-s46
-- the serving counter runs along x -19..-1 at z -16 (sneeze guard y 4, z -15.4); the lunch lady at (-15.7, -18.5) behind
-- the fish sticks; the line waits at z -12.6 facing -Z; EliTable (x -20..-6, z 16.5): Eli's stool z 14.1 (faces +Z),
-- Nate's z 18.9 (faces -Z), their trays on it (Eli's burnt stick on his left); diners at the other tables
local FA = V(37000, 0, 0)
local function lunchLady(T, emo, talking)
  local ll = actor("LunchLady"); put(ll, FA.X - 15.7, 4, -18.5, FA.X - 15.7, 0); clip(ll, "breathing_idle", T)
  if talking then talk(ll, "LunchLady", "worried", T) else face(ll, "LunchLady", emo or "worried2") end   -- only worried faces: her base face has fangs
  return ll
end
local function line(T, skip)   -- kids in line, trays in hand, shuffling a half step now and then
  local list = {}
  for i, w in { { "S1", -11.6 }, { "S2", -8.2 }, { "S3", -4.8 }, { "S6", -1.4 } } do
    if not (skip and skip[w[1]]) then
      local r = actor(w[1], "F" .. w[1]); local x = FA.X + w[2] + 0.35 * ease((math.sin(T * 0.8 + i) + 1) / 2)
      put(r, x, 4, -12.6, x, -40); Act.play(r, "carry", T + i, { ph = i }); eyesDown(r)
      list[#list + 1] = r
    end
  end
  return list
end
local DINERS = { { "S4", -13, 9, 0, -1 }, { "S5", -13, 9, 4.6, 1 }, { "S7", -13, 1.5, 0, -1 }, { "S8", 13, 9, 0, 1 },
  { "A1", 13, 1.5, 4.6, -1 }, { "A2", 13, 16.5, 0, -1 }, { "A3", -13, -6, -4.6, 1 }, { "S9", 13, -6, 2.3, 1 }, { "S10", -13, -6, 2.3, -1 } }
local function diners(T, skip)   -- seated either side of their tables, eating with heads down
  local list = {}
  for i, d in DINERS do
    if not (skip and skip[d[1]]) then
      local r = actor(d[1], "F" .. d[1]); local x, z = FA.X + d[2] + d[4], d[3] + 2.4 * d[5]
      sit(r, x, 1.9, z, x, d[3] + 40 * -d[5], T + i * 0.37)
      local ph = i * 1.7; local bite = math.max(0, math.sin(T * 2.2 + ph))
      pose(r, { RA = { 40 + 34 * bite, -10 }, LA = { 28, 4 }, BF = 12, HU = -18 + 8 * bite })
      list[#list + 1] = r
    end
  end
  return list
end
local function cafEli(T, o)
  local es = workspace.SetCafeteria:GetAttribute("EliSeat")
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, 40, T); face(e, "Eli", (o and o.emo) or "worried2")
  return e
end
-- a bounce card: a soft light in front of a face that has a window behind it (Nate faces away from the windows)
local function fill(r, b)
  local f = P.EDFill; used[f] = true
  after(function() f.CFrame = r.Head.CFrame * CFrame.new(0, 0.3, -1.3); f.PointLight.Brightness = b or 1.1 end)
end
local function cafNate(T)
  local ns = workspace.SetCafeteria:GetAttribute("NateSeat")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, T + 0.6); fill(n)
  return n
end

-- s20 Lunch is fish sticks: the hall from the middle aisle, the line shuffling under TODAY: FISH STICKS, tables full
sh("s20", "cafeteria wide", "cafeteria", function(t, u, d, T)
  local ll = lunchLady(T); pose(ll, { RA = { 60 + 20 * math.sin(T * 3), 10 }, BF = 8, HU = -10 })
  local ln = line(T); local dn = diners(T)
  local e = actor("Eli"); put(e, FA.X - 15.2, 4, -13.4, FA.X - 15.2, -40); Act.play(e, "carry", T); face(e, "Eli", "worried2")
  return fix("s20", FA, { -1.5, 5.4, 3.5 }, { -11, 5.6, -18 }, { fov = 44, push = 0.1, pan = 1.0 }, u, d, T)
end)
-- s21 and the one on the left is always: four fish sticks slapped onto Eli's tray with tongs, over the counter
sh("s21", "served", "cafeteria", function(t, u, d, T)
  local ll = lunchLady(T); local ln = line(T)
  local slap = ease((u - 0.2) / 0.25) - ease((u - 0.5) / 0.2)   -- reach over the glass, slap, back
  pose(ll, { RA = { 70 + 30 * slap, 4 }, BF = 10 + 12 * slap, HU = -14 })
  local e = actor("Eli"); put(e, FA.X - 15.7, 4, -13.6, FA.X - 15.7, -40); Act.play(e, "carry", T); face(e, "Eli", "worried2")
  after(function()
    local tr = P.EDTrayHeld; used[tr] = true; tr:PivotTo(Act.handsCF(e, 0.15) * CFrame.Angles(0, math.pi, 0))
    local on = u > 0.42
    for _, f in tr:GetChildren() do if f.Name:match("FishStick") then f.Transparency = on and 0 or 1 end end
    local tg = P.EDTongs; used[tg] = true
    local hand = (ll["Right Arm"].CFrame * CFrame.new(0, -1.05, -0.1)).Position
    tg.CFrame = CFrame.lookAt(hand, hand + (tr:GetPivot().Position - hand).Unit) * CFrame.new(0, 0, -0.6)
  end)
  return fix("s21", FA, { -11.2, 5.2, -9.6 }, { -16.2, 4.4, -17.0 }, { fov = 38, push = 0.16 }, u, d, T)
end)
-- s22 burnt.: the insert at tray height, the black stick on the left, Eli's spork pokes it
sh("s22", "burnt", "cafeteria", function(t, u, d, T)
  local e = cafEli(T, { emo = "sad2" }); pose(e, { RA = { 62, -6 }, BF = 14, HU = -26 })
  local sp = workspace.SetCafeteria.Tables.EliTable.EliTray.Spork
  local h0 = sp:GetAttribute("Home") or sp.CFrame; sp:SetAttribute("Home", h0)
  local poke = 0.5 + 0.5 * math.sin(u * math.pi * 4)
  local tip = FA + V(-12.31, 3.42 + 0.05 * poke, 15.45)
  sp.CFrame = CFrame.lookAt(tip + V(-0.25, 0.32, -0.42), tip) * CFrame.new(0, 0, -0.3)
  return fix("s22", FA, { -10.7, 3.95, 16.9 }, { -12.4, 3.45, 15.55 }, { fov = 40, push = 0.14, hand = 0.2 }, u, d, T)
end)
-- s23 And my best friend Nate: Nate drops into the seat opposite with his tray, grinning; side two-shot from the aisle
sh("s23", "Nate sits", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); pose(e, { RA = { 30, -4 }, BF = 8, HU = -10 })
  local ns = workspace.SetCafeteria:GetAttribute("NateSeat")
  local n = actor("Nate"); put(n, ns.X, 4, ns.Z, ns.X, -40); Act.play(n, "sitDown", t, { seat = ns.Y, back = 0 })
  face(n, "Nate", "happy"); fill(n)
  return fix("s23", FA, { 5.5, 4.9, 16.5 }, { -13, 4.0, 16.5 }, { fov = 40, push = 0.12 }, u, d, T)
end)
-- s24 tells the same cow joke: Nate leans in, hands up, telling it; from Eli's side
sh("s24", "cow joke", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 78 + 10 * math.sin(T * 3), 26 }, LA = { 78 + 10 * math.sin(T * 3 + 1), 26 }, BF = 14, HU = 6, HT = 8 * math.sin(T * 1.5) })
  talk(n, "Nate", "happy", T)
  return fix("s24", FA, { -9.2, 4.6, 12.4 }, { -13, 4.3, 18.9 }, { fov = 36, push = 0.18 }, u, d, T)
end)
-- s25 and laughs before the punchline: over Eli's shoulder, Nate cracks up and slaps the table; Eli does not laugh
sh("s25", "Nate laughs", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local slap = math.abs(math.sin(u * math.pi * 3)) * ease((u - 0.3) / 0.1)
  pose(n, { RA = { 70 - 40 * slap, 10 }, LA = { 50, 20 }, BF = 18 + 6 * math.sin(T * 9), HU = 14 })
  talk(n, "Nate", "happy", T)
  return OSCam.ots("s25", { speaker = n, listener = e, side = -1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)

-- the question (s38-s46): Eli grabs Nate's sleeve; the lunch lady comes down the aisle and whispers to Eli
sh("s38", "grabs Nate", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local g = ease(u / 0.3); pose(e, { RA = { 30 + 62 * g, -6 }, BF = 8 + 16 * g, HU = -4 })
  pose(n, { RA = { 60, 8 }, LA = { 30, 4 }, BF = 10, HU = -8 + 12 * g }); face(n, "Nate", g > 0.5 and "worried2" or "happy")
  return fix("s38", FA, { 4.5, 5.0, 13.4 }, { -13, 4.0, 16.5 }, { fov = 40, push = 0.12 }, u, d, T)
end)
sh("s39", "why", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(e, { RA = { 92, -6 }, BF = 22, HU = 2 }); talk(e, "Eli", "worried", T); face(n, "Nate", "worried2")
  return OSCam.ots("s39", { speaker = e, listener = n, side = 1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)
sh("s40", "floor", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 30, 4 }, LA = { 30, 4 }, BF = 10, HU = -30 * ease(u / 0.4) }); face(n, "Nate", "worried2")
  return fix("s40", FA, { -9.2, 4.6, 12.4 }, { -13, 4.2, 18.9 }, { fov = 36, push = 0.14 }, u, d, T)
end)
sh("s41", "please", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 46, 14 + 6 * math.sin(T * 6) }, LA = { 46, 14 + 6 * math.sin(T * 6 + 2) }, BF = 12, HU = 10 }); talk(n, "Nate", "worried", T)
  return fix("s41", FA, { -9.6, 3.9, 13.0 }, { -13, 4.5, 18.9 }, { fov = 36, push = 0.16 }, u, d, T)
end)
sh("s42", "like yesterday", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  pose(n, { RA = { 40, 10 }, LA = { 40, 10 }, BF = 26, HU = 8 }); talk(n, "Nate", "worried", T)
  return OSCam.ots("s42", { speaker = n, listener = e, side = -1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)
local function ladyWalk(T)   -- down the aisle toward their table, wiping her hands
  local t0 = CUTS[IDX.s43]; local k = clamp((T - t0) / (CUTS[IDX.s44] - t0))
  local p = V(FA.X - 2.6, 0, 7.6):Lerp(V(FA.X - 4.2, 0, 10.6), k)
  local ll = actor("LunchLady"); put(ll, p.X, 4, p.Z, p.X - 1.6, p.Z + 3); clip(ll, "walk_in_place", T - t0)
  pose(ll, { RA = { 34, -24 + 6 * math.sin(T * 8) }, LA = { 34, -24 } }); face(ll, "LunchLady", "worried2")
  return ll
end
sh("s43", "lunch lady comes", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T); local ll = ladyWalk(T)
  for _, r in dn do pose(r, { RA = { 30, -6 }, LA = { 28, 4 }, BF = 18, HU = -30 }) end
  return fix("s43", FA, { -3.2, 3.8, 20.2 }, { -3.4, 4.2, 6 }, { fov = 42, push = 0.1 }, u, d, T)
end)
local function ladyBend(T, k01)
  local ll = actor("LunchLady"); put(ll, FA.X - 11.0, 4, 13.3, FA.X - 13, 14.1); clip(ll, "breathing_idle", T)
  pose(ll, { RA = { 24, -6 }, LA = { 30, -6 }, BF = 30 * (k01 or 1), HU = 10 * (k01 or 1) }); face(ll, "LunchLady", "worried2")
  return ll
end
sh("s44", "leans in", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local ll = ladyBend(T, ease(u / 0.5)); pose(n, { RA = { 30, 4 }, BF = -6, HU = -6 }); face(n, "Nate", "worried2")
  return fix("s44", FA, { -4.4, 4.8, 11.2 }, { -12, 4.3, 15.0 }, { fov = 40, push = 0.12 }, u, d, T)
end)
sh("s45", "eyes down sugar", "cafeteria", function(t, u, d, T)
  local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local ll = ladyBend(T, 1); local up = ease((u - 0.45) / 0.15) - ease((u - 0.7) / 0.15)
  pose(ll, { RA = { 24, -6 }, LA = { 30, -6 }, BF = 30, HU = 10 + 28 * up }); talk(ll, "LunchLady", "worried", T); fill(ll, 0.8)
  return fix("s45", FA, { -12.9, 4.6, 16.0 }, { -11.2, 4.4, 13.5 }, { fov = 36, push = 0.1, hand = 0.2 }, u, d, T)
end)
sh("s46", "what Mom says", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "shocked2" }); pose(e, { RA = { 20, -4 }, LA = { 20, -4 }, BF = 0, HU = 2 })
  local ll = ladyBend(T, 1 - ease(u / 0.6)); local n = cafNate(T)
  return fix("s46", FA, { -9.4, 4.8, 18.6 }, { -13, 4.5, 14.1 }, { fov = 38, push = 0.14 }, u, d, T)
end)

---------------------------------------------------------------- STREET again (SetSuburb, 32000): s26-s27
-- s26 the loop: the exact s3 framing, the same walkers in the same places (block() at s3's own time)
sh("s26", "loop", "street", function(t, u, d, T)
  local e, avoid = block(CUTS[3] + t); avoid[#avoid + 1] = e
  return OSCam.wide("s26", { center = V(O.X - 4, 0.5, 14), yaw = 180, dist = 29, lens = 3.4, fov = 40, aim = 3.35, push = 0.05, pan = 0.12, avoid = avoid }, u, d, T)
end)
-- s27 and only I knew: Eli stops, turns his head and watches the eyes-down walkers go by
sh("s27", "only I knew", "street", function(t, u, d, T)
  local x = -3.0
  local e = actor("Eli"); put(e, O.X + x, 4, 14.4, O.X + x + 20, 14.4); clip(e, "breathing_idle", T)
  pose(e, { HT = 50 * ease((u - 0.15) / 0.4), HU = 2 }); face(e, "Eli", "worried2")
  local ws = walkers(T + 6)
  return OSCam.push("s27", { sub = e, size = "full", yaw = 30, push = 0.14, avoid = ws }, u, d, T)
end)

table.sort(S, function(a, b) return a.t0 < b.t0 end)   -- sets are written in blocks, not in time order

---------------------------------------------------------------- driver (studio_rec.py: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do park(p) end
  local mug = workspace.SetClassUS.TeacherDesk:FindFirstChild("CoffeeMug"); if mug and mug:GetAttribute("Home") then mug:PivotTo(mug:GetAttribute("Home")) end   -- upright unless a shot tips it
  local sk = workspace.SetCafeteria.Tables.EliTable.EliTray.Spork; if sk:GetAttribute("Home") then sk.CFrame = sk:GetAttribute("Home") end
  local cf, vf, focus = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf, focus
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace.OSFG; OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  local lu = workspace:FindFirstChild("ED_Lineup"); if lu then lu.Parent = SS end
  if not loaded then
    local ids = {}; for _, v in FACES do ids[#ids + 1] = v end
    game:GetService("ContentProvider"):PreloadAsync(ids); task.wait(1); loaded = true
  end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  -- OSCam solves a shot on the pose it first sees: always its first frame (a resumed or --frames render too)
  if not s.warm then s.warm = true; if t > 0 then run(s, 0, 0, s.t0) end end
  local cf, vf = run(s, t, u, T)
  local sun = workspace:FindFirstChild("EDSun")   -- the skybox sun rides the lens: plain face, grin hidden until s83
  if sun then sun.Anchor.Position = cf.Position + SUNDIR * 300; sun.Anchor.SunGui.Grin.ImageTransparency = 1 end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.tag or s.mood)   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left): the cookbook's face gate (~47%)
function M.faces(i)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, r in A:GetChildren() do
    local h = used[r] and r:FindFirstChild("Head")
    if h then
      local p = cf:PointToObjectSpace(h.Position)
      if p.Z < 0 then
        local y, x = 0.5 - p.Y / -p.Z / (2 * tv), 0.5 + p.X / -p.Z / (2 * tv * 9 / 16)
        if x > 0 and x < 1 and y > 0 and y < 1 then o[#o + 1] = string.format("%s %.0f %.0f", r.Name, y * 100, x * 100) end
      end
    end
  end
  return table.concat(o, ", ")
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
