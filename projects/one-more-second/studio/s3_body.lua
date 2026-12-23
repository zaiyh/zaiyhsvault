---------------------------------------------------------------- Scene 3: the green lockers, shots s12-s22 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 15.57-29.95 s (frame 0 here = video frame 467). Cuts = each row's first word in words.json:
-- s12 15.57 "After", s13 16.59 "it", s14 17.59 "When", s15 19.17 "I", s16 20.66 "The", s17 21.60 "was", s18 22.42 "Did",
-- s19 23.97 "My", s20 25.40 "They've", s21 26.58 "I", s22 28.17 "I'd", s23 29.95.
-- build_s3.py puts the shared helpers of s2_body.lua (O, SET, P, ease, face, pose, stand, home, move, the props, devIn,
-- devAt, pressFX, world) above this file. Set-local coordinates as in s2_body: lockers on the west wall, door faces at
-- x -6.24, locker 114 at z 5.95. Room 12: Eli's desk at x -40, z 28, he faces +Z (the board).
local FPS = 30
local CUTS = { 15.57, 16.59, 17.59, 19.17, 20.66, 21.60, 22.42, 23.97, 25.40, 26.58, 28.17, 29.95 }
local T0, END = CUTS[1], CUTS[#CUTS]
local SS3 = game:GetService("ServerStorage")
local P3 = workspace:FindFirstChild("ShotProps3") or Instance.new("Folder"); P3.Name = "ShotProps3"; P3.Parent = workspace
-- faces: Eli's talking worry face; Owen wears the Eyes Down "Cute Freckle Face" (Nate's), same skin, so he takes Nate's set
FACES.Eli_worry_talk = "rbxassetid://108895555088186"
FACEACC.Owen = "Cute Freckle Face"
do local add = {}; for k, v in FACES do if k:sub(1, 4) == "Nate" then add["Owen" .. k:sub(5)] = v end end; for k, v in add do FACES[k] = v end end
local S3_V = 2
local function ensure3()
  if P3:GetAttribute("S3_V") == S3_V then return end
  P3:ClearAllChildren()
  local key = SS3.OMS_Kit.KeyTag114:Clone(); key.Name = "Key"; key.Parent = P3
  for _, p in key:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  local pk = Instance.new("Model"); pk.Name = "Pumpkin"
  local b = Instance.new("Part"); b.Name = "Body"; b.Shape = Enum.PartType.Ball; b.Size = V(2.3, 2.3, 2.3); b.Color = Color3.fromRGB(232, 124, 40); b.Material = Enum.Material.Sand
  b.Anchored = true; b.CanCollide = false; b.CanQuery = false; b.Parent = pk
  local st = Instance.new("Part"); st.Name = "Stem"; st.Size = V(0.3, 0.5, 0.3); st.Color = Color3.fromRGB(70, 110, 60); st.Anchored = true; st.CanCollide = false; st.CanQuery = false
  st.CFrame = CFrame.new(0, 1.3, 0); st.Parent = pk; pk.PrimaryPart = b; pk.Parent = P3
  P3:SetAttribute("S3_V", S3_V)
end

---------------------------------------------------------------- the locker bay: paint, the bench (brought to the middle of the corridor), Owen's things
local PAINT = { blue = Color3.fromRGB(46, 96, 170), green = Color3.fromRGB(58, 128, 84) }
local SHADE = { Slab = 0, Body = 0.25, Side = 0.25, BackPanel = 0.4, Seam = 0.6 }
local SHEETS, painted
local function paint(name)
  if painted == name then return end
  if not SHEETS then SHEETS = {}
    for _, d in SET:GetDescendants() do if d:IsA("Model") and d:GetAttribute("Paint") then
      for _, p in d:GetDescendants() do local sh = p:IsA("BasePart") and SHADE[p.Name]; if sh then SHEETS[#SHEETS + 1] = { p, sh } end end end end
  end
  for _, e in SHEETS do e[1].Color = PAINT[name]:Lerp(Color3.new(0, 0, 0), e[2]) end
  for _, d in SET:GetDescendants() do if d:IsA("Model") and d:GetAttribute("Paint") then d:SetAttribute("Paint", name) end end
  painted = name
end
-- The set's bench stands against the east wall, 11.6 studs from locker 114: too far for "he bumps the bench" (s17) and
-- outside every portrait frame that holds the lockers. The shots bring it to the middle of the corridor.
local BX = -7.6
local OW = V(-1.0, 0, 5.3)            -- Owen on the bench, facing the lockers
local E0 = V(-4.75, 0, 6.6)           -- Eli at locker 114
local function bench(rattle)
  local b = SET.Bench; move(b, CFrame.new(BX, 0, 0) * home(b))
  local sk, pg = b.Sketchbook, b.SketchPage; local h = home(sk); local rel = h:ToObjectSpace(home(pg))
  local cf = CFrame.new(W(OW.X - 1.75, 2.72, OW.Z)) * CFrame.Angles(0, 0, rad(-8))
  sk.CFrame = cf; pg.CFrame = cf * rel
  local tin = b.PencilTin; local t0 = CFrame.new(BX, 0, 0) * home(tin)
  tin.CFrame = t0 * CFrame.Angles(0, rad(rattle or 0), rad((rattle or 0) * 0.6))
end
local function benchHome() local b = SET.Bench; if b:GetAttribute("Home0") then move(b, home(b)) end end
local function locker114(a) local d = SET.LockerBay.Locker114.Door; d:PivotTo(home(d) * CFrame.Angles(0, -rad(a), 0)) end
local LOCK = V(-6.0, 3.8, 6.47)       -- the handle of 114
local function keyAt(cf) local k = P3.Key; used[k] = true; k:PivotTo(cf) end
local function owen(T, draw, look)   -- seated, sketchbook on his knees; draw 0..1 = pencil going, look 0..1 = head up to Eli
  local o = actor("Owen"); sit(o, O.X + OW.X, 2.03, OW.Z, O.X - 20, OW.Z + 2, T)
  local sc = math.sin(T * 21) * draw
  pose(o, { BF = 16 - 12 * look, HU = -26 + 34 * look, HT = -14 * look, RA = { 52 + 5 * sc, -22 + 7 * sc }, LA = { 44, 16 } })
  return o
end
-- people passing along the lockers behind Eli (kind: "pumpkin" two girls carrying it, dir = +1 north, -1 south)
local function pumpkin(t, dir, z0)
  local z = z0 + dir * 3.2 * t
  local a = actor("P4"); put(a, O.X - 4.5, 3, z - 1.8, O.X - 4.5, z + dir * 60); gait(a, "walk", t, { rate = 0.9, k = 0.7, RA = { 62, -8 }, LA = { 62, 8 } })
  local b = actor("P6"); put(b, O.X - 4.5, 3, z + 1.8, O.X - 4.5, z + dir * 60); gait(b, "walk", t, { rate = 0.9, k = 0.7, ph = 0.5, RA = { 62, -8 }, LA = { 62, 8 } })
  local pk = P3.Pumpkin; used[pk] = true; pk:PivotTo(CFrame.new(W(-4.5, 3.5 + 0.06 * math.sin(t * 11), z)))
  pk.Stem.CFrame = pk.Body.CFrame * CFrame.new(0, 1.3, 0)
end
local function shoeBoy(t)   -- on the bench's south end, tying a shoe
  local r = actor("P8"); sit(r, O.X - 1.0, 2.03, 3.5, O.X - 20, 3.5, t)
  pose(r, { BF = 58, HU = -20, RA = { 96 + 6 * math.sin(t * 9), -14 }, LA = { 96 - 6 * math.sin(t * 9), 14 } }); return r
end

---------------------------------------------------------------- Room 12: the juice. The set builds the cup on Eli's LEFT; the plan keeps it on his RIGHT
-- (window side), so the shots carry cup, pools and pencil across the sheet (mirrored about the sheet's centre).
local JX, JZ = -40, 28
local CUP0 = V(JX - 1.25, 3.2, JZ + 0.3)
local TIPD = V(1, 0, 0.3).Unit
local function mirrorX(cf) local p = cf.Position; local x = 2 * (O.X + JX - 0.35) - p.X; return CFrame.new(x, p.Y, p.Z) * (cf - p) end
local function juiceParts() local j = SET.Room12:FindFirstChild("Juice") or SET:FindFirstChild("Juice", true); return j, j.Cup, j.Spill end
-- tip 0 upright .. 1 flat on the desk; spill 0..1 the juice across the page; bloom 0..1 ink; drops 0..1 falling; held = cup CFrame in a hand
local function juice(tip, spill, bloom, drops, held, pencil)
  local j, cup, sp = juiceParts()
  local n = V(0, 1, 0):Cross(TIPD); local e = O + CUP0 + TIPD * 0.45
  local cf = held or (CFrame.new(e) * CFrame.fromAxisAngle(n, rad(88) * tip) * CFrame.new(-TIPD * 0.45))
  home(cup); cup:PivotTo(cf)
  cup.Juice.Transparency = (tip > 0.35 or spill > 0.05) and 1 or 0
  for _, p in sp:GetChildren() do
    local h = home(p); local m = mirrorX(h)
    if p.Name == "Pool" then local k = clamp(spill * 5 - (p:GetAttribute("Order") - 1) * 0.8); local f = p:GetAttribute("Full")
      p.CFrame = m; p.Size = V(f.X, math.max(0.02, f.Y * k), math.max(0.02, f.Z * k)); p.Transparency = k > 0 and 0.12 or 1
    elseif p.Name == "InkBloom" then p.CFrame = m; p.Transparency = 1 - 0.75 * bloom
    elseif p.Name == "Drop" then local y = (h.Position.Y - 3.235); local fall = clamp(drops * 1.6 - y * -0.25)
      p.CFrame = CFrame.new(m.X, lerp(3.2, 0.1, fall * fall), m.Z); p.Transparency = (drops > 0 and fall < 1) and 0.1 or 1 end
  end
  local pen = j:FindFirstChild("Pencil"); if pen then local h = home(pen); local m = mirrorX(h); local q = clamp(pencil or 0)
    pen.CFrame = CFrame.new(m.Position + V(0.5 * q, 0, 0.7 * q)) * CFrame.Angles(0, q * 1.2, 0) * (m - m.Position) end
end
local function juiceHome()
  local j, cup, sp = juiceParts()
  if cup:GetAttribute("Home0") then cup:PivotTo(home(cup)); cup.Juice.Transparency = 0 end
  for _, p in sp:GetChildren() do if p:GetAttribute("Home0") then p.CFrame = home(p); p.Transparency = 1; local f = p:GetAttribute("Full"); if f then p.Size = f end end end
  local pen = j:FindFirstChild("Pencil"); if pen and pen:GetAttribute("Home0") then pen.CFrame = home(pen) end
end
local function seat(who, n, tt, key) local p = SET:GetAttribute(n); local r = actor(who, key); sit(r, p.X, p.Y, p.Z, p.X, p.Z + 60, tt); return r end
local function class(T, laugh)   -- the pupils around Eli; laugh 0..1 = the boy behind
  local b = seat("P9", "Seat4_1", T); pose(b, { BF = 8 + 10 * laugh, HU = 10 + 16 * laugh + 5 * laugh * math.sin(T * 26), RA = { 30 + 60 * laugh, 10 }, LA = { 40, 10 } })
  local g = seat("P10", "Seat4_2", T + 1); pose(g, { LA = { 168, 6 }, RA = { 40, 10 }, HU = 8 })                       -- hand up
  local n1 = seat("P1", "Seat5_1", T + 2); pose(n1, { RA = { 60 + 20 * math.sin(T * 3), -50 }, HT = -30 })              -- two boys pass a note
  local n2 = seat("P3", "Seat5_2", T + 3); pose(n2, { LA = { 60 - 20 * math.sin(T * 3), 50 }, HT = 30 })
  local y = seat("P7", "Seat3_2", T + 4); pose(y, { HU = 14 * math.sin(T * 1.6), RA = { 150 * clamp(math.sin(T * 1.6)), 20 } })   -- yawns, hand to mouth
  return b
end
local function eliSeat(T) local p = SET:GetAttribute("EliSeat"); local e = actor("Eli"); sit(e, p.X, p.Y, p.Z, p.X, p.Z + 60, T); return e end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local S = {}
local function shot(k, name, mood, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = mood, fn = fn } end
local function handR(e, s) return (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)) end
local function handL(e, s) return (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)) end
-- MATCH-A: the one lens of s12 and s17 (camera, light, furniture identical; only the paint differs)
local MA_P, MA_L = V(1.5, 3.8, -9.0), V(-5.6, 4.2, 6.5)   -- diagonal from south of the bench: the locker wall fills the frame behind Eli, the bench end is the foreground
local function matchA(u, T) local p0, l = W(MA_P.X, MA_P.Y, MA_P.Z), W(MA_L.X, MA_L.Y, MA_L.Z); return shotCam(p0, p0 + (l - p0) * 0.10, l, l, u, T, 0.8), 40 end
local function talk(r, who, emo, T, a, b)   -- mouth open on the syllables of a quote (a..b in video time)
  local n = (T >= a and T < b) and (math.floor((T - a) / 0.09) % 4) or -1
  if who == "Owen" then face(r, who, n < 0 and "" or ("worried_talk_" .. ({ 0, 1, 2, 1 })[n + 1]))
  else face(r, who, (n == 0 or n == 1) and (emo .. "_talk") or emo) end
end

-- s12 "After that, I kept" WIDE MATCH-A, held: he shuts 114 with his hip, flips the device, opens his blazer
shot(1, "s12 blue", "corridor", function(t, u, d, T)
  world(T); paint("blue"); bench(0); owen(T, 1, 0); pumpkin(t, -1, 17.5)
  local e = actor("Eli"); local s = e:GetScale()
  local bump = math.sin(clamp(t / 0.25) * math.pi)                      -- 0.0 hip-bumps the door shut
  local turn = ease((t - 0.74) / 0.24)                                  -- 0.84 'kept': turns to us
  put(e, O.X + E0.X - 0.35 * bump, 3, E0.Z + 0.8, O.X + E0.X + lerp(4, 1.5, turn), E0.Z + 0.8 + lerp(-3, -8, turn)); clip(e, "breathing_idle", T)
  local toss = clamp((t - 0.35) / 0.3)                                  -- 0.35 flips the device, 0.65 catches it without looking
  pose(e, { BT = -24 * bump, BF = 2, HU = 6, HT = lerp(-30, 0, turn), RA = { 58 + 26 * math.sin(clamp((t - 0.27) / 0.12) * math.pi), 6 }, LA = { lerp(12, 40, turn), lerp(6, 46, turn) } })
  face(e, "Eli", "smile")
  locker114(50 * (1 - ease(t / 0.2)))
  after(function()
    local sw = math.sin((t - 0.2) * 12) * 24 * math.exp(-math.max(0, t - 0.2) * 2.5)                    -- 0.25 the key swings in the lock
    keyAt(CFrame.new(O + LOCK) * CFrame.Angles(rad(sw), 0, 0))
    if toss > 0 and toss < 1 then local h = handR(e, s).Position
      devAt(CFrame.new(h + V(0, 0.4 + 2.2 * 4 * toss * (1 - toss), 0)) * CFrame.Angles(toss * math.pi * 4, 0.4, 0))
    else devIn(e["Right Arm"], s, 0, 0, 0) end
  end)
  return matchA(u, T)
end)

-- s13 "it in my blazer." MEDIUM, recipe 3 (fov 36, push 18%): it goes into the inside pocket; E.K. on BLUE beside his head
shot(2, "s13 pocket", "corridor", function(t, u, d, T)
  world(T); paint("blue"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local f = V(5.65, 0, 1.6).Unit; local right = V(-f.Z, 0, f.X)
  put(e, O.X + E0.X, 3, E0.Z + 1.0, O.X + E0.X + f.X * 9, E0.Z + 1.0 + f.Z * 9); clip(e, "breathing_idle", T)
  local inn = ease(t / 0.14)                                            -- 0.14 the device goes in
  local fall = ease((t - 0.3) / 0.08)                                   -- 0.33 'blazer': the lapel falls over it
  local pat = math.max(math.sin(clamp((t - 0.46) / 0.1) * math.pi), math.sin(clamp((t - 0.58) / 0.1) * math.pi))   -- 0.5 pats it once, twice
  local keyk = ease((t - 0.68) / 0.16)                                  -- 0.7-1.0 pulls the key from the lock, pockets the tag
  local pocket = ease((t - 0.86) / 0.14)
  pose(e, { BF = 3, HU = lerp(-12, 6, fall), HT = lerp(0, -46, keyk) * (1 - pocket), BT = -26 * keyk * (1 - pocket),
    RA = { lerp(lerp(74, 62, inn), 56, fall) + 8 * pat + lerp(0, 22, keyk) * (1 - pocket) - 40 * pocket, lerp(lerp(-20, -52, inn), -44, fall) + lerp(0, 120, keyk) * (1 - pocket) + 40 * pocket },
    LA = { lerp(46, 14, fall), lerp(50, 8, fall) } })
  face(e, "Eli", fall > 0.5 and "grin" or "smile")
  after(function()
    if inn < 1 then devIn(e["Right Arm"], s, 0, 0, 0) end
    if keyk < 0.9 then keyAt(CFrame.new(O + LOCK)) else keyAt(handR(e, s) * CFrame.Angles(rad(90), 0, 0)) end
    if pocket >= 1 then park(P3.Key) end
  end)
  local aim = W(E0.X, 4.05 * s, E0.Z + 0.6) + f * 0.3
  local p0 = aim + f * 6.4 + V(0, 0.25, 0)
  return shotCam(p0, p0 + (aim - p0) * 0.18, aim, aim + V(0, 0.2, 0), u, T, 0.6), 36
end)

-- s14 "When I spilled juice on my homework," WIDE, recipe 1 (fov 40, push 5%): low up the aisle, his desk near
shot(3, "s14 spill", "room12", function(t, u, d, T)
  world(T); local laugh = ease((t - 0.5) / 0.3); class(T, laugh)
  local e = eliSeat(T); local s = e:GetScale()
  local back = ease((t - 0.85) / 0.14)                                  -- 0.97 'homework': he spins back, both hands shoot up
  local tw = 1 - back
  pose(e, { BT = 62 * tw, HT = 34 * tw, BF = 4 + 8 * back, HU = 4 - 14 * back,
    RA = { lerp(52, 150, back), lerp(34, 16, back) }, LA = { lerp(40, 150, back), lerp(-30, 16, back) } })
  face(e, "Eli", t < 0.3 and "smile" or "alarm")
  local tip = ease((t - 0.25) / 0.18)                                   -- 0.23 elbow clips the cup, 0.3-0.43 it tips and falls
  local rock = (t > 0.23 and t < 0.3) and math.sin((t - 0.23) * 90) * 0.05 or 0
  local spill = clamp((t - 0.43) / 0.5)                                 -- 0.43 'juice': orange fans over the page
  juice(math.min(1, tip + rock), spill, clamp((t - 1.2) / 0.38), clamp((t - 1.15) / 0.43), nil, clamp((t - 0.67) / 0.3))
  local h = stand("Harlan", -27.5, 44.6, -27.5, 60, "breathing_idle", T); pose(h, { RA = { 118 + 8 * math.sin(T * 7), 8 } })   -- writes 7 x 8 on the board
  local aim = W(JX - 0.2, 3.75, JZ - 1.2)
  local p0 = W(-35.2, 4.9, 33.4); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim, u, T), 40
end)

-- s15 "I pressed it and caught the cup." FULL, recipe 2 (fov 38, push 12%): the spill unwinds, then he is there for the cup
shot(4, "s15 catch", "room12", function(t, u, d, T)
  local rew = clamp((t - 0.2) / 0.4)                                    -- 0.2-0.6 in reverse; then forward again
  world(t < 0.6 and (T0 + 4 - rew * 1.4) or T)
  local laugh = t < 0.2 and 1 or (t < 0.6 and 1 - rew or ease((t - 0.75) / 0.3) * 0.8); class(T, laugh)
  local e = eliSeat(T); local s = e:GetScale()
  local dive = ease(t / 0.08) * (1 - ease((t - 0.56) / 0.1))            -- 0.0 the hand dives in the blazer
  local catch = ease((t - 0.62) / 0.09)                                 -- 0.71 'caught': his palm is there
  local right = ease((t - 0.9) / 0.12)                                  -- 1.02 'cup': he rights it
  local raise = ease((t - 1.15) / 0.25)                                 -- 1.15-1.48 raises it to the boy behind, takes a sip
  pose(e, { BF = 6 - 4 * raise, HU = lerp(-12, 6, catch) + 10 * ease((t - 1.36) / 0.1),
    RA = { lerp(lerp(40, 66, dive), 74, catch) + 16 * raise, lerp(lerp(10, -58, dive), 34, catch) - 24 * raise },
    LA = { 44, -24 } })
  face(e, "Eli", (t < 0.71 and "alarm") or (t < 1.1 and "awe") or "grin")
  local tip2 = t >= 0.6 and ease((t - 0.6) / 0.14) * 0.34 * (1 - right) or 0
  after(function()
    local held = nil
    if catch >= 1 then local hc = handR(e, s); local n = V(0, 1, 0):Cross(TIPD)
      held = CFrame.new(hc.Position + V(0, -0.55, 0)) * CFrame.fromAxisAngle(n, rad(88) * tip2) end
    juice(t < 0.6 and (1 - ease(rew * 1.25 - 0.25)) or tip2, t < 0.6 and (1 - clamp(rew * 1.5)) or 0, t < 0.2 and 1 or 0, 0, held, t < 0.6 and (1 - rew) or 0)
    local chest = (e.Torso.CFrame * CFrame.new(-0.3 * s, 0.3 * s, -0.6 * s)).Position
    local a = 0.22 * ease((t - 0.05) / 0.08) * math.exp(-math.max(0, t - 0.13) * 6)                   -- 0.09 'pressed': the pulse glows through the cloth
    pressFX(chest, a, clamp((t - 0.1) / 0.45), false)
  end)
  local aim = W(JX - 0.3, 3.85, JZ - 1.9)
  local p0 = W(-35.9, 4.7, 31.4); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0, 0.15, 0), u, T), 38
end)

-- s16 "The locker behind me" MEDIUM, recipe 3 (fov 36, push 18%): he drops back on his locker, feels the paint, pushes off
shot(5, "s16 leans", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local drop = ease(t / 0.1)                                            -- 0.0 drops his shoulders on the door, metal booms
  local heel = ease((t - 0.1) / 0.1)                                    -- 0.14 'locker': hooks a heel on it
  local palm = ease((t - 0.3) / 0.1)                                    -- 0.38 'behind': his palm touches the paint, he glances at it
  local off = ease((t - 0.58) / 0.36)                                   -- 0.7 'me': pushes off
  local x = lerp(-5.15, -5.42, drop) + 0.9 * off; local z = 5.95 + 0.8 * off
  put(e, O.X + x, 3, z, O.X + x + lerp(8, 4, off), z - 1.0 - 4 * off); clip(e, "breathing_idle", T)
  pose(e, { BF = -6 * drop * (1 - off), HU = 8 * drop - 10 * palm, HT = 50 * palm * (1 - off),
    RL = 0, LL = 32 * heel * (1 - off), RA = { -14 * palm, 30 * palm }, LA = { 10, 8 } })
  face(e, "Eli", (t < 0.34 and "smile") or (t < 0.7 and "") or "worry")
  local aim = W(-5.3, 4.15 * s, 5.95)
  local p0 = W(-1.5, 4.15 * s + 0.1, 0.5); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0.6, 0, -0.4), u, T, 0.6), 36
end)

-- s17 "was green." WIDE MATCH-A, held: every door down the corridor is green; he backs into the bench
shot(6, "s17 green", "corridor", function(t, u, d, T)
  world(T); paint("green"); owen(T, 1, 0); pumpkin(t, 1, 13.0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local st1 = ease(t / 0.16); local st2 = ease((t - 0.16) / 0.14)       -- 0.0 cut on his step back; 0.18 second step, he bumps the bench
  local x = lerp(-4.4, -2.55, (st1 + st2) / 2)
  put(e, O.X + x, 3, 6.9, O.X - 20, 6.9); clip(e, "breathing_idle", T)
  local scan = ease((t - 0.4) / 0.42)                                   -- 0.4-0.82 head turns along the row, all the way down
  pose(e, { BF = -6, HU = 6, HT = lerp(46, -62, scan), RL = -12 * math.sin(st1 * math.pi), LL = -12 * math.sin(st2 * math.pi), RA = { -16, 16 }, LA = { -16, 16 } })
  face(e, "Eli", "worry")
  bench(t > 0.28 and math.sin((t - 0.28) * 50) * 9 * math.exp(-(t - 0.28) * 7) or 0)
  after(function() devIn(e["Left Arm"], s, 0, 120, 0) end)
  return matchA(u, T)
end)

-- s18 "Did they paint these?" I asked. MEDIUM over Owen's shoulder, recipe 4 (fov 38, push 9%)
shot(7, "s18 asks", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local reach = ease(t / 0.24)                                          -- 0.0-0.27 arm goes out to the door
  local knock = (t > 0.27 and t < 0.52) and math.abs(math.sin((t - 0.27) * math.pi / 0.125)) or 0   -- 0.27 'paint': two knocks
  local rub = (t > 0.55 and t < 0.85) and math.sin((t - 0.55) * 30) or 0   -- 0.55 'these': rubs the paint
  local look = ease((t - 0.8) / 0.12)                                   -- 0.85 looks at his palm: clean
  local show = ease((t - 1.05) / 0.2)                                   -- 1.09-1.55 turns the clean palm to Owen and waits
  local fx, fz = lerp(9, 14, show), lerp(10.5, 6.3, show)
  put(e, O.X - 4.75, 3, 6.9, O.X - 4.75 + fx, fz); clip(e, "breathing_idle", T)
  pose(e, { BF = 4, HU = lerp(0, -22, look) * (1 - show), HT = 0,
    RA = { lerp(lerp(20, 84 - 10 * knock + 5 * rub, reach), 64, look) + 10 * show, lerp(6, 46 + 5 * rub, reach) * (1 - look) - 20 * look * (1 - show) }, LA = { 12, 8 } })
  talk(e, "Eli", "worry", T, 22.42, 23.3)
  local g = actor("P5"); put(g, O.X - 4.9, 3, 12.4, O.X - 20, 12.4); clip(g, "breathing_idle", T); pose(g, { RA = { 80, 0 }, HU = 4 })   -- opens a green locker as if normal
  local aim = W(-4.75, 4.0 * s, 6.75)
  local p0 = W(3.2, 5.2, 7.0); local p1 = p0 + (aim - p0) * 0.16
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 38
end)

-- s19 "My friend looked up." FULL on Owen, held: pencil stops, chin lifts, eyes to Eli, to the lockers, back; one brow
shot(8, "s19 owen", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local draw = 1 - ease((t - 0.4) / 0.08)                               -- 0.47 'friend': the pencil stops
  local look = ease((t - 0.7) / 0.18)                                   -- 0.73 'looked', 0.89 'up': eyes meet Eli's
  local o = owen(T, draw, look)
  local glance = math.sin(clamp((t - 1.05) / 0.22) * math.pi)           -- 1.1 eyes go to the lockers, back to Eli
  pose(o, { HT = -14 * look - 30 * glance, HU = -26 + 34 * look + 4 * ease((t - 1.25) / 0.1) }, true)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 4.3, 3, 5.4, O.X + 2, 5.0); clip(e, "breathing_idle", T); pose(e, { RA = { 66, 10 }, LA = { 12, 8 }, HT = 0 })   -- palm still out, frame edge
  local b = actor("P8"); local z = 2.6 - 3.4 * t; put(b, O.X - 0.2, 3, z, O.X - 0.2, -60); gait(b, "walk", t)                 -- the shoe boy leaves
  local aim = W(OW.X - 0.4, 4.25, OW.Z)
  local p0 = W(-5.6, 4.1, 0.6); local p1 = p0 + (aim - p0) * 0.10
  return shotCam(p0, p1, aim, aim, u, T, 0.5), 38
end)

-- s20 "They've always been green." MEDIUM pair, recipe 3 (fov 36, push 18%): Owen answers, already drawing again
shot(9, "s20 always", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local shrug = math.sin(clamp(t / 0.2) * math.pi)                      -- 0.0 a small shrug
  local point = ease((t - 0.19) / 0.2) * (1 - ease((t - 0.8) / 0.1))     -- 0.19 'always' pencil comes up; 0.63 'green' at the green doors, tick tick
  local again = ease((t - 0.85) / 0.1)                                  -- 0.85-1.18 already drawing again
  local o = owen(T, again, 1 - again); talk(o, "Owen", "", T, 25.40, 26.45)
  pose(o, { DY = 0.08 * shrug, RA = { lerp(52, 84 + 6 * math.sin((t - 0.63) * 40) * ((t > 0.63 and t < 0.8) and 1 or 0), point), lerp(-22, 4, point) } }, true)
  local e = actor("Eli"); local s = e:GetScale()
  local lean = ease((t - 0.8) / 0.3)                                    -- leans in, looking for the grin that does not come
  put(e, O.X - 3.2, 3, 7.4, O.X + 1, 4.4); clip(e, "breathing_idle", T); pose(e, { BF = 4 + 14 * lean, HU = -4 - 6 * lean, RA = { 14, 8 }, LA = { 14, 8 } })
  face(e, "Eli", "worry")
  local b = actor("P5"); local z = 16 - 4.2 * t; put(b, O.X + 2.6, 3, z, O.X + 2.6, -60); gait(b, "walk", t, { LA = { 20, 30 } })   -- fountain boy walks past
  local aim = W(-2.0, 4.3, 6.2)
  local p0 = W(-5.0, 4.4, -6.4); local p1 = p0 + (aim - p0) * 0.18
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 36
end)

-- s21 "I knew mine had been blue." MEDIUM, recipe 3 (fov 36, push 18%): his BLUE 114 tag flat on the GREEN door 114
shot(10, "s21 tag", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 4.85, 3, 7.15, O.X - 9, 0); clip(e, "breathing_idle", T)
  local out = ease(t / 0.2)                                             -- 0.0 the hand comes out of the pocket with the key
  local slap = ease((t - 0.34) / 0.08)                                  -- 0.40 'mine': slaps it on the door beside the plate
  local open = ease((t - 0.9) / 0.1)                                    -- 0.98 'blue': the hand opens: blue tag on green paint
  local eyes = math.sin(clamp((t - 1.2) / 0.39) * math.pi * 2)          -- 1.2-1.59 eyes tag, door, tag
  pose(e, { BF = 5, HU = 4 + 6 * eyes, HT = 8 + 10 * eyes, RA = { lerp(lerp(20, 60, out), 104, slap) - 14 * open, lerp(-30, 6, slap) + 16 * open }, LA = { 12, 8 } })
  face(e, "Eli", "worry")
  local spin = (t > 0.2 and t < 0.4) and (t - 0.2) * 30 or 0            -- 0.23 'knew': the tag spins on its ring
  after(function()
    if slap < 1 then keyAt(handR(e, s) * CFrame.Angles(spin, 0, rad(90)))
    else keyAt(CFrame.new(W(-6.12, 5.0, 6.75)) * CFrame.Angles(0, rad(90), 0)) end
  end)
  for i, who in { "P1", "P3" } do local r = actor(who); local z = 21 - 4 * t - i * 2.4; put(r, O.X - 4.9 + i * 1.3, 3, z, O.X - 4.9 + i * 1.3, -60); gait(r, "walk", t, { ph = i * 0.3 }) end   -- two kids walk by laughing
  local aim = W(-5.75, 4.55, 6.5)
  local p0 = W(-3.3, 4.3, 1.6); local p1 = p0 + (aim - p0) * 0.26
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 36
end)

-- s22 "I'd scraped my initials into it." INSERT, recipe 5 (fov 36, push 9%): the key tip in his own grooves, E.K. through GREEN
shot(11, "s22 initials", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 5.1, 3, 7.2, O.X - 9, 0); clip(e, "breathing_idle", T)
  local down = ease((t - 0.19) / 0.3)                                   -- 0.19 'scraped': runs down the long stroke
  local bar = ease((t - 0.5) / 0.14)                                    -- 0.5 across the bar
  local lift = ease((t - 0.62) / 0.1)                                   -- 0.67 'initials': the hand lifts, E.K. clear
  local palm = ease((t - 1.02) / 0.1) * (1 - ease((t - 1.38) / 0.06))   -- 1.10 'into': presses his palm over it
  local jerk = ease((t - 1.4) / 0.12)                                   -- 1.4-1.78 hand jerks away and goes to the blazer pocket
  local tip = W(-6.2, 4.5 - 0.8 * down, 6.25 - 0.14 * bar)
  pose(e, { BF = 6 - 8 * jerk, HU = lerp(-4, 8, jerk), HT = 14,
    RA = { lerp(lerp(98 - 14 * down, 70, lift), 92, palm) * (1 - jerk) + 58 * jerk, lerp(8, 30, lift) * (1 - palm) * (1 - jerk) - 52 * jerk }, LA = { 12, 8 } })
  face(e, "Eli", jerk > 0.3 and "alarm" or "worry")
  after(function()
    if lift < 1 then keyAt(CFrame.new(tip + V(0.22, 0.3, 0.1)) * CFrame.Angles(0, rad(90), rad(-30)))
    elseif palm <= 0 and jerk <= 0 then keyAt(handR(e, s) * CFrame.Angles(0, 0, rad(90))) end
  end)
  local g = actor("P5"); put(g, O.X - 4.9, 3, 12.6, O.X - 20, 12.6); clip(g, "breathing_idle", T); pose(g, { RA = { 110 + 10 * math.sin(t * 4), 0 }, LA = { 100, 0 } })   -- hangs a coat in a green locker
  for i, who in { "P1", "P3" } do local r = actor(who); local z = 14 + 3.6 * t + i * 2.4; put(r, O.X - 4.9 + i * 1.3, 3, z, O.X - 4.9 + i * 1.3, 60); gait(r, "walk", t, { ph = i * 0.3 }) end   -- the two kids, walking on
  local aim = W(-5.85, 4.3, 6.6)
  local p0 = W(-4.3, 4.35, 2.4); local p1 = p0 + (aim - p0) * 0.18
  return shotCam(p0, p1, aim, aim, u, T, 0.5), 36
end)

---------------------------------------------------------------- driver (same contract as V1Shots / S2Shots)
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
  for _, p in P3:GetChildren() do park(p) end
  local dr = SET.Room12Door; move(dr, home(dr))
  if s.mood == "corridor" then juiceHome() else benchHome() end
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureProps(); ensure3()
  OSCam.SKIP = { P, P3 }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  if not loaded then preFaces(); loaded = true end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  P.FX.Pulse.Brightness = 0; P.FX.Ring.Enabled = false; P.FX.Spikes.Enabled = false
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.mood)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()   -- leave the set as the other scenes expect it: blue lockers, bench and juice at home
  paint("blue"); benchHome(); juiceHome(); cam.CameraType = Enum.CameraType.Fixed
end
return M
