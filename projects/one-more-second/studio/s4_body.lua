---------------------------------------------------------------- scene 4: s23-s33, the street again (29.95-43.05 s, 393 frames)
-- Frame 0 = video frame 899 (29.95 s). Built after the V1 street helpers (build_s4.py lifts them out of v1_body.lua and
-- renames V1's clock to VCUTS): s27 IS the V1 moment (V1 time 0.92-1.95) seen one size wider, and s28 runs that clock
-- backward. Road z -15.7..8.3, kerb 8.3..8.9, grass strip to 11.4, pavement 11.4..17.4. Every lens looks toward -X or
-- +Z, so the car (from -X) is always FRAME RIGHT.
local CUTS = { 29.95, 31.04, 32.20, 33.51, 34.77, 35.80, 37.26, 38.13, 39.63, 41.31, 42.24, 43.05 }
local T0, END4 = CUTS[1], CUTS[#CUTS]
local function W(x, y, z) return O + V(x, y, z) end
local function seg(t, a, b) return clamp((t - a) / (b - a)) end
local function bump(t, c, w) return math.exp(-((t - c) / w) ^ 2) end
local function dirLerp(a, b, k)   -- turn from facing a to facing b the short way round
  local x, y = math.atan2(a.X, a.Z), math.atan2(b.X, b.Z)
  local w = x + ((y - x + math.pi) % (2 * math.pi) - math.pi) * k
  return V(math.sin(w), 0, math.cos(w))
end
local function story(T) return T - CUTS[5] + 0.92 end   -- V1's clock for the first run: s27 starts at V1 time 0.92
FACES.Eli_worry_talk = "rbxassetid://108895555088186"
FACES.Mia_talk = "rbxassetid://115989777435951"

---------------------------------------------------------------- scene 4's own props, added to the V1 ones (car, device, bag, ball)
local S4_V = 2
local function part(parent, name, size, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; if shape then p.Shape = shape end; p.Size = size; p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Parent = parent; return p
end
local function ensure4()
  ensureProps()
  local lp = P.Bag.Loop
  if not lp:GetAttribute("Rel0") then lp:SetAttribute("Rel0", P.Bag:GetPivot():ToObjectSpace(lp:GetPivot())) end   -- the loop's rest on the bag
  if P:GetAttribute("S4_V") == S4_V then return end
  for _, n in { "FX", "Key", "Rake1", "Rake2", "Pile" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
  local host = part(P, "FX", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); host.Transparency = 1
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(235, 242, 255); pl.Brightness = 0; pl.Range = 8; pl.Shadows = false; pl.Parent = host
  local bb = Instance.new("BillboardGui"); bb.Name = "Ring"; bb.Size = UDim2.fromScale(1, 1); bb.LightInfluence = 0; bb.Brightness = 2; bb.Parent = host
  local f = Instance.new("Frame"); f.Name = "Circle"; f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(0.5, 0.5); f.Size = UDim2.fromScale(0.92, 0.92); f.BackgroundTransparency = 1; f.Parent = bb
  local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0.5, 0); c.Parent = f
  local st = Instance.new("UIStroke"); st.Name = "Stroke"; st.Color = Color3.fromRGB(236, 244, 255); st.Thickness = 3; st.Parent = f
  local sp = Instance.new("BillboardGui"); sp.Name = "Spikes"; sp.Size = UDim2.fromScale(1.5, 1.5); sp.LightInfluence = 0; sp.Brightness = 3; sp.Parent = host
  local im = Instance.new("ImageLabel"); im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.Image = "rbxasset://textures/particles/sparkles_main.dds"; im.Parent = sp
  local key = SS.OMS_Kit.KeyTag114:Clone(); key.Name = "Key"
  for _, p in key:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  key.Parent = P
  for k = 1, 2 do   -- a rake: the pivot is the grip, the head 3.3 below it
    local r = Instance.new("Model"); r.Name = "Rake" .. k
    part(r, "Handle", V(0.16, 4.3, 0.16), Color3.fromRGB(170, 130, 84), Enum.Material.Wood).CFrame = CFrame.new(0, -1.15, 0)
    part(r, "Head", V(1.9, 0.12, 0.16), Color3.fromRGB(196, 60, 44), Enum.Material.Metal).CFrame = CFrame.new(0, -3.3, 0)
    for t = -4, 4 do part(r, "Tine", V(0.06, 0.5, 0.05), Color3.fromRGB(196, 60, 44), Enum.Material.Metal).CFrame = CFrame.new(t * 0.22, -3.55, 0) end
    r.WorldPivot = CFrame.new(); r.Parent = P
  end
  local pile = Instance.new("Model"); pile.Name = "Pile"
  local LC = { Color3.fromRGB(204, 96, 40), Color3.fromRGB(222, 150, 50), Color3.fromRGB(170, 60, 36), Color3.fromRGB(214, 120, 44), Color3.fromRGB(196, 78, 38) }
  for k = 1, 5 do
    local dm = 2.4 - k * 0.22
    part(pile, "Leaf", V(dm, dm, dm), LC[k], Enum.Material.Grass, Enum.PartType.Ball).CFrame = CFrame.new(math.cos(k * 2.4) * 0.8, dm * 0.22, math.sin(k * 2.4) * 0.8)
  end
  pile.WorldPivot = CFrame.new(); pile.Parent = P
  P:SetAttribute("S4_V", S4_V)
end

---------------------------------------------------------------- helpers: hands, the bag and its loop, the car, the device
local function handR(e) return (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function handL(e) return (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function bagCF(m, sw, away)
  local s = m:GetScale()
  return m.Torso.CFrame * CFrame.new(0, -0.2 * s, 0.5 * s + 0.44 * BAG_S) * CFrame.new(0, 1.2 * BAG_S, 0) * CFrame.Angles(-(sw or 0), away or 0, 0) * CFrame.new(0, -1.2 * BAG_S, 0)
end
local function loopTop(cf) return (cf * P.Bag.Loop:GetAttribute("Rel0") * CFrame.new(0, 0.66 * BAG_S, 0)).Position end
-- her bag on her back; H() = the hand that holds the loop (the loop points at it)
local function bag(m, sw, away, H)
  local b = P.Bag; used[b] = true
  after(function()
    local cf = bagCF(m, sw, away); b:PivotTo(cf)
    local lp = b.Loop; lp:PivotTo(cf * lp:GetAttribute("Rel0"))
    if H then
      local p = lp:GetPivot().Position; local up = (H() - p).Unit
      local right = cf.RightVector; local back = right:Cross(up).Unit; right = up:Cross(back).Unit
      lp:PivotTo(CFrame.fromMatrix(p, right, up, back))
    end
  end)
end
-- slide Mia (already put and posed) so the top of her loop meets Eli's right hand; k = 0..1 blends from her free run
local function hang(m, e, k, sw)
  solve(e); solve(m)
  local d = handR(e) - loopTop(bagCF(m, sw))
  m:PivotTo(m:GetPivot() + V(d.X, 0, d.Z) * k)
  solve(m)
end
local function carAt(nx, lz, T, brake, glow, spot)
  local c = P.Car; used[c] = true
  local cf = CFrame.lookAt(O + V(nx - 7.82, ROAD, lz), O + V(nx + 10, ROAD, lz)) * CFrame.new(0, 0, 4.35) * CFrame.Angles(-rad(2.8) * brake, 0, 0) * CFrame.new(0, 0, -4.35)
  c:PivotTo(cf)
  for _, q in c.Lamps:GetDescendants() do
    if q:IsA("BillboardGui") then q.Size = UDim2.fromScale(glow, glow) end
    if q:IsA("SpotLight") then q.Brightness = spot end
  end
  local roll = (nx + 50) / 1.08
  for _, w in c:GetChildren() do
    local rel = w:GetAttribute("Rel")
    if rel and w.Name:find("wheel") then w:PivotTo(cf * rel * CFrame.Angles(0, 0, -roll)) end
    if w.Name == "brake" then for _, p in w:GetDescendants() do if p:IsA("BasePart") then p.Material = brake > 0.5 and Enum.Material.Neon or Enum.Material.SmoothPlastic; p.Color = brake > 0.5 and Color3.fromRGB(255, 40, 30) or Color3.fromRGB(120, 16, 14) end end end
  end
  if not A:FindFirstChild("Driver") then local r = CAST.Driver:Clone(); r:ScaleTo(0.8); r.Name = "Driver"; r.Parent = A end
  local d = actor("Driver"); d:PivotTo(cf * CFrame.new(-1.4, 2.95, -0.35)); clip(d, "breathing_idle", T); hips(d, 90)
  pose(d, { RA = { 78, -6 }, LA = { 78, -6 }, RL = 90, LL = 90, BF = 4 + 20 * brake, HU = 6 + 10 * brake })
end
local function device(e, sq, snap)   -- gripped in his left fist, as in V1
  local dev = P.Device; used[dev] = true; local s = e:GetScale()
  after(function()
    local cf = e["Left Arm"].CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
    dev:PivotTo(cf)
    for _, c in dev:GetChildren() do
      local rel = c:GetAttribute("Rel")
      if rel then
        if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * sq))
        elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(120) * snap * (c.Name == "ring2" and -1 or 1)))
        else c:PivotTo(cf * rel) end
      end
    end
  end)
end
local function ballAt(p, rot) local b = P.Ball; used[b] = true; b:PivotTo(CFrame.new(O + p) * (rot or CFrame.identity)) end

---------------------------------------------------------------- the leaf rakers on the grass strip under the maple at x -33 (a dad and two kids)
local RK = V(-39.5, 0, 10.2)
local function rakeIn(k, r, reach)
  local rk = P["Rake" .. k]; used[rk] = true
  after(function()
    local s = r:GetScale(); local root = r.HumanoidRootPart.CFrame
    local h = (handR(r) + handL(r)) / 2
    local g = (root * CFrame.new(0, -3 * s, -reach)).Position
    local up = (h - g).Unit; local right = root.RightVector; local back = right:Cross(up).Unit; right = up:Cross(back).Unit
    rk:PivotTo(CFrame.fromMatrix(h, right, up, back))
  end)
end
local function rakers(T)
  local dad = actor("Neighbour3"); put(dad, O.X + RK.X, 3, RK.Z, O.X + RK.X + 10, RK.Z + 4)
  clip(dad, "breathing_idle", T); local sw = math.sin(T * 4.4)
  pose(dad, { BF = -14 + 4 * sw, RA = { 48 + 12 * sw, -16 }, LA = { 60 + 12 * sw, -16 }, HU = -14 })
  rakeIn(1, dad, 2.0 + 0.6 * sw)
  local k1 = actor("P7"); put(k1, O.X + RK.X - 2.6, 3, RK.Z + 0.5, O.X + RK.X + 4, RK.Z - 6)
  clip(k1, "breathing_idle", T); local s1 = math.sin(T * 5.6 + 1)
  pose(k1, { BF = -12 + 4 * s1, RA = { 46 + 12 * s1, -16 }, LA = { 58 + 12 * s1, -16 }, HU = -12 })
  rakeIn(2, k1, 1.6 + 0.5 * s1)
  local hop = math.abs(math.sin(T * 3.4))                       -- the small one jumps in the pile
  local k2 = actor("P8"); put(k2, O.X + RK.X + 2.9, 3, RK.Z - 0.2, O.X + RK.X + 12, RK.Z + 2, { dy = 1.1 * hop })
  clip(k2, "breathing_idle", T); pose(k2, { RA = { 40 + 110 * hop, 24 }, LA = { 40 + 110 * hop, 24 }, RL = 30 * hop, LL = -24 * hop })
  local pile = P.Pile; used[pile] = true
  pile:PivotTo(CFrame.new(O.X + RK.X + 2.9, ground(O.X + RK.X + 2.9, RK.Z - 0.2, 3), RK.Z - 0.2))
end

---------------------------------------------------------------- cameras, shot list
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local function ots(a, b, dist, off, lift)
  local d = V(b.X - a.X, 0, b.Z - a.Z).Unit
  return a - d * dist + V(-d.Z, 0, d.X) * off + V(0, lift or 0.3, 0)
end
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function said(T, spans) for _, s in spans do if T >= s[1] and T < s[2] and math.floor((T - s[1]) / 0.09) % 4 < 2 then return true end end return false end

-- s23 "Then my sister's ball" WIDE down the pavement from +X, pull 5%: Mia bounces the ball two steps ahead, Eli behind
-- turns the blue tag over in both hands; the last bounce lands on a slab edge and kicks toward the road
shot(1, "s23 her ball", function(t, u, d, T)
  world(T); street(story(T)); rakers(T)
  local mx = lerp(-13.9, -11.3, u)
  local by, held
  if t < 0.25 then by = 2.45 - 1.3 * (t / 0.25) ^ 2
  elseif t < 0.47 then by = 1.15 + 1.3 * (1 - (1 - (t - 0.25) / 0.22) ^ 2)
  elseif t < 0.70 then by = lerp(2.45, 3.2, ease((t - 0.47) / 0.23)); held = true
  elseif t < 0.88 then by = 3.2 - 2.05 * ((t - 0.70) / 0.18) ^ 2
  else by = 1.15 + 1.5 * math.sin((t - 0.88) / 0.21 * 2.2) end
  local kick = seg(t, 0.88, 1.09); local reach = ease(seg(t, 0.93, 1.07))
  local m = actor("Mia")
  put(m, O.X + mx, 3, 12.9, O.X + mx + 20, 12.9, { dy = 0.4 * math.sin(seg(t, 0.42, 0.66) * math.pi) })   -- the skip on the catch
  local up = clamp((by - 1.15) / 2.05)
  gait(m, "walk", T, { rate = 1.25, RA = { lerp(34, held and 112 or 62, up) * (1 - reach) + 20 * reach, 6 }, LA = { 12 + 62 * reach, 34 * reach } })
  pose(m, { HT = 46 * reach, HU = -8 * reach, BF = -10 * reach }, true)
  face(m, "Mia", ""); bag(m, rad(8) * math.sin(T * 9))
  ballAt(V(mx + 0.95 + 0.6 * kick, by, 13.45 - 2.9 * kick), CFrame.Angles(-t * 9, 0, t * 3))
  local e = actor("Eli"); local ex = mx - 2.9
  put(e, O.X + ex, 3, 15.3, O.X + ex + 20, 15.3)
  gait(e, "walk", T, { ph = 0.4, RA = { 54, -18 }, LA = { 52, -18 } })
  pose(e, { HU = -24 }, true); face(e, "Eli", "worry")
  local key = P.Key; used[key] = true
  after(function() key:PivotTo(CFrame.new((handR(e) + handL(e)) / 2 + V(0, 0.18, 0)) * e.HumanoidRootPart.CFrame.Rotation * CFrame.Angles(rad(-60) + T * 4.5, 0, 0)) end)
  local l = W(-12.7, 3.3, 14.0); local p0 = W(3.2, 4.0, 14.6)
  return shotCam(p0, p0 + (p0 - l).Unit * 0.8, l, l, u, T, 0.6), 40
end)

-- s24 "rolled into the road." FULL from the road, push 12%: the ball wobbles along the kerb, drops and rolls at the
-- lens; Mia spins after it (her bag swings), Eli's head comes up from the tag
shot(2, "s24 into the road", function(t, u, d, T)
  world(T); street(story(T)); rakers(T)
  local turn = ease(seg(t, 0.64, 0.9))
  local m = actor("Mia"); local f = dirLerp(V(1, 0, -0.3), V(0.2, 0, -1), turn)
  put(m, O.X - 10.9, 3, 12.9, O.X - 10.9 + f.X * 10, 12.9 + f.Z * 10)
  clip(m, "breathing_idle", T)
  pose(m, { LA = { 62 - 30 * turn, 30 }, RA = { 16 + 26 * turn, 10 }, HT = 52 * (1 - turn), BF = -12 * turn })
  face(m, "Mia", ""); local tt = math.max(t - 0.7, 0)
  bag(m, t > 0.7 and rad(30) * math.exp(-tt * 3) * math.sin(tt * 14) or 0)
  local look = ease(seg(t, 0.42, 0.62))
  local e = actor("Eli"); local ex = lerp(-14.0, -13.1, u)
  put(e, O.X + ex, 3, 14.3, O.X + ex + 20, 13.4)
  gait(e, "walk", T, { ph = 0.4, k = 0.8, RA = { 54 - 40 * look, -18 * (1 - look) }, LA = { 52 - 40 * look, -18 * (1 - look) } })
  pose(e, { HU = -24 + 28 * look, HT = -16 * look }, true); face(e, "Eli", look > 0.5 and "" or "worry")
  if look < 0.6 then
    local key = P.Key; used[key] = true
    after(function() key:PivotTo(CFrame.new((handR(e) + handL(e)) / 2 + V(0, 0.18, 0)) * e.HumanoidRootPart.CFrame.Rotation * CFrame.Angles(rad(-60), 0, 0)) end)
  end
  local c0, c1, c2 = V(-10.0, 0, 9.15), V(-9.4, 0, 8.45), V(-6.1, 0, 4.0)
  local bp = t < 0.28 and c0:Lerp(c1, t / 0.28) or c1:Lerp(c2, 1 - (1 - seg(t, 0.28, 1.12)) ^ 1.7)
  local yk = ground(O.X + c0.X, c0.Z, 3) + 0.55
  local y = lerp(yk, ROAD + 0.55, ease(seg(t, 0.25, 0.35))) + 0.22 * math.sin(seg(t, 0.35, 0.52) * math.pi) + (t < 0.28 and 0.04 * math.sin(t * 40) or 0)
  local dir = (c2 - c1).Unit; local dist = (c1 - c0).Magnitude * math.min(t / 0.28, 1) + (bp - c1).Magnitude * (t < 0.28 and 0 or 1)
  ballAt(V(bp.X, y, bp.Z), CFrame.fromAxisAngle(V(0, 1, 0):Cross(dir), dist / 0.55))
  local p0 = W(-4.4, ROAD + 3.6, -3.4); local l0, l1 = W(-9.2, 2.7, 10.2), W(-8.3, 2.2, 8.0)
  return shotCam(p0, p0 + (l1 - p0) * 0.12, l0, l1, u, T, 0.6), 38
end)

-- s25 "Leave it. I'll get it." MEDIUM over Mia's shoulder, push 9%: Eli's palm comes up, then to his own chest; he
-- steps to the kerb and looks up the road for cars, and she slips out of frame under his arm
local MQ, EA, EB = V(-10.8, 0, 12.7), V(-12.4, 0, 15.0), V(-12.1, 0, 13.7)
shot(3, "s25 leave it", function(t, u, d, T)
  world(T); street(story(T)); rakers(T)
  local step = seg(t, 0.68, 1.15); local ks = ease(step); local ep = EA:Lerp(EB, ks)
  local stop = ease(seg(t, 0, 0.13)); local push = ease(seg(t, 0.21, 0.3)); local own = ease(seg(t, 0.5, 0.62))
  local hitch = ease(seg(t, 0.7, 0.9)); local road = ease(seg(t, 1.02, 1.22))
  local RAv = { lerp(10, 80, stop) - 10 * push - 32 * own, lerp(0, 12, stop) - 46 * own }
  local LAv = { 8 + 52 * hitch, -20 * hitch }
  local e = actor("Eli")
  put(e, O.X + ep.X, 3, ep.Z, O.X + ep.X + 3, ep.Z - 10)
  gait(e, "walk", T, { k = 0.8 * ease(seg(step, 0, 0.25)) * (1 - ease(seg(step, 0.75, 1))), RA = RAv, LA = LAv }); pose(e, { HT = 70 * road, HU = lerp(-4, 4, road) }, true)   -- one driver for the whole shot: switching from the idle clip to the walk popped
  face(e, "Eli", said(T, { { 32.20, 32.62 }, { 32.77, 33.25 } }) and "worry_talk" or "worry")
  local duck = ease(seg(t, 0.98, 1.24))
  local m = actor("Mia"); local mf = dirLerp((EA - MQ).Unit, V(0.3, 0, -1), duck); local mp = MQ + V(1.9, 0, -1.2) * duck
  put(m, O.X + mp.X, 3, mp.Z, O.X + mp.X + mf.X * 10, mp.Z + mf.Z * 10, { dy = 0.16 * math.abs(math.sin(T * 9)) * (1 - duck) - 0.55 * math.sin(duck * math.pi) })
  clip(m, "breathing_idle", T)
  pose(m, { RA = { 72, -12 }, LA = { 72, -12 }, HU = 14 * (1 - duck), BF = -26 * math.sin(duck * math.pi) })
  face(m, "Mia", ""); bag(m, 0)
  solve(e)
  solve(m)
  local l = e.Head.Position + V(0, -0.25, 0)
  local p0 = ots(W(MQ.X, 0, MQ.Z) + V(0, m.Head.Position.Y, 0), W(EA.X, 0, EA.Z), 2.0, 1.75, 0.05)
  return shotCam(p0, p0 + (l - p0) * 0.09, l, l, u, T, 0.5), 38
end)

-- s26 "She was already running." FULL travelling ahead of her, side 35, gain 15%: full stride at frame 0, off the
-- pavement and over the kerb; behind her Eli's head snaps round and he goes; the car's light grows from frame right
local RA0, RB0, RC0 = V(-10.2, 0, 12.6), V(-8.3, 0, 10.6), V(-6.55, 0, 5.3)
local function runAt(k) return RA0:Lerp(RB0, k):Lerp(RB0:Lerp(RC0, k), k) end
shot(4, "s26 already running", function(t, u, d, T)
  world(T); street(story(T)); rakers(T)
  car(math.min(story(T), 0.9))
  local mp = runAt(u); local mt = (runAt(u + 0.02) - runAt(u - 0.02)).Unit
  local m = actor("Mia")
  local ya, yc = ground(O.X + RA0.X, RA0.Z, 3), ground(O.X + RC0.X, RC0.Z, 3)
  put(m, O.X + mp.X, 3, mp.Z, O.X + mp.X + mt.X * 10, mp.Z + mt.Z * 10, { y = lerp(ya, yc, ease(seg(11.8 - mp.Z, 0, 4.0))) })   -- the raycast stepped at each kerb edge: pops
  gait(m, "run", T, { ph = 0.15 }); face(m, "Mia", ""); bag(m, rad(10) * math.sin(T * 16))
  ballAt(V(-6.1 + 0.5 * u, ROAD + 0.55, 4.0 - 0.3 * u), CFrame.Angles(-T * 2, 0, T))
  local seen = ease(seg(t, 0.56, 0.68)); local go = seg(t, 0.78, 1.26)
  local e = actor("Eli"); local ep = EB:Lerp(V(-11.3, 0, 12.9), go * go)
  local ef = dirLerp(V(0.25, 0, -1), V(0.91, 0, -0.42), ease(seg(t, 0.7, 0.9)))
  put(e, O.X + ep.X, 3, ep.Z, O.X + ep.X + ef.X * 10, ep.Z + ef.Z * 10)
  local rel = 1 - ease(seg(t, 0.68, 0.78))
  if go > 0 then gait(e, "run", T, { ph = 0.05, lean = 4, k = ease(seg(go, 0, 0.5)) })
  else gait(e, "walk", T, { k = 0, RA = { (12 + 30 * seen) * rel, 8 * rel }, LA = { 60 * rel, -20 * rel } }); pose(e, { HT = lerp(70, -38, seen) * rel, BF = -8 * seen * rel }, true) end
  face(e, "Eli", seen > 0.5 and "alarm" or "worry")
  local db = (RC0 - RA0).Unit; local side = V(-db.Z, 0, db.X)
  local o = (db * math.cos(rad(35)) + side * math.sin(rad(35))).Unit
  local p = W(mp.X, ROAD + 3.6, mp.Z) + o * lerp(7.6, 6.4, u)
  local l = W(mp.X, 3.35, mp.Z) + mt * 0.5
  return OSCam.handheld(CFrame.lookAt(p, l), T, 0.8), 38
end)

-- s27 "Brakes. Headlights." WIDE from the road, push 8%: the V1 moment on its own marks (wheels lock on frame 0, her
-- last stride, the lamps find her on "Headlights", Eli leaves the kerb), one size wider than s1
shot(5, "s27 brakes", function(t, u, d, T)
  local T1 = math.min(0.92 + t, 1.945)
  world(T); car(T1); mia(T1); eli(T1); street(T1)
  local p0 = W(-3.4, ROAD + 3.4, -12.2); local l0, l1 = W(-8.0, ROAD + 3.0, 5.4), W(-8.4, ROAD + 2.9, 4.8)
  return shotCam(p0, p0 + (l1 - p0) * 0.08, l0, l1, u, T, 0.8) * CFrame.Angles(0, 0, rad(1.5)), 40
end)

-- s28 "Click. This time," INSERT at his waist, push 9%, Eli frame right: the plunger goes down, the world stops, then
-- runs BACKWARD behind him (the beam slides off, the ball hops up the kerb, Mia runs backward past his arm to the
-- pavement) while he takes two real steps back up over the kerb and opens his right hand for her
local S0, S1 = V(-8.65, 0, 8.2), V(-8.75, 0, 10.6)
shot(6, "s28 click", function(t, u, d, T)
  local rev = ease(seg(t, 0.4, 1.2)); local fwd = seg(t, 1.2, 1.46)
  local Tw = t < 1.2 and lerp(1.94, -0.22, rev) or (-0.22 + 0.24 * fwd)
  world(50 + Tw)
  carAt(lerp(-24, -80, rev) + 5 * fwd, LANE, T, rev < 0.1 and 1 or 0, 2.2, 3)
  local m = mia(Tw); m:PivotTo(m:GetPivot() + V(1.0 * rev, 0, 0))   -- back up her own line, a little wide of him: she shows beside his shoulder
  street(Tw)
  local back = seg(t, 0.5, 0.95); local kb = ease(back)
  local ep = S0:Lerp(S1, kb)
  local y0, y1 = ground(O.X + S0.X, S0.Z, 3), ground(O.X + S1.X, S1.Z, 3)
  local e = actor("Eli")
  put(e, O.X + ep.X, 3, ep.Z, O.X + ep.X + lerp(4.5, 2.2, kb), ep.Z - 10, { y = lerp(y0, y1, ease(seg(back, 0.15, 0.6))) })
  local sq = ease(seg(t, 0, 0.1)) * (1 - ease(seg(t, 0.2, 0.32))); local snap = ease(seg(t, 0.1, 0.2))
  local low = ease(seg(t, 0.45, 0.8)); local open = ease(seg(t, 0.98, 1.12))
  local RAv = { 10 + 52 * open, 26 * open }; local LAv = { lerp(46, 18, low), lerp(-20, -4, low) }
  gait(e, "walk", -t * 1.6, { k = 0.8 * ease(seg(back, 0, 0.25)) * (1 - ease(seg(back, 0.75, 1))), RA = RAv, LA = LAv }); pose(e, { HU = lerp(-22, 0, kb), HT = -24 * open }, true)
  face(e, "Eli", t < 0.3 and "alarm" or (t < 1.0 and "worry" or "strain"))
  device(e, sq, snap)
  after(function()
    local h = P.FX; used[h] = true; h.CFrame = CFrame.new(P.Device:GetPivot().Position)
    local a = seg(t, 0.07, 0.11) * (1 - seg(t, 0.11, 0.5)); local ring = seg(t, 0.11, 0.62)
    h.Pulse.Brightness = 6 * a; h.Pulse.Range = 6 + 8 * a
    h.Ring.Enabled = ring > 0 and ring < 1; h.Ring.Size = UDim2.fromScale(0.6 + 7 * ring, 0.6 + 7 * ring); h.Ring.Circle.Stroke.Transparency = 0.15 + 0.85 * ring
    h.Spikes.Enabled = t >= 0.1 and t < 0.134
  end)
  local p0, p1 = W(-7.9, ROAD + 3.5, 3.0), W(-8.1, ROAD + 3.7, 5.2)
  local l0, l1 = W(-7.7, 3.8, 8.2), W(-7.6, 4.05, 10.6)
  return shotCam(p0, p1, l0, l1, u, T, 0.5), 38
end)

-- s29 "I caught her backpack" FULL from the road and above (side-on hid his face and the loop behind her), push 12%: she runs past his right shoulder, his hand is on the
-- orange loop at 0.12 s, it snaps straight, her shoulders jerk back while her feet keep going, he leans against her
-- weight and she swings in on the loop
local function grabX(z) return -7.05 + 0.17 * (z - 9.5) end
shot(7, "s29 caught", function(t, u, d, T)
  world(T); street(math.min(0.15 + t, 0.99))
  local arm = ease(seg(t, 0, 0.11)); local drag = ease(seg(t, 0.12, 0.27)); local haul = ease(seg(t, 0.5, 0.84))
  local jerk = ease(seg(t, 0.24, 0.36)); local swing = ease(seg(t, 0.62, 0.86))
  local e = actor("Eli"); local ez = S1.Z - 0.4 * drag + 0.55 * haul
  put(e, O.X + S1.X, 3, ez, O.X + S1.X + 2.2, ez - 10)
  clip(e, "breathing_idle", T)
  pose(e, { RA = { lerp(lerp(18, 66, arm), 84, drag) - 16 * haul, lerp(8, 20, arm) - 24 * haul }, LA = { -18 + 30 * haul, 12 },
    BF = -14 * drag + 26 * haul, RL = 22 * drag - 30 * haul, LL = -20 * drag + 16 * haul, HU = -8, HT = -20 })
  face(e, "Eli", "strain")
  local m = actor("Mia"); local zf = 10.95 - 1.61 * (1 - (1 - clamp(t / 0.2)) ^ 2)
  local f = dirLerp(V(0.12, 0, -1), V(-0.55, 0, -0.84), swing)
  put(m, O.X + grabX(zf), 3, zf, O.X + grabX(zf) + f.X * 10, zf + f.Z * 10)
  if t < 0.24 then gait(m, "run", T, { ph = 0.15, k = 1 - ease(seg(t, 0.08, 0.24)), RA = { 30, 30 }, LA = { 30, 30 } })
  else gait(m, "run", T, { k = 0 }); pose(m, { BF = 26 * jerk - 14 * swing, RL = 46 * jerk * (1 - swing), LL = 30 * jerk * (1 - swing),
    RA = { 30 + 70 * jerk - 40 * swing, 30 }, LA = { 30 + 60 * jerk - 30 * swing, 30 }, HU = 12 * jerk }) end
  face(m, "Mia", t > 0.27 and "scared" or "")
  local k = ease(seg(t, 0.07, 0.15)); local sw = rad(18) * jerk * (1 - swing)
  hang(m, e, k, sw)
  bag(m, sw, 0, k > 0.5 and function() return handR(e) end or nil)
  local l = W(-7.9, 3.3, 11.0); local p0 = W(-5.0, 7.6, 5.2)   -- high from the road: his face, his arm and the loop over her head
  return shotCam(p0, p0 + (l - p0) * 0.12, l, l, u, T, 0.7), 38
end)

-- where the catch leaves them: Eli holds the loop at arm's length, Mia hangs on it facing the road
local function held(T, ez, RAv, eliPose, miaPose, mf, sw)
  local e = actor("Eli"); put(e, O.X + S1.X, 3, ez, O.X + S1.X + 2.2, ez - 10)
  clip(e, "breathing_idle", T); eliPose.RA = RAv; pose(e, eliPose)
  local m = actor("Mia"); put(m, O.X + S1.X + 0.4, 3, ez - 2.0, O.X + S1.X + 0.4 + mf.X * 10, ez - 2.0 + mf.Z * 10)
  clip(m, "breathing_idle", T); pose(m, miaPose)
  hang(m, e, 1, sw or 0)
  bag(m, sw or 0, 0, function() return handR(e) end)
  return e, m
end

-- s30 "before she stepped off the curb." WIDE down the kerb from +X, pull 5%: her foot is out over the gutter, he
-- throws his weight back, the foot comes back, the car tears through where she would be (it does not brake), and they
-- stumble two steps back together
shot(8, "s30 before the curb", function(t, u, d, T)
  world(T); street(1.02 + t)
  carAt(-7 + 45 * (t - 0.64), LANE, T, 0, 2.2, 7)
  local throw = ease(seg(t, 0.25, 0.5)); local stum = ease(seg(t, 1.0, 1.5)); local foot = ease(seg(t, 0, 0.12)) * (1 - ease(seg(t, 0.3, 0.5)))
  local watch = lerp(55 * ease(seg(t, 0.2, 0.4)), -60, ease(seg(t, 0.6, 0.8)))          -- his head follows the car through
  local e, m = held(T, S1.Z + 0.55 + 0.5 * throw + 1.1 * stum, { 68 - 6 * throw, -4 },
    { LA = { 12 + 34 * throw, 14 }, BF = 12 + 14 * throw - 12 * stum, RL = -30 * throw * (1 - stum) + 14 * math.sin(stum * math.pi * 2), LL = 16 * throw * (1 - stum) - 14 * math.sin(stum * math.pi * 2), HU = -4, HT = watch },
    { RL = 56 * foot, BF = 18 - 8 * stum, RA = { 50 + 40 * foot, 40 }, LA = { 46 + 30 * foot, 40 }, HT = 40 * ease(seg(t, 0.5, 0.7)), HU = 6 },
    V(-0.55, 0, -0.84), rad(10) * (1 - stum))
  face(e, "Eli", "alarm"); face(m, "Mia", "scared")
  local l = W(-8.4, 3.4, 9.2); local p0 = W(3.0, 4.0, 12.0)
  return shotCam(p0, p0 + (p0 - l).Unit * 0.7, l, l, u, T, 0.7), 40
end)

-- s31 "You can let go now," she said. MEDIUM from the road in front of her, Eli behind holding the loop, push 14% with a slide: she looks up at him over her shoulder,
-- tugs her own strap twice, looks at his hand, back at his face, and takes a small polite step to the end of the loop
local EZ = S1.Z + 2.15
shot(9, "s31 let go", function(t, u, d, T)
  world(T); street(3 + t)
  local tug = math.max(bump(t, 0.13, 0.07), bump(t, 0.34, 0.07)); local toHand = ease(seg(t, 0.55, 0.7)) * (1 - ease(seg(t, 0.9, 1.05)))
  local stepOut = ease(seg(t, 1.15, 1.5))
  local e, m = held(T, EZ, { 70 + 6 * tug + 8 * stepOut, 4 },
    { LA = { 10, 10 }, BF = 6 - 6 * tug, HU = -10 },
    { HT = 64 - 16 * toHand, HU = lerp(16, -6, toHand), BT = 22, BF = -10 * tug, LA = { 66 + 10 * tug, -32 }, RA = { 14, 10 } },
    V(-0.7, 0, -0.7).Unit)
  face(e, "Eli", "alarm"); face(m, "Mia", said(T, { { 39.63, 40.34 } }) and "talk" or "")
  local l = m.Head.Position + V(0, -0.1, 0)
  local p0 = l + V(-2.6, 0.35, -3.6); local p1 = p0 + (l - p0) * 0.14 + V(0.9, 0, 0)
  return shotCam(p0, p1, l, l + V(0.25, 0.25, 0.4), u, T, 0.7), 38
end)

-- s32 "I'd forgotten I was still" INSERT held: his hand low in the frame, locked in the orange loop, the sleeve
-- shaking; his face above finds the hand and looks at it like someone else's
shot(10, "s32 still", function(t, u, d, T)
  world(T); street(5 + t)
  local find = ease(seg(t, 0.0, 0.2)); local trem = seg(t, 0.3, 0.7) * (1 - seg(t, 0.7, 0.9)); local tugs = bump(t, 0.5, 0.08)
  local e, m = held(T, EZ, { 78 + 1.6 * math.sin(T * 41) * trem + 5 * tugs, 4 + 1.2 * math.sin(T * 33) * trem },
    { LA = { 10, 10 }, BF = 6, HU = lerp(-6, -30, find), HT = -26 * find },
    { HT = 20, BT = 22, BF = -8 * tugs, LA = { 66, -32 }, RA = { 14, 10 } },
    V(-0.7, 0, -0.7).Unit)
  face(e, "Eli", t < 0.74 and "alarm" or "worry"); face(m, "Mia", "")
  local h = handR(e); local l = (h + e.Head.Position) / 2 + V(0, -0.1, 0)
  local p0 = h + V(2.7, -0.3, 0.5)
  return shotCam(p0, p0 + (l - p0) * 0.03, l, l, u, T, 0.4), 36
end)

-- s33 "holding on." MEDIUM pair, held: his hand springs open, the loop drops and swings, he breathes out and a laugh
-- gets out of him; she hitches her bag and looks up at him
shot(11, "s33 holding on", function(t, u, d, T)
  world(T); street(6 + t)
  local open = ease(seg(t, 0.0, 0.14)); local breath = ease(seg(t, 0.2, 0.4)); local laugh = seg(t, 0.5, 0.81)
  local wipe = ease(seg(t, 0.52, 0.72))
  local e, m = held(T, EZ, { 78, 4 }, { LA = { 10, 10 }, BF = 6, HU = -30, HT = -26 }, { HT = 20, BT = 22, LA = { 66, -32 }, RA = { 14, 10 } }, V(-0.7, 0, -0.7).Unit)
  -- she stays where the loop held her; both are posed again for this beat
  local mcf = m:GetPivot(); table.clear(AFTER)
  e = actor("Eli"); put(e, O.X + S1.X, 3, EZ, O.X + S1.X + 2.2, EZ - 10); clip(e, "breathing_idle", T)
  pose(e, { RA = { lerp(78, 12, open) + 118 * wipe, 4 - 30 * wipe }, LA = { 10, 10 }, BF = lerp(6, -5, breath) + 3 * math.sin(T * 24) * laugh, HU = lerp(-30, -8, breath), HT = lerp(-26, -14, breath) })
  face(e, "Eli", t < 0.3 and "worry" or (t < 0.5 and "smile" or "grin"))
  m = actor("Mia"); local turnM = ease(seg(t, 0.2, 0.55))
  local mf = dirLerp(V(-0.7, 0, -0.7).Unit, V(0.25, 0, -1), turnM)
  m:PivotTo(CFrame.lookAt(mcf.Position, mcf.Position + mf)); clip(m, "breathing_idle", T)
  pose(m, { HU = 14 * turnM, HT = 50 * turnM, LA = { 66, -32 }, RA = { 14 + 50 * bump(t, 0.4, 0.12), -20 * bump(t, 0.4, 0.12) } })
  face(m, "Mia", "")
  bag(m, rad(24) * math.exp(-t * 5) * math.sin(t * 18), 0, t < 0.05 and function() return handR(e) end or nil)
  solve(e); solve(m)
  local mid = (e.Head.Position + m.Head.Position) / 2
  local l = V(mid.X, O.Y + 4.0, mid.Z); local p0 = l + V(-0.6, 0.2, -5.6)
  return shotCam(p0, p0 + (l - p0) * 0.03, l, l, u, T, 0.4), 38
end)

---------------------------------------------------------------- driver (the recorder: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor((END4 - T0) * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor((s.t0 - T0) * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local function loopRest() local lp = P.Bag.Loop; lp:PivotTo(P.Bag:GetPivot() * lp:GetAttribute("Rel0")) end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  loopRest()
  for _, p in P:GetChildren() do park(p) end
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensure4()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("mapledusk")
  if not loaded then
    preFaces(); loaded = true
    for _, n in { "ShotProps", "ShotProps3" } do local fo = workspace:FindFirstChild(n)
      if fo then for _, p in fo:GetChildren() do if p:IsA("PVInstance") and not p:GetAttribute("Keep") then park(p) end end end end
  end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  P.FX.Pulse.Brightness = 0; P.FX.Ring.Enabled = false; P.FX.Spikes.Enabled = false
  local pl = P.Device:FindFirstChild("Pulse", true); if pl then pl.Brightness = 0 end
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=mapledusk", i, s.name:match("^%S+"))
end
-- debug: how far his right hand is from the top of her loop at frame i (held shots: about 0)
function M.gap(i)
  M.frame(i)
  local e = A:FindFirstChild("Eli"); local d = P.Bag.Loop:GetPivot().Position - handR(e)
  return string.format("hand to loop foot %.2f (up %.2f)", d.Magnitude, -d.Y)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() loopRest(); cam.CameraType = Enum.CameraType.Fixed end
return M
