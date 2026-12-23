---------------------------------------------------------------- Scene 2: the school corridor, shots s4-s11 (projects/one-more-second/shots.md, plan_yes 2026-12-22), 30 fps
-- Video time 3.769-15.57 s (frame 0 here = video frame 113). Cuts = each row's first word in words.json:
-- s4 3.769 "Three", s5 5.42 "in", s6 7.12 "Three", s7 9.36 "The", s8 10.22 "My", s9 11.64 "I", s10 12.61 "The", s11 14.05 "and", s12 15.57.
-- Set-local coordinates (x, z), origin 49000: corridor along Z (-48 south, lost-and-found; +48 north, stairs), lockers on
-- the west wall (-X), windows east (+X), Room 12 door in the west wall at z 32.85-37.15, opening INTO the classroom.
-- NOT approved yet: zaiyh has not seen V1 (v1_yes empty) and none of this is recorded; built ahead as stills only.
local FPS = 30
local CUTS = { 3.769, 5.42, 7.12, 9.36, 10.22, 11.64, 12.61, 14.05, 15.57 }
local T0, END = CUTS[1], CUTS[#CUTS]
local O = V(49000, 0, 0)
local SET = workspace.SetSchoolOMS
local P = workspace:FindFirstChild("ShotProps2") or Instance.new("Folder"); P.Name = "ShotProps2"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function W(x, y, z) return O + V(x, y, z) end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}
local function after(f) AFTER[#AFTER + 1] = f end
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end
local function stand(who, x, z, fx, fz, cl, t, opt, key)   -- an actor on the floor at (x, z) facing (fx, fz)
  local r = actor(who, key); put(r, O.X + x, 3, z, O.X + fx, fz, opt); clip(r, cl or "breathing_idle", t or 0); return r
end
local function home(i)   -- a set piece's resting place, taken the first time it is touched
  local c = i:GetAttribute("Home0"); if not c then c = i:IsA("Model") and i:GetPivot() or i.CFrame; i:SetAttribute("Home0", c) end; return c
end
local function move(i, cf) if i:IsA("Model") then i:PivotTo(cf) else i.CFrame = cf end end

---------------------------------------------------------------- props (ShotProps2). Bump S2_V when they change.
local S2_V = 4
local DEV_S = 0.65
local function relStore(model)
  local pv = model:GetPivot()
  for _, c in model:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
end
local function ensureProps()
  if P:GetAttribute("S2_V") == S2_V then return end
  P:ClearAllChildren()
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S); relStore(dev); dev.Parent = P
  local btn = dev:FindFirstChild("button"); local bp = btn and btn:FindFirstChildWhichIsA("BasePart", true)
  local host = Instance.new("Part"); host.Name = "FX"; host.Size = V(0.2, 0.2, 0.2); host.Transparency = 1; host.Anchored = true; host.CanCollide = false; host.CanQuery = false; host.Parent = P
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(235, 242, 255); pl.Brightness = 0; pl.Range = 8; pl.Shadows = false; pl.Parent = host
  -- the press: one frame of white spikes, then a thin pale ring that grows (zaiyh's own press flash, shots.md s9)
  local bb = Instance.new("BillboardGui"); bb.Name = "Ring"; bb.Size = UDim2.fromScale(1, 1); bb.LightInfluence = 0; bb.Brightness = 2; bb.AlwaysOnTop = false; bb.Parent = host
  local f = Instance.new("Frame"); f.Name = "Circle"; f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(0.5, 0.5); f.Size = UDim2.fromScale(0.92, 0.92); f.BackgroundTransparency = 1; f.Parent = bb
  local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0.5, 0); c.Parent = f
  local st = Instance.new("UIStroke"); st.Name = "Stroke"; st.Color = Color3.fromRGB(236, 244, 255); st.Thickness = 3; st.Parent = f
  local sp = Instance.new("BillboardGui"); sp.Name = "Spikes"; sp.Size = UDim2.fromScale(1.5, 1.5); sp.LightInfluence = 0; sp.Brightness = 3; sp.Parent = host
  local im = Instance.new("ImageLabel"); im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.Image = "rbxasset://textures/particles/sparkles_main.dds"; im.ImageColor3 = Color3.fromRGB(255, 255, 255); im.Parent = sp
  -- loose sheets: the paper girl's eight, and two that Eli's run carries up to Room 12
  for k = 1, 10 do
    local s = Instance.new("Part"); s.Name = "Sheet" .. k; s.Size = V(0.9, 0.03, 1.2); s.Color = ({ Color3.fromRGB(250, 246, 232), Color3.fromRGB(236, 240, 250), Color3.fromRGB(250, 240, 214) })[k % 3 + 1]
    s.Material = Enum.Material.SmoothPlastic; s.Anchored = true; s.CanCollide = false; s.CanQuery = false; s.CastShadow = false; s.Parent = P
  end
  local ball = Instance.new("Part"); ball.Name = "Ball"; ball.Shape = Enum.PartType.Ball; ball.Size = V(1, 1, 1); ball.Color = Color3.fromRGB(226, 110, 50); ball.Material = Enum.Material.SmoothPlastic
  ball.Anchored = true; ball.CanCollide = false; ball.CanQuery = false; ball.Parent = P
  -- a second wall bell by Room 12 (the set's own hangs at z 12, 23 studs from the door: s10 needs "the bell over his head")
  local wb = SET.Dressing.WallBell:Clone(); wb.Name = "Bell2"; wb:PivotTo(wb:GetPivot() + V(0, -0.8, 15.5)); wb.Parent = P
  wb:SetAttribute("Keep", true); wb.Hammer:SetAttribute("Home0", wb.Hammer:GetPivot())
  P:SetAttribute("S2_V", S2_V)
end
-- the device in a fist: its up along the arm's front, its face back toward his eyes; sq = plunger, spin = rings (degrees), flip = turned over
local function devIn(armPart, s, sq, spin, flip, tilt)
  local dev = P.Device; used[dev] = true
  local cf = armPart.CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
  if flip and flip ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(0, rad(180) * flip, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  if tilt and tilt ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(rad(tilt), 0, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  dev:PivotTo(cf)
  for _, c in dev:GetChildren() do
    local rel = c:GetAttribute("Rel")
    if rel then
      if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * (sq or 0)))
      elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(spin or 0) * (c.Name == "ring2" and -1 or 1)))
      else c:PivotTo(cf * rel) end
    end
  end
  return cf
end
local function devAt(cf)
  local dev = P.Device; used[dev] = true; dev:PivotTo(cf)
  for _, c in dev:GetChildren() do local rel = c:GetAttribute("Rel"); if rel then c:PivotTo(cf * rel) end end
end
-- press light: a = 0..1 pulse strength, ring = 0..1 growth
local function pressFX(pos, a, ring, spikes)
  local h = P.FX; used[h] = true; h.CFrame = CFrame.new(pos)
  h.Pulse.Brightness = 6 * a; h.Pulse.Range = 6 + 8 * a
  h.Ring.Enabled = ring > 0 and ring < 1; h.Ring.Size = UDim2.fromScale(0.6 + 5.4 * ring, 0.6 + 5.4 * ring); h.Ring.Circle.Stroke.Transparency = 0.15 + 0.85 * ring
  h.Spikes.Enabled = spikes == true
end

---------------------------------------------------------------- the corridor's own life (C1 tube, C2 dust, C3 clock; w = the world's clock, which runs BACKWARD in the rewind)
local DUST, TUBES
local function world(w)
  if not DUST then
    DUST, TUBES = {}, {}
    for _, d in SET:GetDescendants() do
      if d.Name == "Mote" and d:GetAttribute("Home") then DUST[#DUST + 1] = d
      elseif d.Name == "TubeLight" and d:GetAttribute("Flicker") then TUBES[#TUBES + 1] = d end
    end
  end
  for i, d in DUST do local h = d:GetAttribute("Home"); d.Position = h + V(math.sin(w * 0.8 + i) * 0.5, math.sin(w * 0.5 + i * 1.7) * 0.4, math.cos(w * 0.6 + i * 2.1) * 0.5) end
  for i, t in TUBES do local on = math.noise(w * 9, i) > -0.25; t.Transparency = on and 0 or 0.5; local s = t:FindFirstChildOfClass("SurfaceLight"); if s then s.Brightness = on and 0.7 or 0.15 end end
  local ck = SET.Dressing.Clock.SecondHand
  ck:PivotTo(home(ck) * CFrame.Angles(-rad(6) * math.floor(w), 0, 0))
end
-- the bell: ringing from wb (seconds since the first strike); in the rewind the hammer lifts OFF the gong
local function bells(wb)
  for _, b in { SET.Dressing.WallBell, P.Bell2 } do
    used[b] = true
    local hm = b.Hammer; local ring = wb > 0 and wb < 3.4
    local a = ring and math.abs(math.sin(wb * math.pi / 0.11)) or 0
    hm:PivotTo(home(hm) * CFrame.Angles(rad(-22) * (1 - a), 0, 0))
  end
end
-- Room 12 door: a = degrees open into the classroom; shake = the slam
local function door(a, shake)
  local d = SET.Room12Door
  d:PivotTo(home(d) * CFrame.Angles(0, -rad(a) + rad(shake or 0), 0))
  return d:GetPivot()
end
local function mopAt(headPos, yaw)   -- the set's mop, its head on the floor at headPos, handle leaning back along -Z turned by yaw
  local mop = SET.Dressing.Mop; local h0 = CFrame.new(W(0.6, 0, 19)); local rel = h0:ToObjectSpace(home(mop))
  mop:PivotTo(CFrame.new(headPos) * CFrame.Angles(0, yaw, 0) * rel)
end
local function harlan(a, T, mode)   -- at the leaf's free edge, right hand out to it; mode "tie" = straightens his tie and turns away
  local h = actor("Harlan"); local k = clamp(a / 80)
  local ar = rad(a); local x, z = -8.3 - math.sin(ar) * 5.0 - 1.9 * (1 - 0.6 * k), 32.85 + math.cos(ar) * 5.0
  local e = home(SET.Room12Door) * CFrame.Angles(0, -rad(a), 0) * CFrame.new(0, 3.9, 3.7)
  local turn = mode == "tie" and ease((T - (CUTS[5] + 1.1)) / 0.3) or 0
  local fx, fz = lerp(e.X - O.X, x - 6, turn), lerp(e.Z, z + 2, turn)
  put(h, O.X + x, 3, z, O.X + fx, fz); clip(h, "breathing_idle", T)
  if turn > 0 then pose(h, { RA = { 62, 34 }, LA = { 58, -34 }, HU = -8 }) else pose(h, { RA = { 74, 6 }, HT = k > 0.2 and 40 or 0, BF = 6 }) end
  return h
end

---------------------------------------------------------------- the crowd on the bell (wb = seconds since the first strike; it also plays backward)
local SHEET0 = {}   -- where each sheet lies once dropped
local GX = -0.4
for k = 1, 8 do SHEET0[k] = V(GX + math.sin(k * 2.4) * 1.5, 0.03, 13.5 + math.cos(k * 1.7) * 1.4 + 1) end
local function sheets(wb)   -- the paper girl's eight sheets: in her arms, flung at wb 0.3, on the floor by 0.9
  for k = 1, 8 do
    local s = P["Sheet" .. k]; used[s] = true
    local u = clamp((wb - 0.3 - k * 0.03) / 0.55); local a = W(GX, 3.1, 13.2); local b = O + SHEET0[k]
    local p = a:Lerp(b, u) + V(0, math.sin(u * math.pi) * (0.9 + k * 0.12), 0)
    s.CFrame = CFrame.new(p) * CFrame.Angles(u * (1 - u) * 4 * math.sin(k), k * 0.8 + u * 3, u * (1 - u) * 4 * math.cos(k * 1.3)) * CFrame.Angles(wb < 0.3 and rad(80) or 0, 0, 0)
  end
end
local function crowd(wb, T, near)
  bells(wb)
  sheets(wb)
  -- the paper girl: walking north with a stack, jumps at the bell, then on her knees scooping
  local g = actor("P4")
  if wb < 0.3 then put(g, O.X + GX, 3, 13.2 - 5 * (0.3 - wb), O.X + GX, 40); gait(g, "walk", wb, { RA = { 70, -20 }, LA = { 70, -20 } })
  else local k = ease((wb - 0.5) / 0.5); put(g, O.X + GX, 3, 13.2, O.X + GX + 0.4, 40); clip(g, "breathing_idle", wb)
    pose(g, { BF = 50 * k, RL = 80 * k, LL = 20 * k, DY = -1.5 * k, RA = { 50 + 30 * math.sin(wb * 7), 10 }, LA = { 40 - 20 * math.sin(wb * 7), 10 }, HU = -10 * k }) end
  -- two kids break into a run for the stairs (11 studs/s): they pass Room 12 at wb 1.7 and 1.95
  for i, who in { "P1", "P3" } do
    local r = actor(who); local x = 5.2; local z0 = ({ 19.4, 16.2 })[i]
    local z = z0 + 11 * math.max(0, wb - 0.26) - 5 * math.max(0, 0.26 - wb)
    if z < 42 then put(r, O.X + x, 3, z, O.X + x, 60); gait(r, wb > 0.26 and "run" or "walk", wb, { ph = i * 0.37 }) end
  end
  -- the janitor: 1.2 s mop swing, lifted clear while Eli passes
  local j = actor("Janitor"); put(j, O.X + 0.6, 3, 21.5, O.X + 0.2, -10); clip(j, "breathing_idle", wb)
  local sw = math.sin(wb * math.pi * 2 / 1.2); local up = ease((wb - 0.3) / 0.25) * (1 - ease((wb - 1.2) / 0.3))
  pose(j, { BF = 14 - 8 * up, BT = 12 * sw, RA = { 50 + 30 * up, 10 }, LA = { 62 + 30 * up, -24 } })
  mopAt(W(0.6 + sw * 1.2, 1.6 * up, 18.4), math.pi)
  return g
end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end

---------------------------------------------------------------- the lost-and-found: Eli at the bin (s4-s6)
local BIN = V(0.6, 0, -43.8)
local EB = V(0.6, 0, -40.9)        -- Eli at the bin's north side, digging south
local EL = V(0.9, 0, -40.4)        -- stepped back with his find, turned to the window light
local LB = SET.LostBin
local function binThings(T)   -- the mitten he throws out (s4 0.35), the phone brick that drops back (s5 0.49)
  local t4, t5 = T - CUTS[1], T - CUTS[2]
  local mit, th = LB.Mitten, LB.MittenThumb; local m0 = home(mit); local off = m0:ToObjectSpace(home(th))
  local u = clamp((t4 - 0.35) / 0.5)
  local a = W(0.5, 3.2, -42.6); local b = W(-1.6, 0.25, -37.4)
  local cf = t4 < 0.35 and m0 or (CFrame.new(a:Lerp(b, u) + V(0, math.sin(u * math.pi) * 2.6, 0)) * CFrame.Angles(u * 7, u * 3, 0.4))
  if t4 >= 0.85 then cf = CFrame.new(b) * CFrame.Angles(0, 0.8, 0) end
  mit.CFrame = cf; th.CFrame = cf * off
  local pb = LB.PhoneBrick; local p0 = home(pb)
  local hang = W(1.0, 3.5, -41.9)
  if t5 < 0 and t4 < 1.0 then pb.CFrame = p0
  elseif t5 < 0.49 then pb.CFrame = CFrame.new(hang) * CFrame.Angles(0.3, 0.5, 0)   -- caught in the cables until the knot lets go
  else local k = clamp((t5 - 0.49) / 0.28); pb.CFrame = CFrame.new(hang:Lerp(p0.Position, k * k)) * (p0 - p0.Position) * CFrame.Angles(k * 2, 0, 0) end
end
local function cablesAt(cf, spread)   -- the tangle: ten cable pieces about a point, pulled out long when spread
  local ct = LB.CableTangle; used[ct] = true
  for i, c in ct:GetChildren() do
    if c:IsA("BasePart") then
      local h0 = c:GetAttribute("Sz0"); if not h0 then h0 = c.Size; c:SetAttribute("Sz0", h0); home(c) end
      c.CFrame = cf * CFrame.new(math.sin(i * 1.7) * 0.25 * (1 - spread), -0.25 - (i % 4) * 0.22 * (1 - spread), math.cos(i * 2.3) * 0.2) * CFrame.Angles(i * 0.4 * (1 - spread), i * 1.1 * (1 - spread), rad(70) * (1 - spread) + i * 0.3 * (1 - spread))
      c.Size = V(h0.X * (1 + 1.4 * spread), h0.Y, h0.Z)
    end
  end
end
local function cablesHome() for _, c in LB.CableTangle:GetChildren() do if c:IsA("BasePart") and c:GetAttribute("Home0") then c.CFrame = c:GetAttribute("Home0"); c.Size = c:GetAttribute("Sz0") end end end

-- passers-by down the corridor behind him (everyone has a job; none idle)
local function passers(T, set)
  local t = T - T0
  if set == 4 then
local j = actor("Janitor"); local z = -40 + 1.6 * t; put(j, O.X + 5.6, 3, z, O.X + 5.6, 40); gait(j, "walk", t, { rate = 0.55, k = 0.7, RA = { 50, 10 }, LA = { 62, -24 } })
    local sw = math.sin(t * math.pi * 2 / 1.2)
    mopAt(W(5.6 + sw * 0.8, 0, z + 2.6), 0)
    local a = stand("P1", 2.1, -37.4 + 5 * t, 2.1, 60, "breathing_idle", 0); gait(a, "walk", t, { rate = 1.0, RA = { 50, -10 } }); pose(a, { HT = -30 }, true)     -- a pair trading cards, walking
    local b = stand("P3", 4.3, -37.8 + 5 * t, 4.3, 60, "breathing_idle", 0); gait(b, "walk", t, { rate = 1.0, ph = 0.4, LA = { 50, -10 } }); pose(b, { HT = 30 }, true)
    local c = stand("Clerk", 0, -51.5, 0, 0, "breathing_idle", t); pose(c, { RA = { 40 + 30 * math.abs(math.sin(t * 5)), 0 } })   -- stamping slips
  end
end

-- s4 "Three weeks earlier, I found a button" WIDE, recipe 1 (fov 40, push 5%): down the corridor to the lost-and-found
shot(1, "s4 the bin", function(t, u, d, T)
  world(T); passers(T, 4); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  local up = ease((t - 0.98) / 0.22)                                   -- 1.12 'found': he comes up
  local haul = math.sin(clamp((t - 0.7) / 0.3) * math.pi)               -- 0.7 hauls on something stuck
  local turn = ease((t - 1.1) / 0.3)
  put(e, O.X + EB.X, 3, EB.Z - 0.25 * haul * 0 + 0.5 * up, O.X + EB.X + 6 * turn, EB.Z - 6 + 5 * turn); clip(e, "breathing_idle", T)
  local dig = math.sin(t * 9)
  pose(e, { BF = lerp(72, 6, up) - 14 * haul, HU = lerp(-20, 12, up), RA = { lerp(30 + 14 * dig, 132, up), 8 }, LA = { lerp(34 - 14 * dig, 18, up), 8 } })
  face(e, "Eli", up > 0.5 and "awe" or "worry")
  after(function()
    if up <= 0 then cablesHome(); devAt(CFrame.new(SET:GetAttribute("DeviceInBin")) * CFrame.Angles(rad(80), 0.4, 0)) return end
    local hand = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0))
    cablesAt(CFrame.new(hand.Position), 0)
    local sw = math.sin((t - 1.1) * 9) * 0.5 * math.exp(-(t - 1.1) * 2.2)           -- 1.42 'button': it swings out under the cables
    devAt(CFrame.new(hand.Position) * CFrame.Angles(0, rad(-60), sw) * CFrame.new(0, -1.5, 0) * CFrame.Angles(0, rad(40), 0))
    local glint = math.exp(-((t - 1.46) / 0.07) ^ 2)                               -- and flashes in the sun
    pressFX(P.Device:GetPivot().Position, 0.25 * glint, 0, false)
  end)
  local p0 = W(-3.9, 3.6, -26.5); local l0 = W(0.7, 3.9, -42)
  local p1 = p0 + (l0 - p0) * 0.05
  return shotCam(p0, p1, l0, l0, u, T), 40
end)

-- s5 "in the school lost-and-found." FULL, recipe 2 (fov 38, push 12%): from beside the counter, the bin's rim in front
shot(2, "s5 untangles", function(t, u, d, T)
  world(T); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X + EL.X, 3, EL.Z, O.X + 7, -42.6); clip(e, "breathing_idle", T)
  local bite = math.sin(clamp((t - 0.16) / 0.26) * math.pi)            -- 0.26 bites one end free
  local yank = ease((t - 0.42) / 0.1)                                  -- 0.49 the knot lets go
  local palm = ease((t - 0.7) / 0.12)                                  -- 0.8 the device lands in his palm
  local blow = math.sin(clamp((t - 0.95) / 0.3) * math.pi)             -- 1.0 blows the dust off
  local lift = ease((t - 1.28) / 0.36)                                 -- 1.3-1.7 lifts it to the window light
  pose(e, { BF = 8 + 10 * bite + 6 * blow - 6 * lift, HU = -14 * bite - 6 * blow + 10 * lift, HT = -24 * lift,
    RA = { lerp(86, 40, palm) + 20 * yank * (1 - palm), lerp(-12, 26, yank) }, LA = { lerp(80, 70, palm) + 16 * lift, lerp(-10, -30, palm) + 50 * lift } })
  face(e, "Eli", t < 0.5 and "strain" or "awe")
  local g = stand("P6", -3.4, -31 - 4 * t, 0.2, -43, "breathing_idle", 0); gait(g, "walk", t, { RA = { 60, 0 } })                 -- a girl bringing an umbrella to the bin
  local j = stand("Janitor", 5.6, -37.4 + 1.0 * t, 5.6, 40, "breathing_idle", 0); gait(j, "walk", t, { rate = 0.5, k = 0.6, RA = { 50, 10 }, LA = { 62, -24 } }); mopAt(W(5.6, 0, -34.8 + 1.0 * t), 0)
  local c = stand("Clerk", 0.6, -51.3, 0.6, 0, "breathing_idle", t); pose(c, { RA = { 70 * ease((t - 0.9) / 0.4), 20 } })   -- slides the window shut
  after(function()
    local rh = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position; local lh = (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position
    if palm < 1 then cablesAt(CFrame.lookAt(rh:Lerp(lh, 0.5 * (1 - yank)), lh) * CFrame.Angles(0, rad(90), 0), (1 - yank) * 0.9)
    else local fall = clamp((t - 0.82) / 0.3); cablesAt(CFrame.new(rh + V(0, -3.2 * fall * fall, 0)) , 0) end
    if palm <= 0 then devAt(CFrame.new(rh:Lerp(lh, 0.5) + V(0, -0.9, 0)) * CFrame.Angles(0, 0.6, 0.3))
    else local cf = devIn(e["Left Arm"], s, 0, 0, 0) end
  end)
  local aim = W(EL.X, 3.5, EL.Z)
  local p0 = W(4.3, 4.9, -46.1); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0, 0.3, 0), u, T), 38
end)

-- s6 "Three metal rings around it. No label." INSERT, HOLD, recipe 5 (fov 36, push 9%): the device between us and his face
shot(3, "s6 the rings", function(t, u, d, T)
  world(T); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X + EL.X, 3, EL.Z, O.X + 4.6, -33); clip(e, "breathing_idle", T)
  local flick = ease((t - 0.4) / 0.08)                                  -- 0.44 'rings': he flicks one
  local roll = ease((t - 0.44) / 0.86)                                  -- 0.74-1.3 a full turn, the sun runs round the metal
  local flip = ease((t - 1.5) / 0.14)                                   -- 1.53 'No': flips it with a snap
  local eyes = clamp((t - 1.9) / 0.34)                                  -- 1.9-2.24 eyes come up over it, left, right
  pose(e, { BF = 4, HU = -8 + 14 * ease(eyes * 3), HT = 22 * math.sin(eyes * math.pi * 2) * ease(eyes * 3),
    LA = { 84, -24 }, RA = { lerp(30, 84, flick) - 30 * ease((t - 0.6) / 0.3) + 30 * math.sin(clamp((t - 1.46) / 0.2) * math.pi), lerp(10, -18, flick) } })
  face(e, "Eli", "grin")
  -- behind him: the umbrella girl leans into the bin, a boy bounces a ball along the counter (C8), the clerk stamps
  local g = stand("P6", -2.9, -42.4, 0.2, -44, "breathing_idle", t); pose(g, { BF = 30, RA = { 60, 0 }, HU = -10 })
  local b = stand("P8", -4.2, -45.3, -4.2, -60, "breathing_idle", t); pose(b, { RA = { 46 + 16 * math.sin(t * math.pi / 0.21), 20 }, HU = -10 })
  local ball = P.Ball; used[ball] = true; ball.CFrame = CFrame.new(W(-5.9, 0.5 + 2.4 * math.abs(math.sin(t * math.pi / 0.42)), -45.6))
  local c = stand("Clerk", 0.6, -51.3, 0.6, 0, "breathing_idle", t); pose(c, { RA = { 40 + 30 * math.abs(math.sin(t * 5)), 0 } })
  after(function() devIn(e["Left Arm"], s, 0, 360 * roll, 1 - flip) end)
  local head = W(EL.X, 0, EL.Z) + V(0, 4.3 * s + 0.2, 0)
  local dir = (V(4.6, 0, -33) - V(EL.X, 0, EL.Z)).Unit; local right = V(-dir.Z, 0, dir.X)
  local aim = head + V(0, -0.9, 0) + dir * 0.9
  local p0 = aim + (dir * math.cos(rad(15)) + right * math.sin(rad(15))) * 8.6 + V(0, -0.1, 0)
  local p1 = p0 + (aim - p0) * 0.16
  return shotCam(p0, p1, aim, aim + V(0, 0.25, 0), u, T, 0.6), 36
end)

---------------------------------------------------------------- the bell and the door (s7-s11)
local function eliRun(wb) return V(-3.6, 0, 11.5 + 11 * math.max(0, wb - 0.2) + 4 * math.min(wb, 0.2)) end

-- s7 "The bell rang." WIDE, recipe 1 (fov 40, push 5%): low by the lockers looking south, the bell in the near top corner
shot(4, "s7 the bell", function(t, u, d, T)
  world(T); cablesHome(); crowd(t - 0.1, T); door(80); harlan(80, T)
  local e = actor("Eli"); local p = eliRun(t)
  put(e, O.X + p.X, 3, p.Z, O.X + p.X - 0.4, 60); gait(e, "run", t, { ph = 0.1, lean = 4 }); face(e, "Eli", "strain")
  -- two sheets lift in his wake and ride up the corridor
  for k = 9, 10 do local s = P["Sheet" .. k]; used[s] = true; local q = clamp((t - 0.3) / 0.56)
    s.CFrame = CFrame.new(W(-2.2 - (k - 9) * 1.4, 0.03 + math.sin(q * math.pi) * 1.4, 15 + q * 5)) * CFrame.Angles(q * 3, k + q * 2, q * 2) end
  local p0 = W(-5.9, 4.6, 37.6); local l0 = W(-4.9, 6.6, 12); local l1 = W(-4.7, 6.0, 12)
  local p1 = p0 + (l1 - p0) * 0.05
  return shotCam(p0, p1, l0, l1, u, T), 40
end)

-- s8 "My teacher shut the door." FULL, recipe 2 (fov 38, push 12%): from the corridor, 35 degrees off Mr. Harlan's front
shot(5, "s8 the door", function(t, u, d, T)
  world(T); cablesHome(); crowd(0.86 + t, T)
  local sweep = ease((t - 0.39) / 0.42)                                 -- 0.39 'shut': 80 degrees in 0.4 s
  local slam = t >= 0.81 and math.sin((t - 0.81) * 60) * 1.6 * math.exp(-(t - 0.81) * 9) or 0
  local a = 80 * (1 - sweep); door(a, slam); harlan(a, T, t > 1.05 and "tie" or nil)
  local e = actor("Eli"); local s = e:GetScale()
  local k = clamp(t / 0.87); local kk = 1 - (1 - k) ^ 2                 -- running in from the south, skidding the last half stud
  local x, z = lerp(-4.6, -6.35, ease(k)), lerp(27.4, 35.3, kk)
  local f = ease((t - 0.3) / 0.45)                                      -- turns from the corridor to the door
  put(e, O.X + x, 3, z, O.X + x - 8 * f - 0.3, z + 8 * (1 - f)); gait(e, "run", t, { ph = 0.1, k = 1 - ease((t - 0.62) / 0.24), armK = 0.45 })   -- arms kept in: a full swing crossed the lens
  local slap = ease((t - 0.8) / 0.07)
  if t > 0.5 then pose(e, { RA = { lerp(40, 96, ease((t - 0.5) / 0.25)), 2 }, LA = { lerp(-20, 92, slap), 4 } }, true) end; face(e, "Eli", t > 0.6 and "alarm" or "strain")
  local aim = W(-8.0, 4.0, 35.0)
  local p0 = W(2.4, 4.3, 27.2); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim, u, T), 38
end)

local TILT9 = workspace:GetAttribute("S2Tilt") or 42
-- s9 "I pressed the button." INSERT, recipe 5 (fov 36, push 9%): 25 degrees off his front, the wired glass behind him
shot(6, "s9 first press", function(t, u, d, T)
  world(T); cablesHome(); crowd(2.28 + t, T); door(0)
  local h = stand("Harlan", -13.5 - 2.2 * t, 37.5 + 1.5 * t, -26, 46, "breathing_idle", 0); gait(h, "walk", t, { rate = 0.7, RA = { 50 * ease((t - 0.5) / 0.3), 0 } })     -- back to the board, picks up his chalk
  local b = stand("P9", -9.7, 34.3, 2, 34.6, "breathing_idle", t); pose(b, { RA = { 150, 40 }, LA = { 150, 40 }, HT = 14 * math.sin(t * 9), BF = 8 })   -- a boy pulls a face at him through the glass
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 6.2, 3, 35.2, O.X + 4, 36.2); clip(e, "breathing_idle", T)
  local go = ease((t - 0.10) / 0.17)                                    -- 0.10 'pressed': the hand goes, 0.27 contact
  local sq = ease((t - 0.25) / 0.04)
  local flinch = ease((t - 0.42) / 0.2)                                -- 0.45 'button': lit from below, he flinches back
  pose(e, { BF = 6 - 14 * flinch, HU = -16 + 22 * flinch, LA = { 66, -14 }, RA = { lerp(134, 84, go) + 30 * flinch, lerp(30, -58, go) + 40 * flinch } })
  face(e, "Eli", t >= 0.3 and "alarm" or "worry")
  after(function()
    local cf = devIn(e["Left Arm"], s, sq, 120 * ease((t - 0.3) / 0.12), 0, TILT9)
    local a = 0.26 * ease((t - 0.24) / 0.22) * math.exp(-math.max(0, t - 0.4) * 4.5) * clamp((0.8 - t) / 0.1)   -- eased in: a one-frame jump of the light popped (89)
    pressFX((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, a, clamp((t - 0.3) / 0.5), t >= 0.265 and t < 0.3)
  end)
  local chest = W(-6.2, 3.5, 35.2); local dir = V(10.5, 0, 1).Unit; local right = V(-dir.Z, 0, dir.X)
  local aim = chest + dir * 0.9 + V(0, 0.2, 0) - right * 0.5
  local p0 = aim + (dir * math.cos(rad(25)) + right * math.sin(rad(25))) * 7.4 + V(0, 1.7, 0)
  local p1 = p0 + (aim - p0) * 0.09
  return shotCam(p0, p1, aim, aim + V(0, 0.25, 0), u, T, 0.3), 36
end)

-- s10 "The bell rang backward," FULL, recipe 2 (fov 38, PULL 8%): low from the north, the bell over his head. The world
-- runs backward (3.2 s of it in 1.44); Eli alone moves forward, turning on the spot
shot(7, "s10 backward", function(t, u, d, T)
  local wb = lerp(3.25, 0.12, clamp((t - 0.09) / (d - 0.09)))           -- 0.0 one still beat, then everything unwinds
  world(T0 + 5.6 + wb); cablesHome(); crowd(wb, T); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  local spin = ease((t - 0.55) / 0.5)                                   -- 0.69 'backward': he spins to follow a kid
  local duck = math.sin(clamp((t - 1.0) / 0.4) * math.pi)               -- 1.0-1.44 ducks the sheet
  local ang = rad(lerp(20, -150, spin))
  put(e, O.X - 4.6, 3, 35.0, O.X - 4.6 + math.cos(ang) * 6, 35.0 + math.sin(ang) * 6); clip(e, "breathing_idle", T)
  pose(e, { BF = 4 + 30 * duck, DY = -0.5 * duck, HU = 8 - 16 * duck, HT = lerp(-40, 30, ease((t - 0.3) / 0.4)) * (1 - spin), LA = { 70, -10 }, RA = { 20 + 50 * duck, 20 } })
  face(e, "Eli", "alarm")
  after(function() devIn(e["Left Arm"], s, 0, 120, 0) end)
  -- the two sheets by the door lift off the floor and fly back down the corridor; one passes the lens and his head
  for k = 9, 10 do local sh = P["Sheet" .. k]; used[sh] = true; local q = clamp((t - 0.39 - (k - 9) * 0.5) / 0.6)
    local a, b = (k == 9) and W(-3.2, 0.03, 33) or W(-3.6, 3.0, 45.2), (k == 9) and W(-2.2, 2.2, 22) or W(-4.9, 4.4, 30)
    sh.CFrame = CFrame.new(a:Lerp(b, q) + V(0, math.sin(q * math.pi) * (k == 9 and 1.6 or 0.6), 0)) * CFrame.Angles(q * 4, k + q * 3, q * 2.5) end
  local aim = W(-4.9, 4.9, 35)
  local p0 = W(-3.3, 1.7, 44.0); local p1 = p0 + (p0 - aim).Unit * 0.75
  return shotCam(p0, p1, aim, aim + V(-0.2, 0.2, 0), u, T), 38
end)

-- s11 "and the door opened again." FULL, recipe 7 (travel): from inside the class. The door sweeps back open with
-- Mr. Harlan's hand on it, time catches, he pushes it shut again and Eli is already under his arm
shot(8, "s11 inside", function(t, u, d, T)
  world(T); cablesHome(); bells(-1)
  local open = ease((t - 0.48) / 0.46) * (1 - ease((t - 1.2) / 0.3))    -- 0.6 'opened' ... 0.95 'again' time catches ... shut by 1.46
  local latch = t > 0.35 and t < 0.5 and 2 or 0
  local a = 80 * open; door(a, latch * math.sin(t * 80)); local h = harlan(a, T)
  local e = actor("Eli"); local s = e:GetScale()
  local thru = ease((t - 0.84) / 0.66)                                  -- 1.0-1.3 drops his shoulder and slips under the arm
  local upk = ease((t - 1.2) / 0.32)                                     -- 1.3-1.52 stands up inside, grinning
  local x = lerp(-6.35, -15.8, thru); local z = lerp(35.3, 39.8, thru ^ 1.5)
  put(e, O.X + x, 3, z, O.X + x - 8, z + 3.2 * thru * thru + 6 * upk); local low = math.sin(clamp((t - 0.84) / 0.68) * math.pi)
  local arms = lerp(92, 14, ease((t - 0.5) / 0.3))
  if thru > 0.02 and thru < 0.98 then gait(e, "jog", t, { k = math.min(1, low * 2.2), lean = 14 * low })
  else clip(e, "breathing_idle", T); pose(e, { RA = { arms, 2 }, LA = { arms, 4 }, HU = 30 * upk, HT = -20 * upk }) end   -- face up to the lens for the grin
  face(e, "Eli", upk > 0.3 and "grin" or (t < 0.5 and "alarm" or "strain"))
  after(function() if t > 0.5 then devIn(e["Left Arm"], s, 0, 120, 0) end end)
  -- the class: Owen and four pupils at their desks; one un-points, one un-sits
  local function seat(who, n, tt) local p = SET:GetAttribute(n); local r = actor(who); sit(r, p.X, p.Y, p.Z, p.X, p.Z + 60, tt); return r end
  local o = seat("Owen", "Seat3_2", T); local q = seat("P10", "Seat1_4", T + 1); pose(q, { RA = { 90 * (1 - ease((t - 0.3) / 0.4)), -50 }, HT = -60 })
  seat("P6", "Seat2_4", T + 2); seat("P7", "Seat2_3", T + 3); seat("P8", "Seat1_3", T + 0.5)
  local aim0, aim1 = W(-8.9, 4.2, 35.3), W(-12.0, 4.0, 36.6)
  local p0 = W(-21.6, 5.9, 46.9); local p1 = p0 + V(0.7, 0, -0.8)
  return shotCam(p0, p1, aim0, aim1, u, T), 38
end)

---------------------------------------------------------------- driver (same contract as V1Shots: count, frame, tile, finish, cuts)
local M = {}
function M.count() return math.floor((END - T0) * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor((s.t0 - T0) * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do if not p:GetAttribute("Keep") then park(p) end end
  local mop = SET.Dressing.Mop; move(mop, home(mop))
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("corridor")
  if not loaded then
    preFaces(); loaded = true
  end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  P.FX.Pulse.Brightness = 0; P.FX.Ring.Enabled = false; P.FX.Spikes.Enabled = false
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=corridor", i, s.name:match("^%S+"))
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
