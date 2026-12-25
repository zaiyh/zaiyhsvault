---------------------------------------------------------------- V1: shots s1-s7 (projects/streetlight/shots.md, plan_yes 2026-12-24), 30 fps
-- Cuts = each row's first word in words.json: s1 0 ("In"), s2 2.11 ("over"), s3 3.97 ("Tonight,"), s4 4.93 ("went"),
-- s5 6.08 ("Only"), s6 7.50 ("Me"), s7 8.38 ("It"), end 9.69 ("Mum" = s8).
-- The door of number 7 on Lamp Street at night. PLAN coordinates everywhere (x east, z north; Wp turns them into world).
-- Marks: door (-16.1, 153.3); their lamp Lamp_7 (-10, 147.2); garden wall along x = -8; the road is x -7..7.
local FPS = 30
local CUTS = { 0, 2.11, 3.97, 4.93, 6.08, 7.50, 8.38, 9.69 }
local END = CUTS[#CUTS]
local SL_V = 4
local G = 9.2                                   -- the road at number 7; their garden path lies at 8.0-8.6, the door step at 8.45
local WK = workspace.Wickham
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local Move = require(SS.SLMove:Clone())
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}
local function after(f) AFTER[#AFTER + 1] = f end
local function face(r, who, emo)   -- who = the head's owner (Eli for the boy, Mom for Mum); a missing key puts the drawn face back
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT, HOP
-- stand an actor at plan (x, z) facing the plan angle a (degrees: 0 = east, 90 = north), feet on whatever is under them
local function stand(who, x, z, a, y)   -- y = the height of the feet when the ground under them steps (door step, threshold)
  local r = actor(who); local c, s = math.cos(rad(a)), math.sin(rad(a))
  put(r, 52000 - x, 15, z, 52000 - (x + c * 10), z + s * 10, y and { y = y } or nil); return r
end
local function ang(x, z, tx, tz) return math.deg(math.atan2(tz - z, tx - x)) end
local function alerp(a, b, k) local d = (b - a + 180) % 360 - 180; return a + d * k end   -- the short way round

---------------------------------------------------------------- their lamp: stutters, dips on "dies", shakes on "ours", flashes and dies on "out"
local LAMP = WK.Lamps.Lamp_7
local LX, LZ, LY = -10, 147.2, 21.3
local T_FLASH, T_DEAD = CUTS[4] + 0.35, CUTS[4] + 0.45
local function lampF(T)
  if T >= T_DEAD then local k = (T - T_DEAD) / 0.13; return k >= 1 and 0 or 1.9 * (1 - k) ^ 1.6 end   -- dies over four frames like a filament (a one-frame cut to black is a whole-frame jump)
  if T >= T_FLASH then return lerp(1, 1.9, clamp((T - T_FLASH) / 0.05)) end
  local f = 1
  if T < 0.2 then f = 0.3 + 0.7 * (T / 0.2) end                                         -- frame 0: already stuttering
  local function dip(t0, len, low) if T >= t0 and T < t0 + len then local k = (T - t0) / len; f = math.min(f, lerp(low, 1, math.abs(k * 2 - 1) ^ 2)) end end
  dip(0.55, 0.14, 0.45); dip(1.6, 0.12, 0.5); dip(CUTS[2] + 0.5, 0.2, 0.35); dip(CUTS[2] + 1.3, 0.42, 0.2)   -- s2: dips on 'house', longer on 'dies'
  -- the buzz (plan row s2: 'the lamp buzzes and dims on the word'): a small fast flutter from the first third of a second,
  -- growing through s2 into the shaking of s3, so the light on the two of them is never still. Without it the pair
  -- stood in a steady pool between two dips and s2 measured 3.0 of motion against Old Souls' 5.5 (video_check 66%)
  if T >= 0.3 and T < CUTS[3] then
    local a = T < CUTS[2] and 0.08 or lerp(0.12, 0.22, (T - CUTS[2]) / (CUTS[3] - CUTS[2]))
    f = f * (1 - a * clamp(0.5 + math.noise(T * 23, 7.7)))
  end
  if T >= CUTS[3] then f = f * (0.66 + 0.68 * math.noise(T * 19, 4.2)) end                 -- s3: shaking fast
  return math.clamp(f, 0.08, 1.2)
end
local function lamp(T)
  local f = lampF(T)
  local key = P:FindFirstChild("Key7")
  if not key then   -- the pool their lamp throws on the two of them: the only light that is theirs
    key = Instance.new("Part"); key.Name = "Key7"; key.Size = V(0.2, 0.2, 0.2); key.Transparency = 1; key.Anchored = true; key.CanCollide = false; key.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 84; l.Range = 34; l.Color = Color3.fromRGB(255, 212, 164); l.Shadows = true; l.Parent = key
    key.CFrame = CFrame.lookAt(Wp(LX, LZ, LY - 0.9), Wp(-12.4, 152.4, 10.4)); key.Parent = P
  end
  local wide = T >= CUTS[4] and 1.6 or 1                                                 -- s4, seen from across the road: the pool has to read on the house front
  -- 8 on the house front in s4 (as before). 3.2 on the two of them in s1-s3: at 5, with the street lamps already taken
  -- down to 0.72, Mum's face (she stands nearer the lamp head) graded to near-white in s2 and s3 (luma 0.9, 2026-12-25)
  key.SpotLight.Brightness = (T >= CUTS[4] and 8 or 3.2) * f; key.SpotLight.Enabled = f > 0.02; used[key] = true
  for _, d in LAMP:GetDescendants() do
    if d:IsA("Light") then
      local b = d:GetAttribute("B0"); if not b then b = d.Brightness; d:SetAttribute("B0", b) end
      d.Brightness = b * f * 1.5 * wide; d.Enabled = f > 0.02
    elseif d:IsA("BasePart") and (d.Name == "Glass" or d.Name == "Glow") then
      local c = d:GetAttribute("C0"); if not c then c = d.Color; d:SetAttribute("C0", c); d:SetAttribute("M0", d.Material.Name) end
      d.Color = Color3.fromRGB(26, 26, 30):Lerp(c, math.min(f, 1)); d.Material = f > 0.12 and Enum.Material[d:GetAttribute("M0") or "Neon"] or Enum.Material.Glass
    end
  end
  -- 'Pop': a curl of smoke off the lamp head
  for i = 1, 4 do
    local n = "Smoke" .. i; local q = P:FindFirstChild(n)
    if not q then q = Instance.new("Part"); q.Name = n; q.Shape = Enum.PartType.Ball; q.Material = Enum.Material.SmoothPlastic; q.Color = Color3.fromRGB(150, 150, 156); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CastShadow = false; q.Parent = P end
    local tt = T - T_DEAD - 0.1 - i * 0.09
    if tt > 0 then
      q.Size = V(1, 1, 1) * (0.5 + 0.9 * tt); q.Transparency = math.min(0.95, 0.45 + 0.5 * tt)
      q.Position = Wp(LX + 0.4 * math.sin(tt * 2.2 + i), LZ + 0.3 * math.cos(tt * 1.7 + i * 2), LY + 2.2 + 1.9 * tt); used[q] = true
    else park(q) end
  end
  return f
end

---------------------------------------------------------------- the door of number 7 and the light behind it
local DOORPARTS = {}
for _, d in WK.Buildings.H7_Boy:GetDescendants() do
  if d:IsA("BasePart") and (d.Name == "Door" or d.Name == "Panel" or d.Name == "Knob") then
    local x, z = 52000 - d.Position.X, d.Position.Z
    -- the front door only. A run that stopped with the door open leaves the leaf outside this box: the Rest stamp finds it
    if d:GetAttribute("Rest") or (x > -17.5 and x < -15.3 and z > 150.5 and z < 156) then DOORPARTS[#DOORPARTS + 1] = d end
  end
end
local T_OPEN = CUTS[5] + 0.3
local function door(T)
  local k = ease((T - T_OPEN) / 0.35)
  local hinge = Wp(-16.05, 151.7, 0)
  local turn = CFrame.new(hinge) * CFrame.Angles(0, rad(100) * k, 0) * CFrame.new(-hinge)
  for _, d in DOORPARTS do
    local rest = d:GetAttribute("Rest"); if not rest then rest = d.CFrame; d:SetAttribute("Rest", rest) end
    d.CFrame = turn * rest
  end
  local s = P:FindFirstChild("Spill")
  if not s then
    s = Instance.new("Part"); s.Name = "Spill"; s.Size = V(0.2, 0.2, 0.2); s.Transparency = 1; s.Anchored = true; s.CanCollide = false; s.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 70; l.Color = Color3.fromRGB(255, 206, 150); l.Range = 22; l.Shadows = true; l.Parent = s; s.Parent = P
  end
  s.CFrame = CFrame.lookAt(Wp(-18.6, 153.3, 12.6), Wp(-12, 153.3, 10.4)); s.SpotLight.Brightness = 4.5 * k; used[s] = true
  return k
end

---------------------------------------------------------------- the boy and Mum
local B0, B1 = V(-11.6, 0, 152.5), V(-12.1, 0, 152.5)      -- he is pulled half a step back
local M0, M_DOOR, M_IN = V(-12.96, 0, 153.76), V(-14.3, 0, 153.9), V(-15.9, 0, 154.1)
local Y_STEP, Y_SILL = 8.45, 9.4                      -- the door step and the threshold (the house stands on a stone base)
local GM0
local T_PULL = CUTS[2] + 1.6                        -- s2: she pulls him half a step back
local T_GO = CUTS[4] + 0.55                         -- after the pop she turns for the door
local T_STEP = CUTS[5] + 0.8                        -- s5: she steps in
local T_TURN = CUTS[5] + 0.95                       -- and looks back up at the lamp from the doorway
local function boy(T)
  local p = B0:Lerp(B1, ease((T - T_PULL) / 0.3))
  local aL = ang(p.X, p.Z, LX, LZ); local aM = ang(p.X, p.Z, M_IN.X, M_IN.Z)
  -- s6: he turns from the dead lamp to her. His HEAD leads over 19 frames and his shoulders follow a little (the
  -- first take turned his whole body 105 degrees in 9 frames: six whole-frame jumps in video_check)
  local turn = ease((T - (CUTS[6] + 0.04)) / 0.62); local turnB = ease((T - (CUTS[6] + 0.14)) / 0.62)
  local b = stand("Boy", p.X, p.Z, alerp(aL, aM, 0.3 * turnB))
  clip(b, "breathing_idle", T)
  local up = 16 + 8 * ease((T - 1.6) / 0.3) + 6 * ease((T - (CUTS[3] + 0.3)) / 0.12)        -- eyes up at the lamp, further on 'ours'
  local flinch = ease((T - T_FLASH) / 0.08) * (1 - ease((T - T_FLASH - 0.5) / 0.4))
  local sleeve = ease((T - (CUTS[3] + 0.6)) / 0.16) * (1 - ease((T - T_GO) / 0.3))             -- his hand finds her sleeve
  pose(b, { HU = up * (1 - turn) + 2 * turn - 6 * flinch, HT = -70 * turn, BF = 4 * flinch,
    RA = { 6 - 41 * sleeve + 16 * flinch, 4 + 2 * sleeve }, LA = { 6 + 14 * flinch, 4 } })
  local emo = "worry"
  if T >= CUTS[2] + 1.3 then emo = "dread" end
  if T >= T_FLASH and T < CUTS[5] then emo = "alarm" end
  if T >= CUTS[6] then emo = "worry" end
  face(b, "Eli", emo)
  return b
end
local function mum(T)
  local go = ease((T - T_GO) / (CUTS[5] - 0.05 - T_GO)); local step = clamp((T - T_STEP) / 0.4)
  local p = (M0 + (B1 - B0) * ease((T - T_PULL) / 0.3)):Lerp(M_DOOR, go)
  p = p:Lerp(M_IN, ease((step - 0.3) / 0.7))   -- up first, then in
  GM0 = GM0 or ground(52000 - M0.X, M0.Z, 15)
  local y = lerp(lerp(GM0, Y_STEP, ease(go * 1.3)), Y_SILL, ease(step * 1.6))
  local aL = ang(p.X, p.Z, LX, LZ)
  local a = alerp(alerp(aL, 180, ease((T - T_GO) / 0.4)), aL, ease((T - T_TURN) / 0.42))
  local m = stand("Mum", p.X, p.Z, a, y)
  local walking = (go > 0 and go < 1)
  if walking then gait(m, "walk", T, { armK = 0.3 }) else clip(m, "breathing_idle", T + 0.4) end
  local lift = math.sin(math.pi * clamp(step * 1.25))                                           -- the leading leg lifts onto the threshold
  local hand = ease((T - (CUTS[2] + 0.9)) / 0.14) * (1 - ease((T - T_GO) / 0.25))               -- s2: her hand takes his arm from behind
  local push = ease((T - (CUTS[5] - 0.15)) / 0.2) * (1 - ease((T - T_STEP) / 0.25))             -- s5: she pushes the door open
  local grip = ease((T - (CUTS[7] + 0.9)) / 0.22)                                                -- s7: her hand closes on the door frame
  local up = (14 + 8 * ease((T - (CUTS[3] + 0.3)) / 0.12)) * (1 - ease((T - T_GO) / 0.3)) + 20 * ease((T - T_TURN - 0.2) / 0.3)
  -- s7, plan row: 'her eyes stay on the lamp; she swallows': the chin dips and comes back at 0.25 s, and her chest lifts on a held breath
  local swallow = ease((T - (CUTS[7] + 0.2)) / 0.1) * (1 - ease((T - (CUTS[7] + 0.33)) / 0.17))
  local breath = ease((T - (CUTS[7] + 0.45)) / 0.5)
  up = up - 5 * swallow
  pose(m, { HU = up, RA = { 8 + 54 * hand, 4 - 39 * hand }, LA = { 6 + 78 * push - 40 * grip, 4 - 42 * grip }, BF = 3 * hand + 5 * push - 2.5 * breath, RL = (not walking) and 46 * lift or nil, LL = (not walking) and -8 * lift or nil }, walking)
  local emo = "worried2"
  if T >= CUTS[7] + 0.8 then emo = "sad2" end
  face(m, "Mom", emo)
  return m
end

---------------------------------------------------------------- the street: nobody stands idle
local function street(T)
  local list = {}
  local c = actor("Carter")                                           -- walks home up the road and touches his cap to a lamp
  local z = 144 + 3.6 * T                                             -- he passes their lamp (z 147.2) as he touches his cap; 3 studs nearer the lens than the first take, still a wide (0.26 of the frame's height at the shot's middle)
  put(c, 52000 + 3, 15, z, 52000 + 3, z + 30)
  gait(c, "walk", T)
  local cap = ease((T - 0.9) / 0.14) * (1 - ease((T - 1.45) / 0.2))
  if cap > 0 then pose(c, { RA = { 20 + 120 * cap, 10 * cap }, HT = 30 * cap }, true) end
  list[#list + 1] = c
  for i, n in { "LaneKid1", "LaneKid2" } do                              -- two kids run down the road through the nearest pool
    local k = actor(n); local kz = 157 + i * 2.4 - 7.0 * T; local kx = -1.2 + i * 1.8   -- plan row s1: 'the two kids run through the nearest pool'. 9 studs nearer than the first take (which ended 33 studs off, the shot's last third its stillest); they end 18 studs from the lens, a quarter of the frame's height
    put(k, 52000 - kx, 15, kz, 52000 - kx, kz - 30); gait(k, "run", T, { ph = i * 0.37 }); list[#list + 1] = k
  end
  return list
end

---------------------------------------------------------------- cameras: recipe numbers from shots.md; paths fixed by hand around the real garden wall and gate
local function shotCam(p0, p1, l0, l1, u, T, amp, roll)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)) * CFrame.Angles(0, 0, rad((roll or 0) * k)), T, amp)
end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function scene(T)
  Move.at(T)
  local f = lamp(T); door(T)
  local b = boy(T); local m = mum(T)
  local ns = street(T)
  return b, m, ns, f
end

-- s1 "In this town, the streetlight goes out" WIDE, recipe 1 (lens at the knee 2.6, push 14%): the middle of the road
-- looking up the whole lit street to the works; their lamp stutters on the left with the two of them small under it
shot(1, "s1 the street", function(t, u, d, T)
  scene(T)
  local p0 = Wp(4.5, 121, G + 2.6); local l0 = Wp(-6.4, 165, G + 9.4); local l1 = Wp(-6.9, 165, G + 9.0)
  fireflies(T, p0, Wp(-3, 140, G + 5), 46)
  return shotCam(p0, p0 + (l1 - p0) * 0.14, l0, l1, u, T, 0.3), 46
end)
-- s2 "over the house of whoever dies next." FULL, recipe 2 (chest 3.4, fov 38, push 12%): from inside their garden,
-- south-south-east of them by the foot of their lamp: the two of them on their path, the door of number 7 behind
shot(2, "s2 their door", function(t, u, d, T)
  scene(T)
  local p0 = Wp(-11.0, 141.8, 11.7); local l0 = Wp(-12.2, 152.9, 10.8); local l1 = Wp(-12.3, 152.9, 11.0)
  fireflies(T, p0, l0, 38)
  return shotCam(p0, p0 + (l1 - p0) * 0.12, l0, l1, u, T, 0.3), 38
end)
-- s3 "Tonight, ours" WAIST, recipe 3 (push 13%): from beside the lamp looking down at them: their two faces turned up
-- to it, the light shaking on them (two people side by side do not fit a 9:16 waist frame from eye level: from the
-- lamp's side, Mum behind him sits higher in the frame and their heads are 0.8 apart across it, so both faces are clear)
shot(3, "s3 ours", function(t, u, d, T)
  scene(T)
  local l0 = Wp(-12.75, 153.1, 12.0); local p0 = Wp(-10.8, 147.6, 16.5)
  fireflies(T, p0, l0, 40)
  return shotCam(p0, p0 + (l0 - p0) * 0.13, l0, l0 + V(0, 0.1, 0), u, T, 0.3), 40
end)
-- s4 "went out. Pop." WIDE PULL, recipe 1 (hip 3.0, pull, roll 2): from across the road, through their gate: the lamp
-- head flashes and goes black, their path drops into the dark
shot(4, "s4 pop", function(t, u, d, T)
  scene(T)
  local p1 = Wp(6.4, 153.6, G + 3.0); local l0 = Wp(-11, 150.6, 15.0); local l1 = Wp(-11, 150.6, 15.3)
  local p0 = p1 + (l0 - p1) * 0.14                       -- the pull ends at the far kerb
  fireflies(T, p1, Wp(-5, 151.5, 13), 56)
  return shotCam(p0, p1, l0, l1, u, T, 0.3, 2), 56
end)
-- s5 "Only two people live there." FULL, recipe 2 (chest 3.4, push 12%): through the gate: she opens the door and warm
-- light cuts down the path across him; she steps in, he stays
shot(5, "s5 two people", function(t, u, d, T)
  scene(T)
  local p0 = Wp(-1.5, 153.3, G + 3.4); local l0 = Wp(-13.5, 153.4, 10.9); local l1 = Wp(-13.8, 153.4, 11.0)
  fireflies(T, p0, Wp(-12.4, 153.3, 12), 38, nil, 3.2)   -- over the path, none inside the hall
  return shotCam(p0, p0 + (l1 - p0) * 0.12, l0, l1, u, T, 0.3), 38
end)
-- s6 "Me and my mum." WAIST over Mum's shoulder from inside the hall, recipe 4 (a longer lens, fov 28, from 8 studs
-- back in the hall; push 12%): he turns from the dead lamp to her. At fov 26 from 7 studs his turning head filled the
-- frame and two frames of the turn read as whole-frame jumps (video_check 25.2 against a limit of 25)
shot(6, "s6 me and my mum", function(t, u, d, T)
  local b = scene(T); solve(b)
  local h = b.Head.Position
  local p0 = Wp(-19.9, 151.95, 11.7)
  fireflies(T, p0, Wp(-12.1, 152.5, 12.0), 28)
  return shotCam(p0, p0 + (h - p0) * 0.12, h + V(0, -0.5, 0), h + V(0, -0.4, 0), u, T, 0.25), 28
end)
-- s7 "It doesn't say which one." CLOSE on Mum, recipe 6 (dist 5, push 12%): she does not look back at him
shot(7, "s7 which one", function(t, u, d, T)
  local b, m = scene(T); solve(m)
  local h = m.Head.Position
  local p0 = Wp(-12.5, 150.2, h.Y + 0.1)
  firefliesOff()                                         -- behind her is the hall: no fireflies indoors
  local dir = (h - p0).Unit; p0 = h - dir * 5
  return shotCam(p0, p0 + dir * 5 * 0.12, h + V(0, -0.15, 0), h + V(0, -0.1, 0), u, T, 0.25), 32
end)

---------------------------------------------------------------- driver (the recorder: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  if P:GetAttribute("SL_V") ~= SL_V then P:ClearAllChildren(); P:SetAttribute("SL_V", SL_V) end   -- shot props are rebuilt when their code changes
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("wick")
  if not loaded then preFaces(); loaded = true end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=wick", i, s.name:match("^%S+"))   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left) and how tall the body is in frame
function M.faces(i)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, r in A:GetChildren() do
    local h = used[r] and r:FindFirstChild("Head")
    if h then
      local p = cf:PointToObjectSpace(h.Position)
      if p.Z < 0 then
        local y, x = 0.5 - p.Y / -p.Z / (2 * tv), 0.5 + p.X / -p.Z / (2 * tv * 9 / 16)
        if x > 0 and x < 1 and y > 0 and y < 1 then o[#o + 1] = string.format("%s %.0f %.0f body %.0f%%", r.Name, y * 100, x * 100, 5 * r:GetScale() / (2 * -p.Z * tv) * 100) end
      end
    end
  end
  return table.concat(o, ", ")
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed
  lamp(0.5); door(0); Move.rest(); firefliesOff()
  for _, d in LAMP:GetDescendants() do if d:IsA("Light") then d.Brightness = d:GetAttribute("B0") or d.Brightness; d.Enabled = true end end   -- back to the built strength: lamp() leaves it 1.5x, and the look stills recorded after a scene then measured a brighter street
  for _, q in P:GetChildren() do if q.Name == "Key7" or q.Name == "Spill" then q:Destroy() end end
end
return M
