-- Raffle driver: the 33 shots on the real rigs. build_all.py puts OSCam, Moods, PL (player.lua), DATA (shots_data.json), IDS (faces)
-- in front of this file and writes RaffleShots.lua. Same calls as Memory Shop: count / cuts / frame(i) / tile / finish, ACTORS, PROPS.
-- Plain Lua 5.1 on purpose: test_driver.py plays every shot of the finished file on a pretend Roblox before Studio is free.
local SS = game:GetService("ServerStorage")
local V3, CF, ANG, rad, sin, cos = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos
local cam = workspace.CurrentCamera
local FPS, S, END = 30, DATA.shots, DATA.END
local FAR = CF(0, -950, 0)
local function rgb(a, b, c) return Color3.fromRGB(a, b, c) end
local function folder(n) local f = workspace:FindFirstChild(n); if not f then f = Instance.new("Folder"); f.Name = n; f.Parent = workspace end; return f end
local A, P = folder("RFActors"), folder("RFProps")
local function box(par, name, size, col, mat, shape) local q = Instance.new("Part"); q.Name = name; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; if shape then q.Shape = shape end; q.Size = size; q.Color = col; q.Material = mat or Enum.Material.SmoothPlastic; q.CFrame = FAR; q.Parent = par; return q end
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder

---------------------------------------------------------------- people
local function master(who, n)                                                               -- who wears what, by shot (cast.md)
  if who == "Boy" then return n >= 19 and "Boy_pj" or "Boy" end
  if who == "Mum" then return n >= 21 and "Mum_night" or "Mum" end
  if who == "Kid1" or who == "Kid2" then return n >= 28 and who .. "_pj" or who end
  if who:sub(1, 4) == "Town" then local i = (tonumber(who:sub(5)) - 1) % 3 + 1; return "Town" .. ("ABC"):sub(i, i) end
  return who
end
local FACEOF = { PikeHome = "Pike", Win1 = "Win", Win2 = "Win", Big = "Win", Boy_pj = "Boy", Mum_night = "Mum", Kid1_pj = "Kid1", Kid2_pj = "Kid2" }
local RIGS, used = {}, {}
local function actor(who, n, scale)
  local m = master(who, n); local key = who .. (m ~= who and "_" .. m or ""); local r = RIGS[key]
  if not r then
    local src = SS.RF_Cast:FindFirstChild(m); if not src then error("no cast master " .. m) end
    local old = A:FindFirstChild(key); if old then old:Destroy() end
    r = src:Clone(); r.Name = key; r:ScaleTo(scale); r.Parent = A; r:SetAttribute("Master", m)
    for _, p in ipairs(r:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true end end
    RIGS[key] = r
  end
  used[r] = true; return r
end
local LINKS = {}
local function solve(r)                                                                     -- anchored rig: walk the joints out from the root
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  local js = LINKS[r]
  if not js then js = {}; for _, j in ipairs(r:GetDescendants()) do
      if (j:IsA("JointInstance") or j:IsA("WeldConstraint")) and j.Part0 and j.Part1 then js[#js + 1] = { j, j:IsA("WeldConstraint") and j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame) or nil } end end; LINKS[r] = js end
  local done, changed = { [root] = true }, true
  while changed do changed = false
    for _, q in ipairs(js) do local j = q[1]; local a, b = j.Part0, j.Part1
      if (done[a] and not done[b]) or (done[b] and not done[a]) then local off = q[2] or (j.C0 * j.C1:Inverse())
        if done[a] then b.CFrame = a.CFrame * off; done[b] = true else a.CFrame = b.CFrame * off:Inverse(); done[a] = true end; changed = true end
    end
  end
end
local MISSING = {}
local function face(r, emo)
  local m = r:GetAttribute("Master"); local id = IDS[(FACEOF[m] or m) .. "_" .. emo]; local a = r:FindFirstChild("TownFace"); local h = a and a:FindFirstChild("Handle")
  if id and h then if h.TextureID ~= id then h.TextureID = id end else MISSING[(FACEOF[m] or m) .. "_" .. emo] = true end
end
local function show(r, name, on) for _, p in ipairs(r:GetChildren()) do if p.Name == name then p.Transparency = on and 0 or 1 end end end
local function preFaces()                                                                   -- every face loaded before the first frame (a fresh one renders blank)
  local f = workspace:FindFirstChild("RFFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "RFFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V3(1, 1, 1); f.Transparency = 1; f.CFrame = FAR
  local list = {}; for k, v in pairs(IDS) do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace; if #list > 0 then game:GetService("ContentProvider"):PreloadAsync(list); task.wait(1) end
end

---------------------------------------------------------------- props
local HELD, seen = {}, {}
local function label(m, id, w, h, str, ink)                                                 -- lettering on a thin clear plate; its +Z side is read
  local q = box(m, "Text_" .. id, V3(w, h, 0.02), rgb(255, 255, 255)); q.Transparency = 1; q.CastShadow = false
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 90; g.LightInfluence = 1; g.Parent = q
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = str; t.TextScaled = true; t.Font = Enum.Font.GothamBlack; t.TextColor3 = rgb(ink[1], ink[2], ink[3]); t.Parent = g
  return q
end
-- lettering on library props: { the part it moves with, place in the prop (plan axes), turn, width, height, words, ink }
local INK = { 30, 28, 34 }
local TEXT = {
  gate = { { "body", { -4.5, -0.87, 5 }, 0, 1.2, 0.8, "HILL HOUSE", { 30, 50, 40 } }, { "leaf", { 1.75, -0.32, 5.25 }, 0, 2.4, 0.7, "WINNERS ONLY", { 150, 30, 30 } } },
  board = { { "plate", { 0.05, -0.09, 5.35 }, 0, 2.8, 1.05, "SOLD", { 250, 246, 236 } }, { "plate", { 0.05, -0.09, 4.17 }, 0, 2.8, 0.62, "RIVER VIEW!", { 30, 60, 48 } },
    { "plate", { 0.05, 0.09, 5.35 }, 180, 2.8, 1.05, "SOLD", { 250, 246, 236 } }, { "plate", { 0.05, 0.09, 4.17 }, 180, 2.8, 0.62, "RIVER VIEW!", { 30, 60, 48 } } },
  numbers = { { "cards", { -0.96, -0.2, 4.35 }, 0, 1.6, 2.5, "4", INK }, { "cards", { 0.96, -0.2, 4.35 }, 0, 1.6, 2.5, "2", INK } },
}
local ORANGE = rgb(250, 130, 32)
local MAKE = {
  card = function(m) box(m, "body__card", V3(0.95, 0.68, 0.05), ORANGE).CFrame = CF(); label(m, "a", 0.86, 0.6, "42", { 40, 30, 26 }).CFrame = CF(0, 0, 0.04); label(m, "b", 0.86, 0.6, "42", { 40, 30, 26 }).CFrame = CF(0, 0, -0.04) * ANG(0, rad(180), 0) end,
  ball = function(m) box(m, "body__ball", V3(0.5, 0.5, 0.5), rgb(246, 244, 236), nil, BALL).CFrame = CF(0, -0.3, 0) end,
  box = function(m)
    box(m, "body__box", V3(2.4, 1.9, 1.9), rgb(176, 146, 108), Enum.Material.Cardboard).CFrame = CF(0, 0.95, 0); box(m, "body__tape", V3(2.42, 0.02, 0.3), rgb(206, 184, 146)).CFrame = CF(0, 1.905, 0)
    for i, y in ipairs({ 0, 180 }) do label(m, "k" .. i, 2.0, 0.5, "KITCHEN", { 60, 44, 36 }).CFrame = ANG(0, rad(y), 0) * CF(0, 1.0, 0.97) end end,
  floatdoor = function(m) box(m, "body__door", V3(3, 0.3, 6.4), rgb(104, 66, 60), Enum.Material.Wood).CFrame = CF(); for i, z in ipairs({ -1.6, 1.6 }) do box(m, "body__panel" .. i, V3(2.2, 0.04, 2.3), rgb(84, 52, 48), Enum.Material.Wood).CFrame = CF(0, 0.16, z) end; box(m, "body__knob", V3(0.26, 0.26, 0.26), rgb(196, 170, 96), Enum.Material.Metal, BALL).CFrame = CF(1.2, 0.26, 0) end,
  sandbags = function(m) for i = 0, 4 do local top = i > 2; local q = box(m, "body__bag" .. i, V3(1.6, 0.8, 1.2), rgb(166 - i * 3, 150 - i * 3, 118), Enum.Material.Fabric); q.CFrame = CF(-1.1 + i % 3 + (top and 0.5 or 0), 0.42 + (top and 0.76 or 0), 0) * ANG(0, rad(i * 7 - 12), rad(i * 2 - 4)) end end,
  mat = function(m) box(m, "body__mat", V3(2.6, 0.1, 1.5), rgb(120, 96, 84), Enum.Material.Fabric).CFrame = CF(); box(m, "body__stripe", V3(2.2, 0.02, 1.1), rgb(150, 128, 108), Enum.Material.Fabric).CFrame = CF(0, 0.05, 0) end,
  cuff = function(m) box(m, "body__sleeve", V3(0.98, 0.8, 1.7), rgb(44, 74, 58), Enum.Material.Fabric).CFrame = CF(); box(m, "body__band", V3(1.04, 0.86, 0.26), rgb(31, 54, 43), Enum.Material.Fabric).CFrame = CF(0, 0, 0.74) end,
  pole = function(m) box(m, "body__pole", V3(16, 0.14, 0.14), rgb(110, 90, 70), Enum.Material.Wood).CFrame = CF(6, 0, 0) end,
}
local function get(name)                                                                    -- the k-th prop of this name in the shot
  seen[name] = (seen[name] or 0) + 1; local id = name .. "_" .. seen[name]; local h = HELD[id]
  if not h then
    local m; if MAKE[name] then m = Instance.new("Model"); m.WorldPivot = CF(); MAKE[name](m) else
      local src = SS.RF_Props:FindFirstChild("raffle_" .. name); if not src then error("no prop raffle_" .. name) end
      m = src:Clone()
      for i, t in ipairs(TEXT[name] or {}) do local q = label(m, t[1] .. i, t[4], t[5], t[6], t[7]); q:SetAttribute("Group", t[1]); q.CFrame = CF(t[2][1], t[2][3], -t[2][2]) * ANG(0, rad(t[3]), 0) end
    end
    m.Name = id; h = { m = m, parts = {}, at = {}, axis = {} }
    for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true; p.CanQuery = false; h.parts[#h.parts + 1] = { p, p.CFrame, p:GetAttribute("Group") or p.Name:match("^(.-)__") or p.Name, p.Size } end end
    m.Parent = P; HELD[id] = h
  end
  h.on = true; return h
end
local FOLLOW = { sign = "leaf", thumbtip = "thumb" }
local function place(h, cf, turns, size)                                                    -- cf = the prop's place; turns = { part = degrees about its own pivot }
  local T = {}
  local function pivot(part, deg) local at, ax = h.m:GetAttribute(part .. "_at"), h.m:GetAttribute(part .. "_axis"); if not at then error(h.m.Name .. " has no pivot " .. part) end; return CF(at) * CFrame.fromAxisAngle(ax, rad(deg)) * CF(at * -1) end
  for part, deg in pairs(turns or {}) do T[part] = pivot(part, deg) end
  if T.near and T.far then T.far = T.near * T.far end
  local k = size or 1
  for _, q in ipairs(h.parts) do local t = T[q[3]] or T[FOLLOW[q[3]]]; local c = q[2]; if k ~= 1 then c = CF(c.Position * k) * (c - c.Position); q[1].Size = q[4] * k end; q[1].CFrame = t and cf * t * c or cf * c end
end

---------------------------------------------------------------- the world: water, rain, wind, smoke
local TOWN = workspace.RaffleTown
local LEVEL
local function water(level)                                                                 -- terrain water up to a height: -1 the river in its bed, 14 the gutters
  if LEVEL == level then return end; LEVEL = level
  local T = workspace.Terrain; local lo, hi = V3(-120, -12, -120), V3(180, 16, 172); local reg = Region3.new(lo, hi); local mats, occ = T:ReadVoxels(reg, 4); local s = mats.Size
  local AIR, WAT = Enum.Material.Air, Enum.Material.Water
  for x = 1, s.X do for y = 1, s.Y do local base = lo.Y + (y - 1) * 4; local o = math.max(0, math.min(1, (level - base) / 4))
    for z = 1, s.Z do local m = mats[x][y][z]; if m == AIR or m == WAT then if o > 0 then mats[x][y][z] = WAT; occ[x][y][z] = o else mats[x][y][z] = AIR; occ[x][y][z] = 0 end end end end end
  T:WriteVoxels(reg, 4, mats, occ)
end
local KIT = { 200, 0 }
local KW, KO, LAMP, KEYL, SPOT
local function lightPart(name, col, range, bright, class) local q = box(P, name, V3(0.1, 0.1, 0.1), col); q.Transparency = 1; q.CastShadow = false; local l = Instance.new(class or "PointLight"); l.Color = col; l.Range = range; l.Brightness = bright; l.Shadows = class ~= nil; l.Parent = q; return { q, l } end
local function world(s, u, T, mood, cf)
  local e = PL.ease(u); local kit = s.set == "kitchen"
  if kit then
    local d = s.table; TOWN.table:PivotTo(CF(-d[1], 0, d[2])); LAMP[1].CFrame = CF(-(KIT[1] - 2.9 + d[1]), 5.2, 1 + d[2]); LAMP[2].Enabled = true
    if s.water then KW.CFrame = CF(-KIT[1], s.water[1] + (s.water[2] - s.water[1]) * e - 1 + 0.03 * sin(T * 3.1), 4) * ANG(rad(0.25 * sin(T * 2.3)), 0, rad(0.3 * sin(T * 1.9))) end
    KO.CFrame = CF(-KIT[1], s.outside[1] + (s.outside[2] - s.outside[1]) * e - 1 + 0.06 * sin(T * 2.2), -45)
  end
  if mood.Rain then for i = 1, mood.Rain do local h1, h2, h3 = (i * 0.618034) % 1, (i * 0.754878) % 1, (i * 0.569840) % 1; local fall = (h3 + T * 1.9) % 1
      local p = kit and V3(-KIT[1] + (h1 - 0.5) * 26, 13 - 13 * fall, -13.5 - h2 * 12) or cf.Position + V3((h1 - 0.5) * 34, 11 - 24 * fall, 0) + V3(cf.LookVector.X, 0, cf.LookVector.Z) * (5 + h2 * 30) + V3(0, 0, (h2 * 7 % 1 - 0.5) * 10)
      local q = P.Rain:FindFirstChild("r" .. i); if q then q.CFrame = CF(p) * ANG(0, 0, rad(6)) end end end
end
local SWAY = { Flag = 16, Washing = 12, LawnWashing = 14, RoofWashing = 14, ShopSign = 5 }
local swing, puffs
local function wind(T)
  if not swing then swing, puffs = {}, {}
    for _, p in ipairs(TOWN:GetDescendants()) do if p:IsA("BasePart") then if SWAY[p.Name] then swing[#swing + 1] = { p, p.CFrame, SWAY[p.Name], #swing * 0.37 } elseif p.Name == "BigChimneyCap" then puffs[#puffs + 1] = p.CFrame.Position end end end
  end
  for _, q in ipairs(swing) do local h = q[1].Size.Y / 2; q[1].CFrame = q[2] * CF(0, h, 0) * ANG(rad(q[3] * (0.35 + sin(T * 3.4 + q[4]))), 0, rad(q[3] * 0.2 * sin(T * 2.7 + q[4] * 2))) * CF(0, -h, 0) end
  for c, p in ipairs(puffs) do for i = 1, 5 do local u = (T * 0.35 + i / 5 + c * 0.13) % 1; local q = P.Smoke["p" .. c .. "_" .. i]; local s = 0.8 + 2.6 * u; q.Size = V3(s, s, s); q.Transparency = 0.45 + 0.55 * u; q.CFrame = CF(p + V3(-3.4 * u * u + 0.3 * sin(T * 2 + i), 0.6 + 6.5 * u, 0.4 * sin(T + i * 2))) end end
end
local HILLSETS = { street = true, hill = true, square = true, stage = true, bunting = true }
local function setup()
  P:ClearAllChildren(); A:ClearAllChildren(); RIGS, LINKS, HELD, LEVEL, swing = {}, {}, {}, nil, nil
  KW = box(P, "KitchenWater", V3(20, 2, 24), rgb(58, 84, 100), Enum.Material.Glass); KW.Transparency = 0.25; KW.Reflectance = 0.08
  KO = box(P, "OutsideWater", V3(120, 2, 73), rgb(44, 62, 78), Enum.Material.Glass); KO.Transparency = 0.05; KO.Reflectance = 0.1
  LAMP = lightPart("LampLight", rgb(255, 200, 128), 26, 1.9); KEYL = lightPart("FaceKey", rgb(255, 238, 214), 16, 0.8); SPOT = {}
  for i = 1, 3 do SPOT[i] = lightPart("Torch" .. i, rgb(255, 244, 214), 40, 3.2, "SpotLight"); SPOT[i][2].Angle = 34; SPOT[i][2].Face = Enum.NormalId.Front; local b = box(P, "Beam" .. i, V3(9, 0.35, 0.35), rgb(255, 244, 206), Enum.Material.Neon, CYL); b.Transparency = 0.86; b.CastShadow = false; SPOT[i][3] = b end
  local r = Instance.new("Folder"); r.Name = "Rain"; r.Parent = P; for i = 1, 150 do local q = box(r, "r" .. i, V3(0.035, 1.5, 0.035), rgb(206, 216, 228)); q.Transparency = 0.55; q.CastShadow = false end
  local m = Instance.new("Folder"); m.Name = "Smoke"; m.Parent = P; for c = 1, 3 do for i = 1, 5 do box(m, "p" .. c .. "_" .. i, V3(1, 1, 1), rgb(226, 228, 232), nil, BALL).CastShadow = false end end
  preFaces()
end
local HOLD = SS:FindFirstChild("RF_Hold"); if not HOLD then HOLD = Instance.new("Folder"); HOLD.Name = "RF_Hold"; HOLD.Parent = SS end
local function group(n, on) local g = TOWN:FindFirstChild(n) or HOLD:FindFirstChild(n); if not g then error("no set group " .. n) end; local to = on and TOWN or HOLD; if g.Parent ~= to then g.Parent = to end end

---------------------------------------------------------------- the calls the recorder and the checks use
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
function M.cuts() local o = {}; for i, s in ipairs(S) do o[#o + 1] = "s" .. s.n .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4)) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
local function shotAt(T) local k = 1; for j, s in ipairs(S) do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded, lastSet = false, nil
local FACELIT = { square = 0.7, hill = 0, street = 0.6, kitchen = 0.5, roofnight = 0.7, roof = 0.6, ["flooded hill"] = 0.3 }
function M.frame(i)
  if not loaded then for _, g in ipairs(HOLD:GetChildren()) do g.Parent = TOWN end; setup(); loaded = true end
  local T = i / FPS; local k = shotAt(T); local s = S[k]; local t = T - s.t0; local d = (S[k + 1] and S[k + 1].t0 or END) - s.t0; local u = math.min(1, t / d)
  local mood = Moods.apply(s.set); local kit = s.set == "kitchen"
  if lastSet ~= k then lastSet = k
    for g in pairs(HILLSETS) do group(g, not kit) end; for _, g in ipairs({ "kitchen", "table", "kitchenout" }) do group(g, kit) end
    group("older", s.older == true); group("rooflife", s.life == true); if not kit then water(s.flood and 14 or -1) end
  end
  for _, q in ipairs(P.Rain:GetChildren()) do q.CFrame = FAR end
  KW.CFrame, KO.CFrame = FAR, FAR; LAMP[2].Enabled = false; for _, q in ipairs(SPOT) do q[1].CFrame = FAR; q[2].Enabled = false; q[3].CFrame = FAR end
  for _, h in pairs(HELD) do h.was = h.on; h.on = false end; seen = {}; used = {}
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  local mv = PL.camera(s.cam); local cf = OSCam.at(mv, u); local lens = { -cf.Position.X, cf.Position.Z, cf.Position.Y }
  if not kit then wind(T) end; world(s, u, T, mood, cf)
  local rigs = {}
  for _, a in ipairs(s.actors) do
    local r = actor(a.who, s.n, a.scale); rigs[a.who] = { r, a.scale }; PL.pose(r, PL.channels(a, u, t, DATA.GAIT), a.scale); solve(r)
    face(r, PL.val(a.pose.face, u, u, "calm")); show(r, "Blanket", a.pose.blanket == true)
  end
  local function hand(who, side) local q = rigs[who]; return PL.hand(q[1][side == "R" and "Right Arm" or "Left Arm"].CFrame, q[2]) end
  local function torso(who) return PL.plan(rigs[who][1].Torso.CFrame):VectorToWorldSpace(V3(0, 1, 0)) end
  local torch = 0
  for _, q in ipairs(s.props) do
    local w = PL.prop(q, u, t, lens, hand, torso, DATA.HAND); local c = PL.world(w.M)
    if q.name == "kettle" then place(get("pole"), c); place(get("stove"), c * CF(0, -2.2, 0), nil, 0.7) else place(get(q.name), c, w.turns) end
    if w.card and q.card then place(get("card"), PL.world(w.card), nil, w.size) end
    if q.cuff then place(get("cuff"), c * CF(0.05, 0, -1.5) * ANG(0, rad(180), 0)) end
    if q.beam then torch = torch + 1; local L = SPOT[torch]; local tip = c * CF(0, 0, 1.1); L[1].CFrame = tip * ANG(0, rad(180), 0); L[2].Enabled = true; L[3].CFrame = c * CF(0, 0, 5.5) * ANG(0, rad(90), 0) end
  end
  for _, h in pairs(HELD) do if h.was and not h.on then for _, q in ipairs(h.parts) do q[1].CFrame = FAR end end end
  for _, r in pairs(RIGS) do if not used[r] then r:PivotTo(FAR) end end
  KEYL[1].CFrame = CF((cf * CF(-2.4, 2.6, -0.5)).Position); KEYL[2].Brightness = 0.8 * FACELIT[s.set]
  cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf * ANG(0, 0, rad(90)); cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(mv.fov) / 2) * 9 / 16)); M.view = { cf = cf, vfov = mv.fov }
  return string.format("%d s%d set=%s", i, s.n, s.set)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * ANG(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.missing() local o = {}; for k in pairs(MISSING) do o[#o + 1] = k end; table.sort(o); return table.concat(o, " ") end     -- faces not uploaded yet
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed; for _, q in ipairs(swing or {}) do q[1].CFrame = q[2] end; for _, g in ipairs(HOLD:GetChildren()) do g.Parent = TOWN end
  local tb = TOWN:FindFirstChild("table"); if tb then tb:PivotTo(CF()) end; water(-1); P:ClearAllChildren(); A:ClearAllChildren(); loaded, lastSet = false, nil
end
return M
