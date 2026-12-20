---------------------------------------------------------------- V1: shots s1-s8 (projects/eyes-down/shots.md v1, plan_yes 2026-12-19), 30 fps
-- Cuts = each row's first word in words.json (studio/cuts_from_words.py s1 s10): s1 0, s2 1.067, s3 2.592, s5 4.896,
-- s7 6.579, s8 7.888, end 10.05 (s10 "At school" starts there). Cameras: OSCam (library/camera/OSCam.lua), the cookbook
-- recipe per row. Everyone in frame moves; only Mom's quoted line moves a mouth (Eli's narration is inner voice).
local FPS = 30
local CUTS = { 0, 1.067, 2.592, 3.74, 4.896, 6.579, 7.888, 8.96, 10.05 }   -- s3b at "on", s8b at "the sun's" (zaiyh 2026-12-20: split s3/s8, median shot 1.6 -> 1.15 s)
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
local ED_V = 1
local function ensureProps()
  if P:GetAttribute("ED_V") == ED_V then return end
  for _, n in { "EDOrange", "EDSprinkler", "EDTuesday" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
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
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end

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
local function eyesDown(T)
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
  local e, m, nb = eyesDown(T)
  return OSCam.ots("s8", { speaker = m, listener = e, side = 1, fov = 50, back = 3.6, off = 3.0, push = 0.28, slide = 0.6, avoid = { nb } }, u, d, T)   -- push 0.28: measured near-static at 0.12 (v1e)
end)
-- s8b the sun's bright today: side-on two-shot from the lawn, so the chin tip reads (from behind Eli her arm hid her
-- face) and Eli turns to go
shot(8, "s8b chin tip", function(t, u, d, T)
  local e, m, nb = eyesDown(T)   -- 3/4 front of Mom from her left, s5's side: her face and the tipping finger both read
  return OSCam.push("s8b", { sub = m, size = "full", yaw = 50, lens = 4.8, aim = 4.45, push = 0.14, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end)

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
  Moods.apply("street")
  local lu = workspace:FindFirstChild("ED_Lineup"); if lu then lu.Parent = SS end
  if not loaded then
    local ids = {}; for _, v in FACES do ids[#ids + 1] = v end
    game:GetService("ContentProvider"):PreloadAsync(ids); task.wait(1); loaded = true
  end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  -- OSCam solves a shot on the pose it first sees: always its first frame (a resumed or --frames render too)
  if not s.warm then s.warm = true; if t > 0 then run(s, 0, 0, s.t0) end end
  local cf, vf = run(s, t, u, T)
  local sun = workspace:FindFirstChild("EDSun")   -- the skybox sun rides the lens: plain face, grin hidden until s83
  if sun then sun.Anchor.Position = cf.Position + SUNDIR * 300; sun.Anchor.SunGui.Grin.ImageTransparency = 1 end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.t0 >= CUTS[5] - 1e-6 and "porch" or "street")   -- set= picks the REC_SETGRADE entry (porch: softer, its wood grain measured detail 15-16 vs OS ~6)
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
