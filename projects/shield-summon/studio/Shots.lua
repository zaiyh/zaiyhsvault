-- Shield Summon look-gate stills for studio_rec.py (portrait 1080x1920, camera rolled 90 like the real shots):
-- 6 per set WITH the cast posed in it (stage 3 gate). workspace attribute GateSet picks the set:
-- throne, street, guestroom, stairs, gate, cell, void.
-- usage: REC_POLISH=0 python scripts/roblox/studio_rec.py projects/shield-summon/studio/GateStills.lua <out> --frames 0,1,2,3,4,5
-- Not the shot plan: these frames only measure each set's look (tune_check / look_check) with people in it.
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.SSMoods:Clone())
local CAST, WEP = SS.SS_Cast, SS.SS_Weapons
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = { Bow_happy = "rbxassetid://135365770812661", Bow_happy_talk_0 = "rbxassetid://99001135742536", Bow_happy_talk_1 = "rbxassetid://119931860784635", Bow_happy_talk_2 = "rbxassetid://99256277032609", Bow_sad2 = "rbxassetid://79571170773868", Bow_shocked2 = "rbxassetid://82966648293625", Bow_talk_0 = "rbxassetid://88245922533180", Bow_talk_1 = "rbxassetid://91712781113897", Bow_talk_2 = "rbxassetid://113130704468545", Bow_worried2 = "rbxassetid://82544773138968", King_happy = "rbxassetid://72414394496528", King_sad2 = "rbxassetid://111297124569783", King_shocked2 = "rbxassetid://136016335244842", King_talk_0 = "rbxassetid://89137065470208", King_talk_1 = "rbxassetid://85250304840905", King_talk_2 = "rbxassetid://133976214209939", King_worried2 = "rbxassetid://73628968765289", Maid1_talk_0 = "rbxassetid://127313117404994", Maid1_talk_1 = "rbxassetid://116332593863110", Maid1_talk_2 = "rbxassetid://119007385143869", Maid2_talk_0 = "rbxassetid://88610295514494", Maid2_talk_1 = "rbxassetid://137274661031775", Maid2_talk_2 = "rbxassetid://116677092075173", Spear_happy = "rbxassetid://78693219132335", Spear_happy_talk_0 = "rbxassetid://78693219132335", Spear_happy_talk_1 = "rbxassetid://79331837852288", Spear_happy_talk_2 = "rbxassetid://113684613409268", Spear_sad2 = "rbxassetid://95451752365070", Spear_shocked2 = "rbxassetid://77260263027660", Spear_talk_0 = "rbxassetid://111869727070163", Spear_talk_1 = "rbxassetid://128956273237859", Spear_talk_2 = "rbxassetid://122413159943629", Spear_worried2 = "rbxassetid://80289618720604", Sword_happy = "rbxassetid://114135029944427", Sword_happy_talk_0 = "rbxassetid://114135029944427", Sword_happy_talk_1 = "rbxassetid://125795002646776", Sword_happy_talk_2 = "rbxassetid://87868656064361", Sword_sad2 = "rbxassetid://121452114041491", Sword_shocked2 = "rbxassetid://102343499160755", Sword_talk_0 = "rbxassetid://105581731776109", Sword_talk_1 = "rbxassetid://98693621630476", Sword_talk_2 = "rbxassetid://111425774155203", Sword_worried2 = "rbxassetid://75641953241326", Theo_angry = "rbxassetid://110360843554062", Theo_angry_talk_0 = "rbxassetid://133857283628840", Theo_angry_talk_1 = "rbxassetid://101613967885855", Theo_angry_talk_2 = "rbxassetid://83911083955530", Theo_happy = "rbxassetid://93813668614939", Theo_sad2 = "rbxassetid://130410899318712", Theo_sad2_talk_0 = "rbxassetid://113225709504167", Theo_sad2_talk_1 = "rbxassetid://109477035518420", Theo_sad2_talk_2 = "rbxassetid://127132600384600", Theo_shocked2 = "rbxassetid://135667305999507", Theo_talk_0 = "rbxassetid://72886675139994", Theo_talk_1 = "rbxassetid://137971435274110", Theo_talk_2 = "rbxassetid://126228515817983", Theo_worried2 = "rbxassetid://113985378691347", Theo_worried2_talk_0 = "rbxassetid://83214473946481", Theo_worried2_talk_1 = "rbxassetid://121017832152670", Theo_worried2_talk_2 = "rbxassetid://101815430298059", Vera_happy = "rbxassetid://94766165860950", Vera_sad2 = "rbxassetid://102314066046511", Vera_sad2_talk_0 = "rbxassetid://83142940982570", Vera_sad2_talk_1 = "rbxassetid://74837925232451", Vera_sad2_talk_2 = "rbxassetid://80376262589756", Vera_shocked2 = "rbxassetid://104276095772362", Vera_shocked2_talk_0 = "rbxassetid://116616222440556", Vera_shocked2_talk_1 = "rbxassetid://70704548406276", Vera_shocked2_talk_2 = "rbxassetid://73764991712440", Vera_talk_0 = "rbxassetid://130274096201348", Vera_talk_1 = "rbxassetid://101479946474333", Vera_talk_2 = "rbxassetid://98779866371205", Vera_worried2 = "rbxassetid://71957549807194" }

---------------------------------------------------------------- rigs (same helpers as library/test/ActionTest.lua)
local A = workspace:FindFirstChild("SSActors") or Instance.new("Folder"); A.Name = "SSActors"; A.Parent = workspace
local used = {}
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function rest(m) local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c end
local function resetJoints(r) for _, m in r:GetDescendants() do if m:IsA("Motor6D") and m:GetAttribute("RestC0") then m.C0 = m:GetAttribute("RestC0") end end end
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
local function ground(x, z, y0)
  rp.FilterDescendantsInstances = { A }
  local r = workspace:Raycast(V(x, y0, z), V(0, -40, 0), rp)
  return r and r.Position.Y or y0 - 10
end
-- an actor: a clone of a cast member, one per key (k), reused between frames
local function actor(who, k)
  local key = k or who
  local r = A:FindFirstChild(key)
  if not r then r = CAST[who]:Clone(); r.Name = key; r.Parent = A end
  used[r] = true; resetJoints(r)
  return r
end
local function put(r, x, y0, z, tx, tz, opt)
  opt = opt or {}
  local s = r:GetScale()
  local g = opt.y or ground(x, z, y0)
  local p = V(x, g + 3 * s + (opt.dy or 0), z)
  r:PivotTo(CFrame.lookAt(p, V(tx, p.Y, tz)))
  return p
end
local function clip(r, name, t) R.clip(r, name, (t or 0) + hash(r.Name) * 5) end
local function arm(r, side, up, out)
  local m = joint(r, side == "R" and "Right Shoulder" or "Left Shoulder"); local sg = side == "R" and 1 or -1
  m.C0 = rest(m) * CFrame.Angles(0, 0, rad(up) * sg) * CFrame.Angles(-rad(out or 0) * sg, 0, 0); m.Transform = CFrame.identity
end
local function bend(r, fwd, turn) local m = joint(r, "RootJoint"); m.C0 = rest(m) * CFrame.Angles(-rad(fwd or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function head(r, up, turn) local m = joint(r, "Neck"); m.C0 = rest(m) * CFrame.Angles(-rad(up or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function hips(r, a)
  for n, sg in { ["Right Hip"] = 1, ["Left Hip"] = -1 } do local m = joint(r, n); m.C0 = rest(m) * CFrame.Angles(0, 0, rad(a) * sg); m.Transform = CFrame.identity end
end
local function solve(r)
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  if not r:GetAttribute("AllAnchored") then
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
    r:SetAttribute("AllAnchored", true)
  end
  local js = {}
  for _, j in r:GetDescendants() do
    if (j:IsA("JointInstance") or j:IsA("WeldConstraint")) and j.Part0 and j.Part1 and j.Part0:IsDescendantOf(r) and j.Part1:IsDescendantOf(r) then js[#js + 1] = j end
  end
  local wo = {}
  -- weld offsets are taken ONCE (fresh clone = rest pose) and kept: re-reading them every frame let one bad frame
  -- stick, and shoes drifted off the legs (zaiyh V2: "models coming off the characters")
  for _, j in js do if j:IsA("WeldConstraint") then
    local o = j:GetAttribute("Off"); if not o then o = j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame); j:SetAttribute("Off", o) end
    wo[j] = o end end
  local done, changed = { [root] = true }, true
  while changed do
    changed = false
    for _, j in js do
      local a, b = j.Part0, j.Part1
      local off = j:IsA("WeldConstraint") and wo[j] or (j.C0 * (j:IsA("Motor6D") and j.Transform or CFrame.identity) * j.C1:Inverse())
      if done[a] and not done[b] then b.CFrame = a.CFrame * off; done[b] = true; changed = true
      elseif done[b] and not done[a] then a.CFrame = b.CFrame * off:Inverse(); done[a] = true; changed = true end
    end
  end
end
local function limbCF(r, part)
  local hrp = r.HumanoidRootPart; local rj = joint(r, "RootJoint")
  local torso = hrp.CFrame * rj.C0 * rj.Transform * rj.C1:Inverse()
  if part == "Torso" then return torso end
  local n = ({ ["Right Arm"] = "Right Shoulder", ["Left Arm"] = "Left Shoulder" })[part]
  local m = r.Torso[n]
  return torso * m.C0 * m.Transform * m.C1:Inverse()
end
-- a weapon in a hand: pivot (the grip) at the fist; off turns it (default: +Y out of the fist along the forearm's front)
local P = workspace:FindFirstChild("SSProps") or Instance.new("Folder"); P.Name = "SSProps"; P.Parent = workspace
local function prop(name, k)
  local key = name .. (k or "")
  local m = P:FindFirstChild(key)
  if not m then m = WEP[name]:Clone(); m.Name = key; m.Parent = P end
  used[m] = true; return m
end
local function hold(r, name, side, off, k)
  local s = r:GetScale()
  local m = prop(name, k)
  m:PivotTo(limbCF(r, side == "L" and "Left Arm" or "Right Arm") * CFrame.new(0, -0.95 * s, 0) * (off or CFrame.Angles(rad(-90), 0, 0)))
  return m
end
local function onBack(r, name, off, k) local m = prop(name, k); m:PivotTo(limbCF(r, "Torso") * (off or CFrame.new(0, 0.9, 0.6))); return m end
-- faces: the face accessory's texture (Vera's is "Accessory (Blue Girl)")
local FACE_ACC = { ["Accessory (Face)"] = true, ["Accessory (Blue Girl)"] = true, ["Accessory (Blue Face)"] = true,
  ["Accessory (Meshes/NormalheadXXAccessory)"] = true, ["Accessory (Meshes/miyabledAccessory)"] = true }
local function face(r, who, emo)
  local id = emo and FACES[who .. "_" .. emo]
  for _, a in r:GetChildren() do
    if a:IsA("Accessory") and FACE_ACC[a.Name] then
      local h = a:FindFirstChild("Handle"); local mesh = h and h:FindFirstChildOfClass("SpecialMesh")
      local obj, prop = (h and h:IsA("MeshPart")) and h or mesh, (h and h:IsA("MeshPart")) and "TextureID" or "TextureId"
      if obj then
        local base = obj:GetAttribute("Tex0"); if not base then base = obj[prop]; obj:SetAttribute("Tex0", base) end
        obj[prop] = id or base
      end
    end
  end
end

---------------------------------------------------------------- weapon poses
local function swordUp(r, k) arm(r, "R", 25, 6); hold(r, "Sword", "R", CFrame.Angles(rad(-30), 0, 0), k) end   -- held low, blade up and a little forward (-90 about X = blade straight forward)
local function spearUp(r, k) arm(r, "R", 18, 8); hold(r, "Spear", "R", CFrame.identity, k) end   -- upright beside him
local function bowHeld(r, k) arm(r, "L", 20, 8); hold(r, "Bow", "L", CFrame.Angles(0, rad(90), 0), k); onBack(r, "Quiver", CFrame.new(0.55, 1.2, 0.85) * CFrame.Angles(0, 0, rad(-28)), k) end   -- quiver off the shoulder, clear of the long hair
local function shieldArm(r, k, glow)   -- forearm raised in front, shield face and gem toward the lens (side-on it read as a plank)
  arm(r, "L", 60, -6)   -- forearm a little below level so the rim stays under his chin; face tilted back up to the lens
  local m = hold(r, "Shield", "L", CFrame.new(0, 0.45, 0) * CFrame.Angles(rad(-60), 0, 0), k)
  m.GemCore.GemLight.Brightness = glow or 0
  m.GemCore.Color = (glow or 0) > 0 and Color3.fromRGB(60, 255, 120) or Color3.fromRGB(25, 140, 60)   -- a deep green glint until it hums (clue 1)
end

local Act = (function()
-- R6Actions: the action library (prep chat, 2026-12-13), so nobody stands idle (The Well v1: 80 of 123 shots static).
-- Every action is a pure function of time: A.play(rig, name, t) poses the rig for second t of the action, so any frame
-- renders alone. Mixamo clips (ReplicatedStorage.MixamoR6, converted from FBX like the walk) are used where one exists;
-- the rest are key poses on the R6 joints in the same terms as Shots.lua's arm()/bend()/head()/hips(), eased between
-- keys and held at the end (Old Souls: a gesture is posed and held, never noodling). Index: library/actions/index.md.
-- Setup once: A.setClip(function(rig, clipName, t) ... end)  -- the driver's Mixamo player (SetRigs.clip)
-- After posing, the driver must still solve() the rig (Edit mode never moves Part1 when a joint changes).
local A = {}
local rad = math.rad
local clipFn
function A.setClip(f) clipFn = f end

-- rest C0s are stamped once per joint (attribute RestC0, shared with Shots.lua), never read back from a posed rig
local function rest(m) local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function set(r, n, cf) local m = joint(r, n); if m then m.C0 = rest(m) * cf; m.Transform = CFrame.identity end end
local function smooth(u) u = math.clamp(u, 0, 1); return u * u * (3 - 2 * u) end

-- channels: RA/LA = { up, out } (deg: up 0 hanging, 90 forward, 180 straight up; out + = away from the body),
-- RL/LL = hip swing (deg, + = leg forward), BF/BT = upper body lean forward / turn left, HU/HT = head nod up / turn left,
-- DY = body drop (studs x scale, - = down), HOP = body up (studs x scale), BK = shift back along its facing (onto a seat)
local function apply(r, P, walking)
  local s = r:GetScale()
  if walking then P = table.clone(P); P.RL, P.LL = nil, nil end   -- the walk clip owns the legs
  local legsFree = walking or (not P.RL and not P.LL)
  if P.RA then set(r, "Right Shoulder", CFrame.Angles(0, 0, rad(P.RA[1])) * CFrame.Angles(-rad(P.RA[2]), 0, 0)) end
  -- left arm: same "out" sign as the right gives a mirrored pose (Shots.lua arm() flips it, so its left "out" goes the wrong way)
  if P.LA then set(r, "Left Shoulder", CFrame.Angles(0, 0, -rad(P.LA[1])) * CFrame.Angles(-rad(P.LA[2]), 0, 0)) end
  if P.RL then set(r, "Right Hip", CFrame.Angles(0, 0, rad(P.RL))) end
  if P.LL then set(r, "Left Hip", CFrame.Angles(0, 0, -rad(P.LL))) end
  if P.BF or P.BT then
    set(r, "RootJoint", CFrame.Angles(-rad(P.BF or 0), 0, rad(P.BT or 0)))
    -- legs stay under the body while it leans (the torso tips round the root): counter-turn the hips, drop the body
    if (P.BF or 0) ~= 0 and legsFree and not walking then
      set(r, "Right Hip", CFrame.Angles(0, 0, rad(-(P.BF or 0)))); set(r, "Left Hip", CFrame.Angles(0, 0, -rad(-(P.BF or 0))))
    end
  end
  if P.HU or P.HT then set(r, "Neck", CFrame.Angles(-rad(P.HU or 0), 0, rad(P.HT or 0))) end
  if P.BK and P.BK ~= 0 then r:PivotTo(r:GetPivot() * CFrame.new(0, 0, P.BK * s)) end   -- back onto a seat
  local dy = (P.DY or 0) + (P.HOP or 0) - (P.BF and 2 * (1 - math.cos(rad(P.BF))) or 0) * ((legsFree and not walking) and 1 or 0)
  if dy ~= 0 then r:PivotTo(r:GetPivot() + Vector3.new(0, dy * s, 0)) end
end
A.apply = apply

-- interpolate keyed channels: keys = { { t, {channels} }, ... }; a channel missing from a key holds its last value
local function mix(a, b, u)
  if type(a) == "table" then return { a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u } end
  return a + (b - a) * u
end
local function sample(keys, t)
  local cur, t0 = table.clone(keys[1][2]), keys[1][1]
  local u, nxt = 0, cur
  for i = 2, #keys do
    nxt = table.clone(cur); for c, v in keys[i][2] do nxt[c] = v end
    if t <= keys[i][1] then u = smooth((t - t0) / (keys[i][1] - t0)); break end
    cur, t0, nxt = nxt, keys[i][1], nxt
  end
  local P = {}   -- fresh tables: cycles add onto P and must never write into the keys
  for c, b in nxt do P[c] = mix(cur[c] == nil and b or cur[c], b, u) end
  return P
end
A.sample = sample

local S = math.sin
local TAU = 2 * math.pi
-- the library. clip = Mixamo clip under the keys (or alone); keys = key poses; cyc(t, P) = a cycle on top after the keys
-- needs = what the caller must provide (a seat, a ladder, a second actor, a prop to hold)
A.LIST = {
  point = { clip = "breathing_idle", keys = {
      { 0, { RA = { 5, 4 }, BT = 0, HT = 0, HU = 0 } }, { 0.3, { RA = { 96, 14 }, BT = -10, HT = -14, HU = 2 } } } },
  wave = { clip = "breathing_idle", keys = { { 0, { RA = { 5, 4 }, HU = 0 } }, { 0.25, { RA = { 170, 10 }, HU = 6 } } },
    cyc = function(t, P) if t > 0.25 then P.RA[2] += 20 * S((t - 0.25) * TAU * 2.2) end end },
  carry = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { 62, -20 }, LA = { 62, -20 }, BF = -6, HU = -6 } } },
    needs = "a prop: hold() it between the hands at chest height" },
  reach = { clip = "breathing_idle", keys = {
      { 0, { RA = { 5, 4 }, BF = 0, HU = 0 } }, { 0.45, { RA = { 145, -10 }, BF = 24, HU = 16 } } } },
  turnLook = { clip = "breathing_idle", keys = {
      { 0, { HT = 0, BT = 0, HU = 0 } }, { 0.12, { HT = 0, BT = 0 } }, { 0.4, { HT = 62, BT = 24, HU = 6 } } },
    mixamo = "looking_around (longer, searching)" },
  shout = { clip = "yelling", keys = { { 0, { BF = 0 } }, { 0.2, { BF = 10 } } }, mixamo = "yelling" },
  hug = { clip = "breathing_idle", keys = {
      { 0, { RA = { 10, 6 }, LA = { 10, 6 }, BF = 0, HU = 0 } }, { 0.4, { RA = { 82, -40 }, LA = { 82, -40 }, BF = 8, HU = -6 } } },
    needs = "a second actor facing this one, torsos 1.5 x scale apart; both play hug" },
  pull = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { -35, 8 }, BF = 14, HT = -50 } }, { 0.5, { HT = -20 } } },
    needs = "a second actor (pulled) 2.2 x scale behind, walking the same line" },
  pulled = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { 75, 22 }, BF = -8, HU = -4 } } },
    cyc = function(t, P) P.BF += 3 * S(t * TAU * 1.8) end },
  sitDown = { clip = "breathing_idle", keys = {
      { 0, { RL = 0, LL = 0, BF = 0, DY = 0, BK = 0, RA = { 4, 4 }, LA = { 4, 4 } } },
      { 0.35, { RL = 50, LL = 50, BF = 22, DY = -0.9, BK = 0.2, RA = { 30, 8 }, LA = { 30, 8 } } },
      { 0.7, { RL = 90, LL = 90, BF = 0, DY = -1.5, BK = 0.9, RA = { 14, 6 }, LA = { 14, 6 } } } },
    needs = "stand the rig o.back x scale (default 0.9) in front of the seat centre, clear of its front edge, back to it; o.seat = seat top above the floor (studs, 0 = floor)" },
  standUp = { clip = "breathing_idle", keys = {
      { 0, { RL = 90, LL = 90, BF = 0, DY = -1.5, BK = 0.9, RA = { 14, 6 }, LA = { 14, 6 } } },
      { 0.3, { RL = 55, LL = 55, BF = 28, DY = -1.0, BK = 0.5, RA = { 34, 8 }, LA = { 34, 8 } } },
      { 0.65, { RL = 0, LL = 0, BF = 0, DY = 0, BK = 0, RA = { 4, 4 }, LA = { 4, 4 } } } }, needs = "as sitDown" },
  climb = { clip = "breathing_idle", keys = { { 0, { RA = { 150, 8 }, LA = { 150, 8 }, RL = 10, LL = 10, HU = 10 } } },
    cyc = function(t, P) local w = S(t * TAU * 1.1); P.RA[1] += 18 * w; P.LA[1] -= 18 * w; P.RL += 28 * w; P.LL -= 28 * w end,
    needs = "a ladder: put the rig 1.15 x scale off it facing it, raise it 1.3 x scale per second (QA_Air)" },
  kneel = { clip = "breathing_idle", keys = {
      { 0, { RL = 0, LL = 0, DY = 0, BF = 0, HU = 0 } }, { 0.45, { RL = -62, LL = 52, DY = -0.8, BF = 8, HU = -10 } } } },
  knock = { clip = "breathing_idle", keys = { { 0, { RA = { 5, 4 }, BF = 0 } }, { 0.25, { RA = { 110, -15 }, BF = 4 } } },
    cyc = function(t, P) local k = t - 0.3; if k > 0 and k < 0.9 then P.RA[1] += 9 * math.max(0, S(k * TAU * 3.3)) end end,
    needs = "a door 1.6 x scale in front of the rig" },
  drop = { clip = "breathing_idle", keys = {
      { 0, { RA = { 58, -14 }, LA = { 58, -14 }, BF = 0, HU = -4 } }, { 0.4, { RA = { 58, -14 }, LA = { 58, -14 }, BF = 0, HU = -4 } },
      { 0.55, { RA = { 30, 26 }, LA = { 30, 26 }, BF = -10, HU = -20 } }, { 0.9, { RA = { 22, 14 }, LA = { 22, 14 }, BF = 6, HU = -28 } } },
    needs = "a prop held to 0.4 s, then let it fall (the caller drops it)" },
  startled = { clip = "surprised", keys = { { 0, { HOP = 0, BF = 0 } }, { 0.1, { HOP = 0.25, BF = -12 } }, { 0.3, { HOP = 0, BF = -6 } } },
    mixamo = "surprised" },
  cry = { clip = "disappointed", keys = {
      { 0, { RA = { 10, 4 }, LA = { 10, 4 }, HU = 0, BF = 0 } }, { 0.45, { RA = { 14, 6 }, LA = { 140, -40 }, HU = -22, BF = 12 } } },   -- one hand to the eyes: both hands hid the face from a low lens
    cyc = function(t, P) if t > 0.45 then local w = S(t * TAU * 4.2); P.BF += 2.5 * w; P.HU += 3 * w end end,
    mixamo = "disappointed (body) + one hand to the eyes" },
  nod = { clip = "head_nod_yes", mixamo = "head_nod_yes" },
  talk = { clip = "talking_general", mixamo = "talking_general" },
}
A.ORDER = { "point", "wave", "carry", "reach", "turnLook", "shout", "hug", "pull", "pulled", "sitDown", "standUp", "climb",
  "kneel", "knock", "drop", "startled", "cry", "nod", "talk" }

-- play action `name` at second t. o = { walking = true (use the walk clip under it), ph = clip phase }
function A.play(r, name, t, o)
  o = o or {}
  local a = A.LIST[name]; assert(a, "no action " .. tostring(name))
  if clipFn then clipFn(r, (o.walking and a.walkClip) or a.clip, (o.ph or 0) + math.max(t, 0)) end
  if a.keys then
    local P = sample(a.keys, math.max(t, 0))
    if a.cyc then a.cyc(math.max(t, 0), P) end
    -- DY is keyed for a floor sit (-1.5); a higher seat drops the body less (flat legs need the hips at seat + 0.5)
    if o.seat and P.DY then P.DY = P.DY * (1.5 - o.seat / r:GetScale()) / 1.5 end
    if o.back and P.BK then P.BK = P.BK * o.back / 0.9 end   -- stand clear of a deep seat: start further out, slide further back
    apply(r, P, o.walking)
  end
  if name == "climb" then r:SetAttribute("QA_Air", true) end
  if name == "sitDown" or name == "standUp" or name == "kneel" then r:SetAttribute("QA_Air", true) end
  if o.walking then r:SetAttribute("QA_Walk", true) end
end

-- where a carried prop goes: between both hands, turned with the torso (from the joints, so it is right before solve())
function A.handsCF(r, dy)
  local hrp, s = r.HumanoidRootPart, r:GetScale()
  local rj = joint(r, "RootJoint")
  local torso = hrp.CFrame * rj.C0 * rj.Transform * rj.C1:Inverse()
  local function tip(n) local m = r.Torso[n]; return (torso * m.C0 * m.Transform * m.C1:Inverse()) * Vector3.new(0, -1.0 * s, 0) end
  return CFrame.new((tip("Right Shoulder") + tip("Left Shoulder")) / 2 + Vector3.new(0, (dy or 0) * s, 0)) * (torso - torso.Position)
end

-- self-check: keys are in time order and every action names a known clip (run once; cheap)
for n, a in A.LIST do
  assert(a.clip, n .. ": no clip")
  if a.keys then for i = 2, #a.keys do assert(a.keys[i][1] > a.keys[i - 1][1], n .. ": keys out of order") end end
end
return A

end)()
Act.setClip(function(r, c, t) R.clip(r, c, t) end)

---------------------------------------------------------------- V1: shots s1-s11 (projects/shield-summon/shots.md v2), 30 fps
-- Cuts are the plan's word starts (words.json): s1 0, s2 1.15, s3 2.72, s4 3.91, s5 5.92, s6 8.22, s7 9.38, s9 10.84,
-- s10 11.95, s11 13.19, end 14.07. zaiyh 2026-12-15: "we need talking faces and no still characters" -> every person
-- in frame has a motion (background included) and every speaker's mouth moves; Theo's mouth stays shut (narration).
local FPS, END = 30, 94.78
local O, ST = V(20000, 0, 0), V(22000, 0, 0)
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local SH = {}
local function shot(t0, t1, name, set, fn) SH[#SH + 1] = { t0 = t0, d = t1 - t0, name = name, set = set, fn = fn } end
-- a hand-held lens that never stops: half eased, half linear, plus a small drift (video_check: frozen tails)
local function lens(base, p0, p1, l0, l1, u, T)
  local k = 0.5 * ease(u) + 0.5 * clamp(u)
  local dr = V(math.sin(T * 1.3) * 0.03, math.sin(T * 1.7 + 1) * 0.025, math.sin(T * 1.1 + 2) * 0.02)
  return CFrame.lookAt(base + p0:Lerp(p1, k) + dr, base + l0:Lerp(l1, k))
end

-- faces: a speaker's mouth cycles closed / mid / wide / mid at ~9 Hz, with a per-person phase and short pauses
local function mouth(key, t) local ph = hash(key) * 7; if math.sin((t + ph) * 2.6) < -0.75 then return 0 end; return ({ 0, 1, 2, 1 })[math.floor((t + ph) * 9) % 4 + 1] end
local function talk(r, who, emo, t) face(r, who, (emo and emo .. "_" or "") .. "talk_" .. mouth(r.Name, t)) end

-- an extra from another cast folder (Back Row students walk the modern street)
local function extra(folder, who, key)
  local r = A:FindFirstChild(key)
  if not r then r = SS[folder][who]:Clone(); r.Name = key; r.Parent = A end
  used[r] = true; resetJoints(r); return r
end

-- the circle: a white flare on the summon (s1), then a slow shimmer for the rest of the scene
local SC = workspace.SetThroneHall.SummonCircle
local function circle(T)
  local flare = 1 - clamp(T / 0.7)
  local sh = 0.5 + 0.5 * math.sin(T * 5.3) * math.sin(T * 2.1 + 1)
  for _, p in SC:GetDescendants() do
    if p:IsA("BasePart") and p.Name ~= "Core" then
      local c0 = p:GetAttribute("C0"); if not c0 then c0 = p.Color; p:SetAttribute("C0", c0) end
      p.Color = c0:Lerp(Color3.new(1, 1, 1), 0.85 * flare + 0.12 * sh)
    elseif p:IsA("PointLight") then
      p.Brightness = 1.6 + 9 * flare + 0.5 * sh; p.Range = 16 + 14 * flare
    end
  end
end

-- everyone in the hall who isn't the subject: knights shift weight, turn helmets and re-grip; maids whisper in pairs;
-- the King and Vera look round from the dais
local function hall(T, skip)
  skip = skip or {}
  local king = actor("King"); put(king, O.X, 10, -69.3, O.X, 0, { y = 6.5, dy = -1.1 }); clip(king, "breathing_idle", T); hips(king, 90)
  head(king, -4, 14 * math.sin(T * 0.7)); arm(king, "R", 12 + 4 * math.sin(T * 1.1), 10); face(king, "King", "worried2")
  local vera = actor("Vera"); put(vera, O.X + 4.5, 10, -66, O.X + 1 + 3 * math.sin(T * 0.5), -30); clip(vera, "breathing_idle", T)
  head(vera, -6, 18 * math.sin(T * 0.8 + 1)); bend(vera, 0, 3 * math.sin(T * 0.9)); face(vera, "Vera", "happy")
  for i, z in { -12, -2, 8, 18, 28, 38 } do
    for _, s in { -1, 1 } do
      local r = actor("Knight", "Knight" .. i .. s); put(r, O.X + s * 6.5, 6, z, O.X, z); clip(r, "breathing_idle", T)
      local ph = i * 1.7 + s
      bend(r, 0, 4 * math.sin(T * 0.9 + ph))   -- weight shift
      local look = math.sin(T * 0.6 + ph); head(r, -3, 30 * look * math.abs(look))   -- helmet turns, held at each end
      arm(r, "R", 15 + 6 * math.max(0, math.sin(T * 1.4 + ph)), 6)   -- re-grip
      hold(r, "Spear", "R", CFrame.identity, "K" .. i .. s)
    end
  end
  -- two whispering pairs behind the heroes: one whispers behind her hand (mouth moving), the other listens and nods
  for j, m in { { "Maid1", "MaidA", -11, -48, "Maid2", "MaidB", -9.4, -49.2 }, { "Maid2", "MaidC", 11, -48, "Maid1", "MaidD", 9.4, -49.2 } } do
    if not skip.maids then
      local a = actor(m[1], m[2]); put(a, O.X + m[3], 6, m[4], O.X + m[7], m[8]); clip(a, "telling_a_secret", T + j)
      local b = actor(m[5], m[6]); put(b, O.X + m[7], 6, m[8], O.X + m[3], m[4]); clip(b, "thoughtful_head_nod", T + j)
      talk(a, m[1], nil, T * 0.8); face(b, m[5], "talk_0")
    end
  end
end

-- the four heroes on the circle, facing the throne; "idle" = each looks round the hall in his own time
local HX = { Sword = -4.5, Spear = -1.5, Theo = 1.5, Bow = 4.5 }
local function hero(who, clipName, T)
  local r = actor(who); put(r, O.X + HX[who], 6, -30, O.X + HX[who] * 0.6, -69); clip(r, clipName or "looking_around", T); return r
end
local function shieldHold(r, up, glow)
  arm(r, "L", up, -6)
  local m = hold(r, "Shield", "L", CFrame.new(0, 0.45, 0) * CFrame.Angles(rad(-60), 0, 0))
  m.GemCore.GemLight.Brightness = glow or 0
  m.GemCore.Color = (glow or 0) > 0 and Color3.fromRGB(60, 255, 120) or Color3.fromRGB(25, 140, 60)
  return m
end
local function heroes(T, o)
  o = o or {}
  local s = hero("Sword", o.swordClip, T); if not o.sword then swordUp(s) end
  local p = hero("Spear", o.spearClip, T + 1.3); if not o.spear then spearUp(p) end
  local b = hero("Bow", o.bowClip, T + 2.6); if not o.bow then bowHeld(b) end
  local t = not o.noTheo and hero("Theo", o.theoClip or "nervously_look_around", T)
  if t and not o.theo then shieldHold(t, 30) end
  face(s, "Sword", o.swordFace or "happy"); face(p, "Spear", o.spearFace or "happy"); face(b, "Bow", o.bowFace or "happy")
  if t then face(t, "Theo", o.theoFace or "worried2") end
  return s, p, b, t
end
local function throne(T, o) circle(T); hall(T, o and o.hall); return heroes(T, o) end

-- s1 I got summoned: the flare under the four; low front three-quarter, knights and the hall behind them
shot(0, 1.15, "s1 summoned", "throne", function(t, u, d, T)
  throne(T, { theoClip = "surprised", theoFace = "shocked2" })
  return lens(O, V(-2.4, 4.2, -56.5), V(-2.0, 4.2, -54.5), V(-0.2, 6.0, -30), V(-0.2, 6.0, -30), u, T), 50   -- paper W: the flare in the whole hall
end)
-- s2 to this world as a hero: Theo at the end of the row looks round the hall
shot(1.15, 2.72, "s2 Theo looks round", "throne", function(t, u, d, T)
  throne(T, { theoFace = "shocked2" })
  return lens(O, V(5.6, 4.3, -41.4), V(4.5, 4.3, -39.2), V(1.5, 3.6, -30), V(1.5, 3.6, -30), u, T), 40
end)
-- s3 Or so I thought: he glances down at the small shield and swallows
shot(2.72, 3.91, "s3 Theo glances down", "throne", function(t, u, d, T)
  local _, _, _, th = throne(T, { theoClip = "breathing_idle", theo = true })
  shieldHold(th, 30 + 12 * ease(u / 0.5)); head(th, -6 - 14 * ease(u / 0.4), 6)
  return lens(O, V(4.6, 4.3, -38.8), V(3.6, 4.3, -36.8), V(1.5, 4.0, -30), V(1.5, 4.0, -30), u, T), 38
end)
-- s4 One second I was walking home from school: STREET, students pass both ways, the pavement flashes white under him
shot(3.91, 5.92, "s4 walking home", "street", function(t, u, d, T)
  local x = 2 + 3.2 * t
  local r = actor("Theo"); put(r, ST.X + x, 5, 9.5, ST.X + x + 20, 9.5); clip(r, "walk_in_place", t); face(r, "Theo", nil)
  for k, w in { { "S2", 1, 13, 10.6 }, { "G3", 1, -2, 7.9 }, { "S5", 1, -7, 9.8 }, { "G1", 1, 2, -9.5 }, { "S4", -1, 21, -10.4 } } do
    local wx = w[3] + w[2] * 3.0 * t
    local e = extra("BR_Cast", w[1], "Walker" .. k); put(e, ST.X + wx, 5, w[4], ST.X + wx + w[2] * 20, w[4]); clip(e, "walk_in_place", t + k)
  end
  local fl = P:FindFirstChild("Flash")
  if not fl then fl = Instance.new("Part"); fl.Name = "Flash"; fl.Shape = Enum.PartType.Cylinder; fl.Anchored = true; fl.CanCollide = false
    fl.CanQuery = false; fl.Material = Enum.Material.Neon; fl.Color = Color3.new(1, 1, 1); fl.Parent = P; Instance.new("PointLight", fl).Color = Color3.new(1, 1, 1) end
  used[fl] = true
  local k = clamp((u - 0.7) / 0.3)
  local g = ground(ST.X + x, 9.5, 5)
  fl.Size = V(0.05, 0.5 + 5 * k, 0.5 + 5 * k); fl.CFrame = CFrame.new(ST.X + x, g + 0.03, 9.5) * CFrame.Angles(0, 0, rad(90))
  fl.Transparency = k > 0 and 0.15 or 1; fl.PointLight.Brightness = 6 * k; fl.PointLight.Range = 4 + 12 * k
  -- three-quarter front, leading him down the pavement (straight across read as a flat side profile)
  return lens(ST, V(x + 15.5, 3.6, -8.0), V(x + 14.0, 3.6, -7.0), V(x + 1.0, 6.4, 9.5), V(x + 1.2, 6.4, 9.5), u, T), 50   -- paper W: the street
end)
-- s5 The next, I was standing in a giant throne room: the hall from the centre aisle, low, pulling back past the knights
shot(5.92, 8.22, "s5 the hall", "throne", function(t, u, d, T)
  throne(T)
  return lens(O, V(0.6, 3.0, -2), V(0.6, 4.6, 16), V(0, 6.2, -50), V(0, 6.8, -50), u, T), 52
end)
-- s6 with three other guys: the three chat and grin, taking turns
shot(8.22, 9.38, "s6 three heroes", "throne", function(t, u, d, T)
  local s, p, b = throne(T, { swordClip = "talking_general", spearClip = "talking_question_one_hand", bowClip = "looking_around" })
  if u < 0.45 then talk(s, "Sword", "happy", t) end
  if u > 0.3 and u < 0.75 then talk(p, "Spear", "happy", t) end
  if u > 0.6 then talk(b, "Bow", "happy", t) end
  head(s, 0, -25); head(p, 0, 20)   -- Sword and Spear turned to each other
  return lens(O, V(-15.0, 4.4, -43.0), V(-14.0, 4.4, -41.6), V(-2.0, 3.8, -30), V(-2.0, 3.8, -30), u, T), 40   -- paper F, front-left 3/4: the three spread out (from the side they overlapped)
end)
-- s7 They held a sword: Sword lifts his sword laughing (cut at "spear": a pan across popped 12 frames)
shot(9.38, 10.33, "s7 sword", "throne", function(t, u, d, T)
  local s = throne(T, { sword = true, swordClip = "breathing_idle" })
  local k = ease(u / 0.5)
  arm(s, "R", 25 + 120 * k, 6); hold(s, "Sword", "R", CFrame.Angles(rad(-30 + 25 * k), 0, 0)); talk(s, "Sword", "happy", t); head(s, 10 * k, 0)
  return lens(O, V(-7.8, 4.4, -38.2), V(-6.2, 4.6, -36.6), V(-4.5, 4.9, -30), V(-4.5, 5.1, -30), u, T), 40
end)
-- s8 a spear: Spear twirls his spear and grins
shot(10.33, 10.84, "s8 spear", "throne", function(t, u, d, T)
  local _, p = throne(T, { spear = true, spearClip = "breathing_idle" })
  local f = ease(u / 0.6)
  arm(p, "R", 18 + 40 * f, 8 + 10 * f); hold(p, "Spear", "R", CFrame.Angles(rad(35 * f * math.sin(t * 9)), 0, 0)); face(p, "Spear", "happy")
  return lens(O, V(0.6, 4.4, -37.4), V(-0.4, 4.6, -36.2), V(-1.5, 4.8, -30), V(-1.5, 4.8, -30), u, T), 40
end)
-- s9 and a bow: Bow draws the string and smirks, the others behind him
shot(10.84, 11.95, "s9 bow", "throne", function(t, u, d, T)
  local _, _, b = throne(T, { bowClip = "breathing_idle" })
  -- the draw: bow arm straight at the throne, draw hand back to her cheek, head sighting down the arrow;
  -- filmed ~50 deg off the aim (from the front the arm pointed into the lens and hid her face)
  local k = ease(u / 0.55); bend(b, 0, 12 * k); head(b, -4 * k, -18 * k)
  arm(b, "L", 20 + 70 * k, 0); arm(b, "R", 20 + 78 * k, -42 * k)
  hold(b, "Bow", "L", CFrame.Angles(0, rad(90), 0)); face(b, "Bow", "happy")
  return lens(O, V(11.5, 4.3, -38.5), V(10.2, 4.4, -36.8), V(5.0, 4.2, -31), V(5.0, 4.2, -31), u, T), 42
end)
-- s10 I held a shield: Theo lifts the small round shield, gem in the middle; torn sleeve at his elbow
shot(11.95, 13.19, "s10 Theo lifts the shield", "throne", function(t, u, d, T)
  local _, _, _, th = throne(T, { theo = true, theoClip = "breathing_idle" })
  shieldHold(th, 30 + 32 * ease(u / 0.6)); head(th, -14, 0)
  return lens(O, V(5.8, 4.1, -38.6), V(4.7, 4.2, -36.6), V(1.6, 4.3, -30), V(1.6, 4.2, -30), u, T), 40
end)
-- s11 Just a shield: over the plain shield in his hands, the gem dull
shot(13.19, 14.07, "s11 just a shield", "throne", function(t, u, d, T)
  local _, _, _, th = throne(T, { theo = true, theoClip = "breathing_idle" })
  local m = shieldHold(th, 62); head(th, -20, 0)
  local c = m:GetPivot().Position - O
  return lens(O, c + V(2.2, 3.0, -6.6), c + V(1.9, 2.8, -6.0), c + V(-0.3, 0.6, 0), c + V(-0.3, 0.55, 0), u, T), 44
end)

---------------------------------------------------------------- s12-s67 (after v1_yes, 2026-12-16): shots.md rows, cuts = the plan's word starts
-- Sets: G guest room, SO stairs/upper hall (floor top y 30, tower stairs: step k at y 4+k, angle 90-27.7k deg round (0,-48)),
-- GO gate/town, CO cell (bars on z 0, back wall z -12, cot x 1.3-5.9 z -11.5..-9.3 top 1.6). Same helpers as V1.
local G, SO, GO, CO = V(23000, 40, 0), V(24000, 0, 0), V(26000, 0, 0), V(25000, 0, 0)
local HF = 30   -- upper hall floor (top)
-- every face texture loaded before the first frame (unloaded ones drew grey: Vera in s28/s31/s37 on the first sheet)
do local ids = {}; for _, id in FACES do ids[#ids + 1] = id end; pcall(function() game:GetService("ContentProvider"):PreloadAsync(ids) end) end


-- shot_mix 2026-12-16: 21 shots measured a size closer than the approved paper size; each is pulled back from its
-- subject by this factor (lens: the camera path moves out along the line to the look point; near: the distance grows)
local PULLS = { s20 = 1.55, s26 = 1.9, s31 = 1.4, s32 = 1.5, s33 = 2.1, s35 = 1.5, s38 = 1.8, s40 = 1.35,
   s46 = 1.45,  s49 = 1.45, s53 = 1.9, s60 = 1.95, s62 = 1.35, s66b = 1.8 }
local PULL = 1
local lens0 = lens
local function lens(base, p0, p1, l0, l1, u, T)
  if PULL ~= 1 then p0 = l0 + (p0 - l0) * PULL; p1 = l1 + (p1 - l1) * PULL end
  return lens0(base, p0, p1, l0, l1, u, T)
end
local shot0 = shot
-- near-static shots get a slow zoom-in (a push without moving the lens into anything; Back Row lesson, video_check motion)
local ZOOM = {}
for id in ("s28 s29 s30 s31 s32 s33 s34 s35 s36 s37 s37b s56 s57 s58 s59 s60 s61 s63a s63b s64 s65 s66a s67"):gmatch("%S+") do ZOOM[id] = true end
local ZOOM2 = { s12 = true, s14 = true, s17 = true, s18 = true, s19 = true, s47 = true, s48 = true, s50 = true, s51 = true, s52 = true, s53 = true }
local function shot(t0, t1, name, set, fn)
  local id = name:match("^(%S+)"); local k = PULLS[id] or 1
  return shot0(t0, t1, name, set, function(t, u, ...)
    PULL = k; local a, b = fn(t, u, ...); PULL = 1
    if ZOOM[id] and b then b = b * (1.05 - 0.10 * u) end   -- mid-shot size unchanged (shot_mix)
    -- the stillest held shots (V3 video_check motion 68%): a firmer zoom-in, same mid-shot size
    if ZOOM2[id] and b then b = b * (1.08 - 0.16 * u) end
    return a, b
  end)
end

-- solver camera: from the rig's real head, `ang` degrees off the way it faces, `dist` studs out, `dy` up; pulled in
-- in front of any wall on the way (hand-placed cameras in the narrow hall kept ending inside hair, heads and walls)
local function near(rig, ang, dist, dy, u, T, fov, drift)
  local h = rig.Head.Position + V(0, -0.35, 0)
  local f = rig:GetPivot().LookVector * V(1, 0, 1); f = f.Magnitude > 0.01 and f.Unit or V(0, 0, 1)
  local dir = (CFrame.Angles(0, rad(ang), 0):VectorToWorldSpace(f) * dist * PULL + V(0, dy, 0))
  local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = { rig.Parent, P }
  local hit = workspace:Spherecast(h, 0.9, dir, rp)
  local p = hit and (h + dir.Unit * math.max(1.5, hit.Distance - 0.4)) or (h + dir)
  local side = dir:Cross(V(0, 1, 0)).Unit * (drift or 0.35)
  return lens0(V(0, 0, 0), p - side, p + side, h, h, u, T), fov or 40
end
-- a part made once and reused (kept by `used` each frame)
local function part(key, make)
  local m = P:FindFirstChild(key)
  if not m then m = make(); m.Name = key; m.Parent = P end
  used[m] = true; return m
end
local function ball(key, d, col, mat)
  return part(key, function() local b = Instance.new("Part"); b.Shape = Enum.PartType.Ball; b.Size = V(d, d, d); b.Color = col
    b.Material = mat or Enum.Material.SmoothPlastic; b.Anchored = true; b.CanCollide = false; b.CanQuery = false; return b end)
end
local function block(key, size, col, mat)
  return part(key, function() local b = Instance.new("Part"); b.Size = size; b.Color = col; b.Material = mat or Enum.Material.SmoothPlastic
    b.Anchored = true; b.CanCollide = false; b.CanQuery = false; return b end)
end
-- soup bowl: a model of three parts, pivot at the base
local function bowl(key)
  return part(key, function()
    local m = Instance.new("Model")
    -- a white bowl: a flattened sphere whose lower half hides in the table (the wood cylinder read as a stump)
    local b = Instance.new("Part"); b.Name = "Bowl"; b.Size = V(1.6, 1.0, 1.6); b.Color = Color3.fromRGB(236, 230, 218)
    b.Material = Enum.Material.SmoothPlastic; b.Anchored = true; b.CanCollide = false; b.CanQuery = false; b.CFrame = CFrame.new(0, 0.05, 0); b.Parent = m
    local mh = Instance.new("SpecialMesh"); mh.MeshType = Enum.MeshType.Sphere; mh.Parent = b
    local rim = Instance.new("Part"); rim.Name = "Rim"; rim.Shape = Enum.PartType.Cylinder; rim.Size = V(0.06, 1.62, 1.62); rim.Color = Color3.fromRGB(70, 110, 170)
    rim.Material = Enum.Material.SmoothPlastic; rim.Anchored = true; rim.CanCollide = false; rim.CanQuery = false; rim.CFrame = CFrame.new(0, 0.42, 0) * CFrame.Angles(0, 0, rad(90)); rim.Parent = m
    local s = Instance.new("Part"); s.Name = "Soup"; s.Shape = Enum.PartType.Cylinder; s.Size = V(0.05, 1.35, 1.35); s.Color = Color3.fromRGB(214, 140, 60)
    s.Material = Enum.Material.SmoothPlastic; s.Anchored = true; s.CanCollide = false; s.CanQuery = false; s.CFrame = CFrame.new(0, 0.45, 0) * CFrame.Angles(0, 0, rad(90)); s.Parent = m
    local pe = Instance.new("ParticleEmitter"); pe.Name = "Steam"; pe.Texture = "rbxasset://textures/particles/smoke_main.dds"; pe.Color = ColorSequence.new(Color3.new(1, 1, 1))
    pe.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.2, 0.75), NumberSequenceKeypoint.new(1, 1) })
    pe.Size = NumberSequence.new(0.3, 0.9); pe.Lifetime = NumberRange.new(1.2, 1.8); pe.Rate = 8; pe.Speed = NumberRange.new(0.6, 1.0)
    pe.EmissionDirection = Enum.NormalId.Right; pe.SpreadAngle = Vector2.new(12, 12); pe.LightEmission = 0.1; pe.Parent = s
    for i = 1, 0 do   -- steam puffs read as bubbles: off
      local p = Instance.new("Part"); p.Name = "Steam" .. i; p.Shape = Enum.PartType.Ball; p.Size = V(0.35, 0.35, 0.35); p.Color = Color3.new(1, 1, 1)
      p.Material = Enum.Material.SmoothPlastic; p.Transparency = 0.8; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false; p.Parent = m
    end
    m.WorldPivot = CFrame.new(); return m   -- no PrimaryPart: PivotTo would take the cylinder's own turn and lay the bowl on its side
  end)
end
local function placeBowl(m, cf, t)
  m:PivotTo(cf)
  -- steam (zaiyh V3 note "fix the s63b steam"): soft smoke wisps driven by the video clock t; the ParticleEmitter
  -- simulated in real time between recorder frames, so it was empty or jumped
  local root = m:FindFirstChild("SteamRoot")
  if not root then
    local pe = m:FindFirstChild("Steam", true); if pe then pe.Enabled = false; pe:Clear() end
    root = Instance.new("Part"); root.Name = "SteamRoot"; root.Size = V(0.1, 0.1, 0.1); root.Transparency = 1
    root.Anchored = true; root.CanCollide = false; root.CanQuery = false; root.Parent = m
    for i = 1, 7 do
      local g = Instance.new("BillboardGui"); g.Name = "W" .. i; g.LightInfluence = 0; g.Adornee = root; g.Parent = root
      local im = Instance.new("ImageLabel"); im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1
      im.Image = "rbxasset://textures/particles/smoke_main.dds"; im.ImageColor3 = Color3.fromRGB(250, 248, 242); im.Parent = g
    end
  end
  root.CFrame = cf
  for i = 1, 7 do local k = (t * 0.32 + i / 7) % 1; local g = root["W" .. i]
    g.StudsOffsetWorldSpace = V(0.2 * math.sin(i * 2.1 + t * 1.1 + k * 3), 0.5 + 1.9 * k, 0.16 * math.cos(i * 1.7 + t * 0.9))
    local s = 0.55 + 1.2 * k; g.Size = UDim2.fromScale(s, s)
    g.ImageLabel.ImageColor3 = Color3.fromRGB(250, 248, 242); g.ImageLabel.ImageTransparency = 1 - 0.85 * math.sin(math.pi * k)   -- smoke_main is faint: 0.55 peak was invisible on stills; g.ImageLabel.Rotation = i * 51 + k * 50
  end
end
-- lights flicker (fire, torches): every PointLight/fire light under a model, round its own base brightness
local function flicker(model, T)
  for _, l in model:GetDescendants() do
    if l:IsA("PointLight") or l:IsA("SpotLight") then
      local b = l:GetAttribute("B0"); if not b then b = l.Brightness; l:SetAttribute("B0", b) end
      local ph = hash(l:GetFullName()) * 20
      l.Brightness = b * (0.82 + 0.12 * math.sin(T * 9 + ph) + 0.06 * math.sin(T * 23 + ph * 2))
    end
  end
end
local function gem(sh, glow)
  sh.GemCore.GemLight.Brightness = glow; sh.GemCore.Color = glow > 0.05 and Color3.fromRGB(60, 255, 120):Lerp(Color3.new(1, 1, 1), math.clamp(glow - 2, 0, 1) * 0.5) or Color3.fromRGB(25, 140, 60)
  sh.GemCore.Material = glow > 0.05 and Enum.Material.Neon or Enum.Material.Glass
  sh.GemCore.GemLight.Brightness = math.min(glow, 3) * 0.35; sh.GemCore.GemLight.Range = 4 + 2 * math.min(glow, 3)   -- light kept soft: at full it blew out his face
end
local function crack(sh, k)
  local cr = block("GemCrack", V(0.06, 0.05, 0.05), Color3.new(1, 1, 1), Enum.Material.Neon)
  local g = sh.GemCore
  cr.Size = V(0.14, 0.12, math.max(0.05, g.Size.X * 1.15 * k)); cr.Transparency = k > 0 and 0 or 1
  cr.CFrame = CFrame.lookAt(g.Position, g.Position + V(1, 1, 0)) * CFrame.new(0, 0, 0)
  cr.CFrame = CFrame.new(g.Position) * (sh:GetPivot() - sh:GetPivot().Position) * CFrame.new(0, 0, -g.Size.Z * 0.55) * CFrame.Angles(0, 0, rad(50)) * CFrame.Angles(0, rad(90), 0)
end
local function seat(r, x, y, z, tx, tz, hipA) put(r, x, y + 6, z, tx, tz, { y = y, dy = -1.5 }); hips(r, hipA or 90) end

---------------------------------------------------------------- GUEST ROOM
-- s12 Sometimes, when I was alone: night, the whole room, Theo small on the bed edge, the shield on his knees
local function bedTheo(t, T, faceEmo)
  local th = actor("Theo"); seat(th, G.X + 4.0, G.Y + 3.2, 3.2, G.X - 20, 3.2, 72)   -- between the bed posts (x 5, z 1.0 and 5.4); clip(th, "breathing_idle", T)
  bend(th, 10, 0); head(th, -20 + 3 * math.sin(T * 0.7), 4 * math.sin(T * 0.4)); arm(th, "L", 38, -8); arm(th, "R", 38, -8)
  face(th, "Theo", faceEmo or "sad2")
  local sh = prop("Shield", "Knees")
  local cf = th:GetPivot() * CFrame.new(0, -0.95, -1.35)
  sh:PivotTo(CFrame.lookAt(cf.Position, cf.Position + (cf.LookVector * 0.55 + V(0, 1, 0))))
  return th, sh
end
shot(14.07, 15.83, "s12 alone at night", "guestnight", function(t, u, d, T)
  flicker(workspace.SetGuestRoom.Fireplace, T)
  local _, sh = bedTheo(t, T); gem(sh, 0.15 + 0.1 * math.max(0, math.sin(T * 3)))
  return lens(G, V(-9.6, 3.6, 8.6), V(-8.9, 3.7, 7.9), V(4.0, 3.6, 2.4), V(4.0, 3.6, 2.4), u, T), 68   -- wide lens: pulled back it left the room
end)
-- s13 it hummed: the gem glows faintly, a soft pulse (clue 1)
shot(15.83, 16.67, "s13 it hummed", "guestnight", function(t, u, d, T)
  flicker(workspace.SetGuestRoom.Fireplace, T)
  local _, sh = bedTheo(t, T); local pulse = 0.5 + 0.5 * math.sin(t * 7.5 - 1.5)
  gem(sh, 0.5 + 1.6 * pulse)
  local c = sh.GemCore.Position - G
  return lens(G, c + V(-2.4, 1.9, 0.9), c + V(-2.05, 1.65, 0.75), c, c, u, T), 44
end)

-- day: Theo and Vera side by side on the bed edge, she sews his left sleeve
local function sewing(t, T, talking)
  local th = actor("Theo"); seat(th, G.X + 4.0, G.Y + 3.2, 3.2, G.X - 20, 3.2, 72)   -- between the bed posts; she stands at the bedside (two seated did not fit between the posts); clip(th, "breathing_idle", T)
  Act.apply(th, { LA = { 55, 55 } }); head(th, -14, -22 + 4 * math.sin(T)); face(th, "Theo", "happy")
  local v = actor("Vera"); put(v, G.X + 1.5, G.Y + 6, 4.4, G.X + 4.0, 3.2); clip(v, "breathing_idle", T + 1)
  local k = math.sin(t * 5.2)
  arm(v, "R", 60 + 14 * k, -14); arm(v, "L", 52, -22); head(v, -18, 8); bend(v, 8, 0)
  if talking then talk(v, "Vera", nil, t) else face(v, "Vera", "happy") end
  local nd = block("Needle", V(0.1, 0.1, 0.9), Color3.fromRGB(220, 220, 228), Enum.Material.Metal)
  nd.CFrame = limbCF(v, "Right Arm") * CFrame.new(0, -1.05, -0.2) * CFrame.Angles(rad(70), 0, 0)
  local th2 = block("Thread", V(0.06, 0.06, 1.4), Color3.fromRGB(240, 236, 230))
  local a, b = nd.Position, limbCF(th, "Left Arm") * V(0, -0.35, 0)
  th2.Size = V(0.06, 0.06, (a - b).Magnitude); th2.CFrame = CFrame.lookAt((a + b) / 2, b)
  return th, v, nd
end
-- s22a She fixed my: GUESTROOM day, Vera sews the tear in his sleeve, he watches her
shot(29.61, 30.21, "s22a she fixed my", "guestroom", function(t, u, d, T)
  sewing(t, T, true)
  return lens(G, V(-3.4, 5.0, -1.2), V(-2.8, 5.0, -0.8), V(3.0, 4.6, 3.6), V(3.0, 4.6, 3.6), u, T), 42
end)
-- s22b torn sleeve: the needle pulls thread through the torn elbow
shot(30.21, 31.03, "s22b torn sleeve", "guestroom", function(t, u, d, T)
  local th = sewing(t, T, true)
  local e = limbCF(th, "Left Arm") * V(0, -0.35, 0) - G
  local tear = block("Tear", V(0.05, 0.6, 0.45), Color3.fromRGB(28, 26, 30))
  local L = limbCF(th, "Left Arm"); tear.CFrame = L * CFrame.new(-0.51, -0.35, 0)
  local nd = block("Needle", V(0.1, 0.1, 0.9), Color3.fromRGB(220, 220, 228), Enum.Material.Metal); local pull = 0.5 + 0.5 * math.sin(t * 5.2)
  nd.CFrame = L * CFrame.new(-1.05 - 0.4 * pull, -0.3, -0.05) * CFrame.Angles(0, rad(90), 0)
  local thr = block("Thread", V(0.06, 0.06, 1.4), Color3.fromRGB(240, 236, 230))
  local a, b = nd.Position + L.RightVector * 0.45, (L * CFrame.new(-0.53, -0.35, 0)).Position
  thr.Size = V(0.06, 0.06, math.max(0.05, (a - b).Magnitude)); thr.CFrame = CFrame.lookAt((a + b) / 2, b)
  local cam = (L * CFrame.new(-2.4, 0.7, -1.2)).Position; local at = (L * CFrame.new(-0.8, -0.35, 0)).Position
  return lens(V(0, 0, 0), cam, cam + V(0, -0.1, 0), at, at, u, T), 44
end)
-- at the table: Theo on the near chair (x -7.7), Vera across (x -1.3); the bowl in front of him
local TB = 3.33   -- table top (relative to G)
local function table2(t, T, o)
  o = o or {}
  local th = actor("Theo"); seat(th, G.X - 7.7, G.Y + 2.05, -5, G.X, -5, 58); clip(th, "breathing_idle", T)
  local v = actor("Vera"); seat(v, G.X - 0.8, G.Y + 2.3, -5, G.X - 9, -5, 72)   -- her chair sits 0.5 back from the table (moved 2026-12-16: R6 legs did not fit under the top); clip(v, "breathing_idle", T + 0.7)
  if not o.noBowl then placeBowl(bowl("Bowl2"), CFrame.new(G + V(-5.9, TB, -5.1)), t) end
  local br = block("Bread", V(0.9, 0.45, 0.6), Color3.fromRGB(196, 140, 74), Enum.Material.Sand); br.CFrame = CFrame.new(G + V(-4.4, TB + 0.22, -5.9)) * CFrame.Angles(0, 0.5, 0)
  return th, v
end
-- s23 She brought me soup: her hands set a steaming bowl down on the table
shot(31.03, 31.96, "s23 soup", "guestroom", function(t, u, d, T)
  local th = actor("Theo"); seat(th, G.X - 7.7, G.Y + 2.05, -5, G.X, -5, 58); clip(th, "breathing_idle", T); face(th, "Theo", "happy")
  local v = actor("Vera"); put(v, G.X - 5.6, G.Y + 6, -2.1, G.X - 5.6, -20); clip(v, "breathing_idle", T)
  local k = ease(u / 0.6)
  bend(v, 10 + 16 * k, 0); arm(v, "R", 60 - 6 * k, -18); arm(v, "L", 60 - 6 * k, 18); head(v, -18, 0); face(v, "Vera", "happy")
  local y = TB + 0.9 * (1 - k)
  placeBowl(bowl("Bowl2"), CFrame.new(G + V(-5.6, y, -4.6)), t)
  local br = block("Bread", V(0.9, 0.45, 0.6), Color3.fromRGB(196, 140, 74), Enum.Material.Sand); br.CFrame = CFrame.new(G + V(-4.2, TB + 0.22, -5.7)) * CFrame.Angles(0, 0.5, 0)
  return lens(G, V(-3.4, 4.4, -9.4), V(-3.8, 4.3, -8.9), V(-5.6, TB + 0.6, -4.4), V(-5.6, TB + 0.4, -4.4), u, T), 40
end)
-- s24 She laughed at my bad jokes: Vera laughs, hand to mouth; Theo grins (his joke first)
shot(31.96, 33.57, "s24 she laughed", "guestroom", function(t, u, d, T)
  local th, v = table2(t, T)
  if u < 0.35 then talk(th, "Theo", nil, t) else face(th, "Theo", "happy") end
  arm(th, "R", 40 + 20 * math.sin(t * 4), 10)
  local k = ease((u - 0.3) / 0.25)
  if u > 0.3 then talk(v, "Vera", nil, t * 1.3) else face(v, "Vera", "happy") end
  arm(v, "R", 20 + 110 * k, -20 * k); bend(v, -2 * k + 2 * k * math.sin(t * 11), 0)   -- laughs leaning back: forward put her legs into the table; head(v, 8 * k, 0)
  return lens(G, V(-10.0, 5.2, -3.6), V(-9.7, 5.2, -3.9), V(-1.3, 4.6, -5), V(-1.3, 4.6, -5), u, T), 46   -- behind Theo: his shoulder and grin in front, her laugh across the table
end)
-- s25 Honestly, nobody had been that nice to me in years: close, soft smile (hold)
shot(33.57, 36.27, "s25 nobody that nice", "guestroom", function(t, u, d, T)
  local th = table2(t, T); face(th, "Theo", "happy"); head(th, -6 + 2 * math.sin(T * 0.8), 6 * math.sin(T * 0.5))
  local e = th.Head.Position - G
  return lens(G, e + V(3.4, -0.3, 0.8), e + V(2.6, -0.3, 0.6), e + V(0, -0.3, 0), e + V(0, -0.3, 0), u, T), 36
end)

---------------------------------------------------------------- STAIRS + UPPER HALL
local function hallFx(T) flicker(workspace.SetStairs, T) end
-- s26 On the third night, she showed me the castle: they walk the hall toward the tower, she points at the portraits
shot(36.27, 38.36, "s26 the castle", "stairs", function(t, u, d, T)
  hallFx(T)
  local zv = 16 - 3.0 * t
  local v = actor("Vera"); put(v, SO.X - 1.3, HF + 6, zv, SO.X - 1.3, -80); clip(v, "walk_in_place", t)
  local k = ease((u - 0.2) / 0.3); arm(v, "R", 30 + 62 * k, -40 * k); head(v, 0, -35 * k); talk(v, "Vera", nil, t)
  local th = actor("Theo"); put(th, SO.X + 1.4, HF + 6, zv + 1.4, SO.X + 1.4, -80); clip(th, "walk_in_place", t + 0.4); head(th, 0, -25 * k); face(th, "Theo", "happy")
  return lens(SO, V(2.6, HF + 4.4, zv - 11.5), V(2.4, HF + 4.4, zv - 12.6), V(0, HF + 4.2, zv), V(0, HF + 4.2, zv - 1), u, T), 46
end)
-- the tower stairs: a spot on step k (fractional) at radius rr, facing up the stairs
local function stairPos(k, rr)
  local a = rad(90 - 27.7 * k)
  local p = V(SO.X + rr * math.cos(a), 0, -48 + rr * math.sin(a))
  return p, V(math.sin(a), 0, -math.cos(a))
end
local function onStairs(r, k, rr, t)
  local p, f = stairPos(k, rr)
  -- feet glide from this step's height to the next one's (step-snapped heights read as pops in video_check)
  local function g(kk) local q = stairPos(kk, rr); return ground(q.X, q.Z, 4 + kk + 3) end
  local k0 = math.floor(k)
  local y = g(k0 + 0.5) + (g(k0 + 1.5) - g(k0 + 0.5)) * (k - k0) + 0.45
  r:PivotTo(CFrame.lookAt(V(p.X, y + 3, p.Z), V(p.X, y + 3, p.Z) + f)); clip(r, "walk_in_place", t)
  return V(p.X, y, p.Z)
end
-- s27 Halfway up the tower stairs: Vera ahead, Theo behind, lens low below them looking up
shot(38.36, 39.78, "s27 tower stairs", "stairs", function(t, u, d, T)
  hallFx(T)
  local kv = 19 + 1.1 * t
  local v = actor("Vera"); local pv = onStairs(v, kv, 5.4, t); face(v, "Vera", nil)
  local th = actor("Theo"); local pt = onStairs(th, kv - 1.6, 5.4, t + 0.5); face(th, "Theo", "happy"); head(th, 10, 0)
  local cp = stairPos(kv + 3.0, 5.0); local cy = 4 + kv + 3.0 + 2.6   -- ahead of them up the stairs: they climb toward the lens
  local mid = (pv + pt) / 2; mid = V(mid.X, 4 + kv - 0.8 + 3.45, mid.Z)   -- smooth height: the step-snapped feet made the look jump (video_check pops)
  return lens(V(0, 0, 0), V(cp.X, cy, cp.Z), V(cp.X, cy + 0.3, cp.Z), mid + V(0, 3.4, 0), mid + V(0, 3.6, 0), u, T), 60
end)
-- Vera at the top of the stairs, on the hall's tower end (z -33), looking down the hall: s28-s31, s48, s49
local VZ = -27   -- 8 studs inside the hall's tower arch (z -35): at -33 Theo stood in the arch wall
local function veraTop(T, turn)
  local v = actor("Vera"); put(v, SO.X - 0.8, HF + 6, VZ, SO.X - 0.8, 60); clip(v, "breathing_idle", T)
  head(v, -2, turn); bend(v, 0, turn * 0.25); face(v, "Vera", nil)
  return v
end
local function theoBehind(T, emo)
  local th = actor("Theo"); put(th, SO.X + 1.8, HF + 6, VZ - 2.6, SO.X + 0.5, 60); clip(th, "breathing_idle", T); face(th, "Theo", emo or "happy")
  local sh = shieldHold(th, 22); return th, sh
end
-- s28 she stopped and checked the hall: stops, turns her head left down the hall (clue 2)
local function check28(t, u, d, T)
  hallFx(T)
  local v = veraTop(T, 62 * ease(u / 0.45)); face(v, "Vera", "worried2")
  theoBehind(T)
  return lens(SO, V(3.6, HF + 4.6, VZ + 6.0), V(3.2, HF + 4.6, VZ + 5.2), V(-0.8, HF + 4.6, VZ), V(-0.8, HF + 4.6, VZ), u, T), 40
end
shot(39.78, 41.20, "s28 checked the hall", "stairs", check28)
-- s29 Both ways: small at the top of the long hall, she turns her head right
local function check29(t, u, d, T)
  hallFx(T)
  local v = veraTop(T, 62 - 124 * ease(u / 0.5)); face(v, "Vera", "worried2")
  theoBehind(T)
  return lens(SO, V(1.5, HF + 4.6, 24), V(1.4, HF + 4.6, 22.5), V(-0.5, HF + 4.2, VZ), V(-0.5, HF + 4.2, VZ), u, T), 40
end
shot(41.20, 41.94, "s29 both ways", "stairs", check29)
-- s30 Empty: the long hall from where she stands, torches, nobody
shot(41.94, 42.48, "s30 empty", "stairs", function(t, u, d, T)
  hallFx(T)
  return lens(SO, V(-1.0, HF + 4.6, VZ + 1.2), V(-1.0, HF + 4.6, VZ + 2.0), V(0, HF + 4.2, 40), V(0, HF + 4.2, 40), u, T), 46
end)
-- the trip: she pitches forward toward the stairs (her back to the hall) at u = 0, he lunges and catches her
local function trip(v, k)   -- k 0..1: upright to falling
  local cf = v:GetPivot()
  v:PivotTo(cf * CFrame.new(0, -0.5 * k, -1.6 * k) * CFrame.Angles(-rad(38 * k), 0, 0))
  arm(v, "R", 20 + 120 * k, 30 * k); arm(v, "L", 20 + 110 * k, 30 * k); head(v, 10 * k, 0)
end
local function vTurned(T)   -- she has turned back toward the stairs, Theo is between her and the landing
  local v = actor("Vera"); put(v, SO.X - 0.8, HF + 6, VZ, SO.X - 0.8, -80); clip(v, "breathing_idle", T); return v
end
local function trip31(t, u, d, T)
  hallFx(T)
  local v = vTurned(T); trip(v, ease(u / 0.75)); face(v, "Vera", "shocked2")
  local th = actor("Theo"); put(th, SO.X + 1.6, HF + 6, VZ - 4.2, SO.X - 0.6, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2"); shieldHold(th, 22)
  local kt = ease((u - 0.2) / 0.5); arm(th, "R", 20 + 60 * kt, -10); bend(th, 10 * kt, 0)
  return lens(V(0, 0, 0), V(SO.X + 0.6, HF + 3.8, VZ - 7.6), V(SO.X + 0.5, HF + 3.6, VZ - 7.2), V(SO.X - 0.8, HF + 3.2, VZ - 0.8), V(SO.X - 0.8, HF + 2.9, VZ - 1.4), u, T), 62   -- past his shoulder: she falls toward the lens
end
shot(42.48, 43.15, "s31 she tripped", "stairs", trip31)
-- s32 I dropped my shield: he lets it fall and lunges forward
shot(43.15, 44.28, "s32 dropped my shield", "stairs", function(t, u, d, T)
  hallFx(T)
  local v = vTurned(T); trip(v, 1); face(v, "Vera", "shocked2")
  local th = actor("Theo"); local k = ease((u - 0.25) / 0.5)
  put(th, SO.X + 1.6 - 1.4 * k, HF + 6, VZ - 4.2 + 1.0 * k, SO.X - 0.6, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2")
  bend(th, 26 * k, 0); arm(th, "R", 20 + 70 * k, -10); arm(th, "L", 20 + 70 * k, -10)
  local sh = prop("Shield", "Drop")
  local f = clamp((u - 0.2) / 0.35)
  local c0 = th:GetPivot() * CFrame.new(-1.2, -0.6, -0.6)
  sh:PivotTo(CFrame.new(c0.Position.X + 0.4 * f, math.max(HF + 0.15, c0.Position.Y - 3.4 * f * f), c0.Position.Z - 0.3 * f) * CFrame.Angles(-rad(80 * f), rad(20), 0))
  return near(th, 30, 7.0, 0.3, u, T, 50)
end)
-- the catch: he has her in both arms, she lies back across them looking up at him
local function caught(T, emo)
  local th = actor("Theo"); put(th, SO.X + 0.4, HF + 6, VZ - 3.1, SO.X - 0.6, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2")
  bend(th, 18, 0); arm(th, "R", 80, -16); arm(th, "L", 80, -16); head(th, -20, 0)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ - 0.2, SO.X - 0.5, -80); clip(v, "breathing_idle", T)
  v:PivotTo(v:GetPivot() * CFrame.new(0, -0.7, 0) * CFrame.Angles(rad(28), 0, 0)); head(v, 22, 0)
  face(v, "Vera", emo or "happy")
  local sh = prop("Shield", "Drop"); sh:PivotTo(CFrame.new(SO.X + 0.7, HF + 0.15, VZ - 3.4 + 1.3) * CFrame.Angles(-rad(80), rad(20), 0))
  return th, v
end
-- s33 and caught her: whip in; behind his back her own hand yanks her sleeve on the armour stand and tears it (clue 3)
local function catch33(t, u, d, T)
  hallFx(T)
  local th, v = caught(T, "shocked2")
  v:PivotTo(v:GetPivot() + V(0, 0, -0.5)); th:PivotTo(th:GetPivot() + V(0, 0, -0.4)); arm(th, "R", 68, -38); arm(th, "L", 68, -38); bend(th, 8, 0)
  local k = ease((u - 0.35) / 0.3)
  arm(v, "L", 40 + 70 * k, 60 * k)
  local rip = block("Rip", V(0.5, 0.9, 0.05), Color3.fromRGB(120, 20, 32), Enum.Material.Fabric)
  local hcf = limbCF(v, "Left Arm") * CFrame.new(0, -1.1, 0)
  rip.CFrame = hcf * CFrame.new(0, -0.3 * k, 0) * CFrame.Angles(0, 0, rad(30 * k)); rip.Transparency = u > 0.4 and 0 or 1
  return near(th, -40, 10.0 - 0.6 * ease(u / 0.5), 2.0, u, T, 70)   -- side on: both faces, his arms round her
end
shot(44.28, 45.15, "s33 caught her", "stairs", catch33)
-- s34 For one second, she smiled up at me: over his shoulder, small and sly (hold)
local function smile34(t, u, d, T)
  hallFx(T)
  local th, v = caught(T, "happy"); head(v, 22, 4 * math.sin(T))
  return near(v, 35, 3.6, 2.6, u, T, 40, 0.15)   -- from her side, high, down onto her face (behind his shoulder sat inside his arm)
end
shot(45.15, 47.37, "s34 she smiled", "stairs", smile34)
-- s35 Then she screamed: she shoves away from him, screaming
shot(47.37, 48.51, "s35 she screamed", "stairs", function(t, u, d, T)
  hallFx(T)
  local k = ease(u / 0.35)
  local th = actor("Theo"); put(th, SO.X + 0.4, HF + 6, VZ - 3.1, SO.X - 0.6, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2")
  arm(th, "R", 80 - 50 * k, -16); arm(th, "L", 80 - 50 * k, -16); bend(th, 18 - 18 * k, 0)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ - 0.7 + 0.8 * k, SO.X + 0.4, -80); clip(v, "breathing_idle", T)
  arm(v, "R", 90 - 40 * k, 10); arm(v, "L", 90 - 40 * k, 10); bend(v, -8 * k, 0); talk(v, "Vera", "shocked2", t)
  return lens(V(0, 0, 0), V(SO.X - 3.5, HF + 4.4, VZ - 2.6), V(SO.X - 3.4, HF + 4.4, VZ - 2.4), V(SO.X, HF + 3.6, VZ - 1.4), V(SO.X, HF + 3.6, VZ - 1.4), u, T), 70   -- side on: both full, her shove reads
end)
-- guards: knights running up the hall (from the far door) toward them
local function guards(t, z0, spd, stop)
  for i, g in { { -2.2, 0 }, { 2.0, 1.2 }, { -0.4, 3.0 }, { 3.6, 4.2 } } do
    local z = math.max(stop or -999, z0 + g[2] - spd * t)
    local r = actor("Knight", "Guard" .. i); put(r, SO.X + g[1], HF + 6, z, SO.X + g[1], -80); clip(r, "walk_in_place", t * 1.6 + i)
    bend(r, 8, 0); arm(r, "R", 15, 6); hold(r, "Spear", "R", CFrame.identity, "G" .. i); talk(r, "Knight", nil, t + i)
  end
end
-- s36 Guards came running: low, up the hall from behind the pair, the guards pour toward them
shot(48.51, 49.47, "s36 guards running", "stairs", function(t, u, d, T)
  hallFx(T)
  guards(t, 16, 9)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ + 0.4, SO.X + 0.4, 60); clip(v, "breathing_idle", T); talk(v, "Vera", "shocked2", t)
  local th = actor("Theo"); put(th, SO.X + 0.8, HF + 6, VZ - 3.1, SO.X + 0.8, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2")
  return lens(SO, V(4.6, HF + 4.6, VZ - 5.0), V(4.4, HF + 4.6, VZ - 4.2), V(0, HF + 4.0, 10), V(0, HF + 4.0, 8), u, T), 46
end)
-- Vera down on her knees crying, the guards round her
local function veraKneel(t, T, up)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ + 0.4, SO.X + 2, VZ - 6); Act.play(v, "cry", 0.5 + t, { ph = T })
  Act.apply(v, { RL = -62, LL = 52, DY = -0.8 }); talk(v, "Vera", "sad2", t)
  if up then head(v, 6, 0); arm(v, "L", 70, -30); arm(v, "R", 70, -30) end
  guards(0, VZ + 6.5, 0)
  return v
end
-- s37 She was crying
shot(49.47, 50.20, "s37 she was crying", "stairs", function(t, u, d, T)
  hallFx(T)
  local v = veraKneel(t, T)
  return near(v, 24, 6.0, 0.8, u, T, 40)
end)
-- s37b holding her ripped sleeve: she lifts her face, the torn sleeve clutched to her chest (clue 3)
shot(50.20, 51.49, "s37b ripped sleeve", "stairs", function(t, u, d, T)
  hallFx(T)
  local v = veraKneel(t, T, true)
  local rip = block("Rip", V(0.5, 0.9, 0.05), Color3.fromRGB(120, 20, 32), Enum.Material.Fabric)
  rip.Color = Color3.fromRGB(120, 20, 32)   -- her own red sleeve, torn: a hanging flap and bare arm through the gap
  rip.CFrame = limbCF(v, "Left Arm") * CFrame.new(-0.55, -0.2, 0) * CFrame.Angles(0, 0, rad(25))
  local gap = block("RipGap", V(0.05, 0.5, 0.55), Color3.fromRGB(234, 196, 160), Enum.Material.SmoothPlastic)
  gap.CFrame = limbCF(v, "Left Arm") * CFrame.new(-0.51, 0.1, 0)
  return near(v, -20, 5.0, 0.4, u, T, 40)
end)
-- s38 "He grabbed me!": past a guard, Vera points at Theo, sobbing; Theo frozen between two guards
shot(51.49, 52.68, "s38 he grabbed me", "stairs", function(t, u, d, T)
  hallFx(T)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ + 0.4, SO.X + 1.2, VZ - 3.4); Act.play(v, "point", t, { ph = T }); talk(v, "Vera", "sad2", t)
  local th = actor("Theo"); put(th, SO.X + 1.2, HF + 6, VZ - 3.4, SO.X - 0.5, VZ + 0.4); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2")
  guards(0, VZ + 6.5, 0)
  return near(v, -48, 6.0, 0.3, u, T, 60)
end)
-- s39/s40 "I caught you. You fell.": hands up, pleading, talking
local function plead(t, u, T, close)
  hallFx(T)
  local th = actor("Theo"); put(th, SO.X + 1.2, HF + 6, VZ - 3.4, SO.X - 0.5, VZ + 0.4); clip(th, "breathing_idle", T)
  arm(th, "R", 62 + 8 * math.sin(t * 6), -30); arm(th, "L", 62 + 8 * math.sin(t * 6 + 1), -30); talk(th, "Theo", "worried2", t)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ + 0.4, SO.X + 1.2, VZ - 3.4); Act.play(v, "cry", 1 + t, { ph = T }); face(v, "Vera", "sad2")
  guards(0, VZ + 6.5, 0)
  return near(th, close and 48 or 40, close and 4.2 or 7.0, 0.2, u, T, close and 36 or 40)
end
shot(52.68, 53.63, "s39 I caught you", "stairs", function(t, u, d, T) return plead(t, u, T, false) end)
shot(53.63, 54.30, "s40 you fell", "stairs", function(t, u, d, T) return plead(t, u, T, true) end)

---------------------------------------------------------------- THRONE again: the judgement
-- s14 An old king stood over us: low, looking up at the King on the dais, Vera beside the throne
shot(16.67, 18.36, "s14 old king", "thronelit", function(t, u, d, T)
  throne(T)
  return lens(O, V(-3.2, 2.4, -48.6), V(-3.0, 2.6, -50.0), V(1.2, 9.2, -68), V(1.2, 9.4, -68), 1 - u, T), 46
end)
-- s15 "Welcome, heroes.": spreads his arms, talking
shot(18.36, 19.66, "s15 welcome heroes", "thronelit", function(t, u, d, T)
  throne(T); local king = A.King
  local k = ease(u / 0.5); arm(king, "R", 20 + 55 * k, 38 * k); arm(king, "L", 20 + 55 * k, -38 * k); head(king, 4, 0); talk(king, "King", nil, t)
  return lens(O, V(1.2, 8.6, -60.4), V(0.9, 8.7, -61.6), V(0, 9.7, -69.3), V(0, 9.7, -69.3), u, T), 40
end)
-- s16 "Monsters burn a new village every night.": over the King's shoulder out of the tall window
shot(19.66, 21.64, "s16 villages burn", "thronelit", function(t, u, d, T)
  throne(T); local king = A.King; talk(king, "King", nil, t); head(king, 0, -40)
  return lens(O, V(6.4, 13.0, -70.8), V(6.6, 13.0, -71.3), V(64, 24, -146), V(64, 25, -146), u, T), 40   -- behind the throne, out of the right window onto the burning village   -- the left window (Vera's chair blocks the right)
end)
-- s17 You four are the only ones: he points down at the four, grave
shot(21.64, 23.42, "s17 you four", "thronelit", function(t, u, d, T)
  throne(T); local king = A.King
  local k = ease(u / 0.4); arm(king, "R", 20 + 62 * k, -6); head(king, -10, 0); bend(king, 6 * k, 0); talk(king, "King", nil, t)
  return lens(O, V(4.6, 8.4, -62.4), V(4.0, 8.5, -63.4), V(0, 9.6, -69.3), V(0, 9.6, -69.3), u, T), 40
end)
-- s18 who can save our world.": over his shoulder, the four look up at him, the circle at their feet
shot(23.42, 24.93, "s18 save our world", "thronelit", function(t, u, d, T)
  throne(T, { theoFace = "shocked2", swordFace = "shocked2", spearFace = "shocked2", bowFace = "shocked2" }); talk(A.King, "King", nil, t)
  for _, n in { "Sword", "Spear", "Bow", "Theo" } do head(A[n], 14, 0) end
  return lens(O, V(-1.4, 10.4, -66.0), V(-1.4, 10.2, -65.0), V(0, 4.6, -30), V(0, 4.6, -30), u, T), 38
end)
-- s19 Then every knight in the room knelt to us: a wave down the aisle, from the far end toward the lens
shot(24.93, 27.19, "s19 knights knelt", "thronelit", function(t, u, d, T)
  throne(T)
  for i, z in { -12, -2, 8, 18, 28, 38 } do
    for _, s in { -1, 1 } do local r = A["Knight" .. i .. s]
      local tk = t - (38 - z) * 0.022
      Act.play(r, "kneel", tk, { ph = T + i }); arm(r, "R", 15, 6); hold(r, "Spear", "R", CFrame.identity, "K" .. i .. s)
    end
  end
  return lens(O, V(-2.6, 2.6, -21), V(-2.6, 2.8, -19), V(2.0, 3.8, 30), V(2.0, 3.8, 30), u, T), 46
end)
local function knelt(T)   -- the knights after s19: all down on one knee
  for i, z in { -12, -2, 8, 18, 28, 38 } do
    for _, s in { -1, 1 } do local r = A["Knight" .. i .. s]; Act.play(r, "kneel", 5, { ph = T + i }); arm(r, "R", 15, 6); hold(r, "Spear", "R", CFrame.identity, "K" .. i .. s) end
  end
end
-- s20 His daughter, Princess Vera: she walks down the dais steps
shot(27.19, 28.54, "s20 princess Vera", "thronelit", function(t, u, d, T)
  throne(T); knelt(T)
  local z = -51.0 + 3.2 * t   -- on the floor below the dais steps (they reach z -52) (on the steps her feet went through them)
  local v = A.Vera; put(v, O.X + 3.2, 10, z, O.X + 1.5, 0); clip(v, "walk_in_place", t); face(v, "Vera", "happy"); head(v, 0, 0)
  local hp = v.Head.Position - O
  return near(v, 25, 6.5, -0.6, u, T, 42)
end)
-- s21 came straight to me: she stops in front of Theo and smiles; he looks away, shy
shot(28.54, 29.61, "s21 straight to me", "thronelit", function(t, u, d, T)
  throne(T, { theoFace = "happy" }); knelt(T)
  local v = A.Vera; put(v, O.X + 1.5, 10, -32.4, O.X + 1.5, 0); clip(v, "breathing_idle", T); talk(v, "Vera", nil, t)
  head(A.Theo, -10, 30 * ease(u / 0.5))
  return lens(O, V(-1.6, 9.0, -45.0), V(-1.0, 9.0, -44.6), V(1.0, 4.2, -30.8), V(1.0, 4.2, -30.8), u, T), 40   -- from the throne side, past her shoulder to his face: the heroes stand in a line at z -30.2, so both sides and his back were blocked
end)
-- s41 The king didn't even ask: Theo on his knees held by two guards below the dais; the King turns his back
shot(54.30, 55.74, "s41 the king didn't ask", "thronelit", function(t, u, d, T)
  throne(T, { noTheo = true, swordFace = "sad2", spearFace = "sad2", bowFace = "sad2" }); knelt(T)
  local th = actor("Theo"); put(th, O.X, 6, -48, O.X, -80); Act.play(th, "kneel", 2, { ph = T }); face(th, "Theo", "shocked2"); head(th, 18, 0)
  arm(th, "R", 30, 30); arm(th, "L", 30, 30)
  for _, s in { -1, 1 } do local g = actor("Knight", "Hold" .. s); put(g, O.X + s * 1.9, 6, -47.2, O.X + s * 1.9, -80); clip(g, "breathing_idle", T); arm(g, s < 0 and "L" or "R", 40, -40) end
  local king = A.King; local k = ease((u - 0.25) / 0.5)
  put(king, O.X, 10, -66.5, O.X + 60 * math.sin(math.pi * k), -66.5 + 60 * math.cos(math.pi * k)); clip(king, "breathing_idle", T); face(king, "King", "sad2")
  return lens(O, V(0.3, 5.4, -38.5), V(0.2, 5.4, -39.2), V(0, 8.0, -60), V(0, 8.3, -60), u, T), 50   -- low behind him, between the guards
end)
-- s42 The other three heroes looked at the floor
shot(55.74, 57.50, "s42 looked at the floor", "thronelit", function(t, u, d, T)
  local s, p, b = throne(T, { noTheo = true, swordFace = "sad2", spearFace = "sad2", bowFace = "sad2" }); knelt(T)
  local k = ease(u / 0.5)
  head(s, -22 * k, 18 * k); head(p, -26 * k, -10 * k); head(b, -20 * k, -24 * k)
  return lens(O, V(-11.5, 4.4, -40.5), V(-10.7, 4.4, -39.5), V(-0.5, 4.2, -30), V(-0.5, 4.2, -30), u, T), 40
end)

---------------------------------------------------------------- GATE + TOWN
local function crowd(T, zc, fruit, maxOff, minOff)
  local C = { { "Maid1", -5.6, -6, "TownA" }, { "Maid2", 4.6, -4, "TownB" }, { "Knight", -6.4, 4, "TownC" }, { "Maid1", 6.2, 6, "TownD" },
    { "Maid2", -5.2, 12, "TownE" }, { "Knight", 5.6, 14, "TownF" }, { "Maid1", -6.8, 20, "TownG" }, { "Maid2", 6.6, 22, "TownH" },
    { "Knight", -4.8, -12, "TownI" }, { "Maid1", 4.8, -13, "TownJ" } }
  for i, c in C do if (maxOff and c[3] > maxOff) or (minOff and c[3] < minOff) then continue end; local r = actor(c[1], c[4]); put(r, GO.X + c[2], 5, zc + c[3], GO.X, zc + c[3] * 0.4); clip(r, i % 2 == 0 and "yelling" or "standing_arguing", T + i)
    if c[1] ~= "Knight" then talk(r, c[1], nil, T + i) end end
end
local function dragged(T, z, walkT)
  local th = actor("Theo"); put(th, GO.X, 5, z, GO.X, z + 40); clip(th, "walk_in_place", walkT); bend(th, 12, 0); head(th, -18, 0); face(th, "Theo", "sad2")
  shieldHold(th, 44)
  for _, s in { -1, 1 } do local g = actor("Knight", "Drag" .. s); put(g, GO.X + s * 2.5, 5, z - 0.4, GO.X + s * 2.5, z + 40); clip(g, "walk_in_place", walkT + 0.2 * s)
    arm(g, s < 0 and "L" or "R", 55, -30) end
  return th
end
-- s43 They dragged me out the gate: low, outside the gatehouse; the guards drag him under the portcullis
shot(57.50, 58.60, "s43 out the gate", "gate", function(t, u, d, T)
  flicker(workspace.SetGateTown.Gatehouse, T)
  local th = dragged(T, 1.5 + 3.4 * t, t); shieldHold(th, 12); head(th, -6, 0); crowd(T, 30, nil, nil, -3)
  return lens(GO, V(2.6, 2.2, 23.5), V(2.4, 2.3, 22.0), V(0, 7.0, 3), V(0, 7.0, 4.5), u, T), 62
end)
-- s44 and through the town: the street packed, stalls, everyone jeering
shot(58.60, 59.69, "s44 through the town", "gate", function(t, u, d, T)
  local z = 31 + 3.4 * t; dragged(T, z, t); crowd(T, 36, nil, 15)   -- the two far ones stood beside the lens   -- the fountain (z 50-66) behind the lens's subject, not in his path
  return lens(GO, V(-10.0, 9.0, 63.0), V(-9.6, 8.8, 61.6), V(0, 4.4, z), V(0, 4.4, z + 1), u, T), 62   -- high, past the fountain
end)
-- fruit: from a thrower in the crowd to his right shoulder, splat from u = hit
local function fruit(th, from, k, key)
  local tgt = limbCF(th, "Torso") * V(-0.7, 0.75, -0.4)
  local f = ball("Fruit" .. key, 0.55, Color3.fromRGB(150, 50, 30))
  if k < 1 then f.Position = from:Lerp(tgt, k) + V(0, 2.2 * math.sin(math.pi * k), 0); f.Transparency = 0 else f.Transparency = 1 end
  local sp = block("Splat" .. key, V(0.9, 0.7, 0.08), Color3.fromRGB(140, 46, 28), Enum.Material.Slate)
  sp.Transparency = k < 1 and 1 or 0.05
  sp.CFrame = limbCF(th, "Torso") * CFrame.new(-0.62, 0.6, -0.52) * CFrame.Angles(0, 0, rad(25))
  return tgt
end
-- s45a People threw rotten: fruit splats on his hoodie, he flinches
shot(59.69, 60.44, "s45a rotten fruit", "gate", function(t, u, d, T)
  local z = 35; local th = dragged(T, z, t * 0.5); crowd(T, 36)
  local k = clamp(u / 0.55); fruit(th, GO + V(-5.6, 5.5, z + 6), k, "A")
  if k >= 1 then local fl = ease((u - 0.55) / 0.2); head(th, -10, 40 * fl); bend(th, 12 - 10 * fl, -10 * fl); face(th, "Theo", "shocked2") end
  return lens(GO, V(-4.0, 4.6, z + 6.2), V(-3.6, 4.6, z + 5.4), V(0, 4.4, z), V(0, 4.4, z), u, T), 40
end)
-- s45b fruit at me: close, low: the splat on his hoodie shoulder
shot(60.44, 61.39, "s45b splat", "gate", function(t, u, d, T)
  local z = 35; local th = dragged(T, z, t * 0.5); crowd(T, 36); head(th, -10, 40); face(th, "Theo", "shocked2")
  local tg = fruit(th, V(0, 0, 0), 1, "A") - GO
  local f2 = clamp((u - 0.4) / 0.4); fruit(th, GO + V(5.8, 5.6, z + 7), f2, "B")
  return lens(GO, tg + V(-2.0, 0.2, 2.6), tg + V(-1.7, 0.2, 2.2), tg, tg, u, T), 42
end)

---------------------------------------------------------------- CELL + VOID
-- the cell door: the bars x 0.1..2.5 swing on a hinge at x -0.3 (open = into the corridor)
local DOOR = { ["0.1"] = 1, ["0.9"] = 1, ["1.7"] = 1, ["2.5"] = 1 }
local function door(ang)
  for _, b in workspace.SetCellVoid.CellTheo:GetChildren() do
    if b.Name == "Bar" then
      local c0 = b:GetAttribute("CF0"); if not c0 then c0 = b.CFrame; b:SetAttribute("CF0", c0) end
      local key = string.format("%.1f", c0.Position.X - CO.X)
      if DOOR[key] then local h = CFrame.new(CO.X - 0.3, c0.Position.Y, 0); b.CFrame = h * CFrame.Angles(0, -rad(ang), 0) * h:Inverse() * c0
      else b.CFrame = c0 end
    end
  end
end
local function cellFx(T) flicker(workspace.SetCellVoid.Corridor, T) end
local function plug(open, leakB)   -- the back wall's crack plug: 0 shut, 1 gone (stones fall away into the void)
  -- the Leak light is set every frame: left at 8 after the wall opened it blew Theo out white in every later cell shot
  local lk = workspace.SetCellVoid.CellTheo.Crack.Plug:FindFirstChild("Leak", true)
  local ll = lk and lk:FindFirstChildWhichIsA("PointLight", true); if ll then ll.Brightness = leakB or (open >= 1 and 0.6 or 0) end
  for i, p in workspace.SetCellVoid.CellTheo.Crack.Plug:GetDescendants() do
    if p:IsA("BasePart") and p.Name ~= "Leak" then
      local c0 = p:GetAttribute("CF0"); if not c0 then c0 = p.CFrame; p:SetAttribute("CF0", c0) end
      local dl = hash(p:GetFullName()) * 0.35; local f = clamp((open - dl) / (1 - dl))
      p.CFrame = c0 * CFrame.new(0, -9 * f * f, 0) + V(0, 0, -6 * f); p.Transparency = f >= 1 and 1 or 0
    elseif p:IsA("BasePart") then local t0 = p:GetAttribute("T0"); if not t0 then t0 = p.Transparency; p:SetAttribute("T0", t0) end; p.Transparency = open >= 1 and 1 or t0
    end
  end
end
-- Theo on the cot, legs along it toward -x, back to the wall side; the shield leans on the back wall by his legs
local function cot(T, emo)
  local th = actor("Theo"); seat(th, CO.X + 5.1, CO.Y + 1.6, -10.4, CO.X - 20, -10.4); clip(th, "breathing_idle", T)
  face(th, "Theo", emo or "sad2")
  local sh = prop("Shield", "Cell"); sh:PivotTo(CFrame.lookAt(CO + V(2.6, 2.9, -11.35), CO + V(2.6, 3.2, -6))); gem(sh, 0.12); crack(sh, 0)
  return th, sh
end
-- s46 Then they locked me: the corridor, guards shove Theo through the open door into the last cell
shot(61.39, 62.11, "s46 locked me", "cell", function(t, u, d, T)
  cellFx(T); door(100); plug(0)
  local th = actor("Theo"); put(th, CO.X + 1.3, 3, 2.6 - 4.8 * u, CO.X + 1.3, -20); clip(th, "walk_in_place", t); bend(th, 14, 0); face(th, "Theo", "shocked2")
  for i, s in { -1, 1 } do local g = actor("Knight", "Drag" .. s); put(g, CO.X + 1.3 + s * 1.7, 3, 4.4 - 1.6 * u, CO.X + 1.3, -20); clip(g, "breathing_idle", T + i)
    arm(g, s < 0 and "L" or "R", 80 - 30 * u, -20) end
  local sh = prop("Shield", "Cell"); sh:PivotTo(CFrame.new(0, -900, 0))
  return lens(CO, V(-22, 2.6, 5.0), V(-20.5, 2.7, 4.8), V(1.6, 4.2, 0.6), V(1.6, 4.2, 0.6), u, T), 44
end)
-- s46b in a cell: outside the bars, a guard tosses his shield in, then the door slams in front of his face
shot(62.11, 63.39, "s46b in a cell", "cell", function(t, u, d, T)
  cellFx(T); plug(0)
  door(40 * (1 - ease((u - 0.1) / 0.8)))   -- starts 40 deg open: a 100 deg swing in one shot crossed the lens in 3 frames (video_check pops)
  local th = actor("Theo"); put(th, CO.X + 1.2, 3, -2.2, CO.X + 1.2, 20); clip(th, "breathing_idle", T); face(th, "Theo", u > 0.6 and "sad2" or "shocked2")
  local g = actor("Knight", "Drag1"); put(g, CO.X + 3.4, 3, 2.6, CO.X + 1, -20); clip(g, "breathing_idle", T)
  local k = ease(u / 0.25); arm(g, "R", 40 + 60 * k, 0)
  local f = clamp((u - 0.15) / 0.3)
  local sh = prop("Shield", "Cell"); gem(sh, 0.1)
  local a, b = CO + V(3.0, 5.0, 1.6), CO + V(3.6, 0.9, -5.4)
  sh:PivotTo(CFrame.new(a:Lerp(b, f) + V(0, 1.5 * math.sin(math.pi * f), 0)) * CFrame.Angles(rad(-90 * f), rad(200 * f), 0))
  return lens(CO, V(1.6, 4.6, 6.4), V(1.56, 4.6, 6.0), V(1.2, 4.6, -2.2), V(1.2, 4.6, -2.2), u, T), 48   -- short push: the bars near the lens made a 1-stud push read as pops
end)
-- s47 That's when I got it: sitting on the cot, eyes widen
shot(63.39, 64.99, "s47 I got it", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th = cot(T); local k = ease((u - 0.4) / 0.3); head(th, -22 + 24 * k, 0); bend(th, 14 - 10 * k, 0)
  if u > 0.5 then face(th, "Theo", "shocked2") end
  return lens(CO, V(1.4, 3.6, -7.8), V(1.8, 3.6, -8.4), V(5.1, 3.8, -10.4), V(5.1, 3.8, -10.4), u, T), 40
end)
-- replays (cold, drained): stairsfb = the stairs drained
shot(64.99, 66.25, "s48 replay hall", "stairsfb", function(t, u, d, T) return check29(t, u, d, T) end)
shot(66.25, 67.69, "s49 replay trip", "stairsfb", function(t, u, d, T)
  hallFx(T)
  local v = vTurned(T); trip(v, ease(u / 0.6)); face(v, "Vera", "shocked2")
  local th = actor("Theo"); put(th, SO.X + 1.6, HF + 6, VZ - 4.2, SO.X - 0.6, 60); clip(th, "breathing_idle", T); face(th, "Theo", "shocked2"); shieldHold(th, 22)
  return near(th, -26, 7.5, 0.2, u, T, 50)
end)
-- s50 She didn't trip: close, realisation, jaw tight
shot(67.69, 69.11, "s50 she didn't trip", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th = cot(T, "worried2"); head(th, 2, 0); bend(th, 4, 0)
  local e = th.Head.Position - CO
  return lens(CO, e + V(-3.4, 0.1, 0.8), e + V(-2.6, 0.1, 0.6), e, e, u, T), 34
end)
-- s51 She picked me: replay, her sly smile in his arms (over his shoulder, drained)
shot(69.11, 70.56, "s51 she picked me", "stairsfb", function(t, u, d, T) return smile34(t, u, d, T) end)
-- s52 I still don't know why: Theo small in the dark cell, the torch down the corridor (hold)
shot(70.56, 72.44, "s52 don't know why", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th = cot(T); head(th, -24, 0); bend(th, 16, 0)
  return lens(CO, V(-1.6, 2.8, 7.4), V(-1.3, 2.8, 7.0), V(4.4, 3.0, -10.2), V(4.4, 3.0, -10.2), u, T), 56   -- wider lens, not pulled (pulled, it went through the corridor wall)
end)
-- s53 I sat in the dark for hours: he hugs his knees, torch flicker
local function hug(th, T) arm(th, "R", 48, -16); arm(th, "L", 48, -16); bend(th, 26, 0); head(th, -24 + 2 * math.sin(T * 0.6), 0) end
shot(72.44, 73.81, "s53 sat in the dark", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th, sh = cot(T); hug(th, T); gem(sh, 0.12)
  return lens(CO, V(3.6, 4.8, -5.4), V(3.8, 4.8, -5.9), V(4.8, 3.6, -10.4), V(4.8, 3.4, -10.4), u, T), 44
end)
-- s54 until my shield: he lifts his head toward the shield beside him
shot(73.81, 74.76, "s54 until my shield", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th, sh = cot(T, "worried2"); hug(th, T); local k = ease(u / 0.6); head(th, -24 + 18 * k, 38 * k); bend(th, 26 - 12 * k, 0)
  gem(sh, 0.2 + 0.8 * k)
  return near(th, 40, 7.0, 0.8, u, T, 56)
end)
-- s54b started to hum: over the shield, the gem brighter each pulse (clue 1 paid)
shot(74.76, 75.77, "s54b started to hum", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th, sh = cot(T, "worried2"); hug(th, T); arm(th, "R", 8, 0); arm(th, "L", 8, 0); bend(th, 4, 0); head(th, -6, 38)
  local pulse = math.max(0, math.sin(t * 9)); gem(sh, 0.8 + (1 + 2.2 * u) * pulse)
  local c = sh.GemCore.Position - CO
  return lens(CO, c + V(-1.8, 0.5, 1.9), c + V(-1.5, 0.45, 1.6), c, c, u, T), 40   -- from the open side: from the front his arm covered the gem
end)
-- s55a The gem in: close, the gem cracks, light leaks through the crack
shot(75.77, 76.32, "s55a gem cracks", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th, sh = cot(T, "shocked2"); hug(th, T); arm(th, "R", 8, 0); arm(th, "L", 8, 0); bend(th, 4, 0); head(th, -6, 38)
  local k = ease(u / 0.5); gem(sh, 2 + 1.5 * k); crack(sh, k)
  local c = sh.GemCore.Position - CO
  return lens(CO, c + V(-1.3, 0.4, 1.2), c + V(-1.1, 0.35, 1.0), c, c, u, T), 40
end)
-- s55b the middle cracked: light spills up over his face
shot(76.32, 76.95, "s55b light on his face", "cell", function(t, u, d, T)
  cellFx(T); door(0); plug(0)
  local th, sh = cot(T, "shocked2"); head(th, -10, 40); bend(th, 10, 0); arm(th, "R", 30, -10); arm(th, "L", 30, -10)
  gem(sh, 3.6); crack(sh, 1)
  return lens(CO, V(2.2, 3.7, -7.0), V(2.4, 3.8, -7.5), V(4.6, 4.4, -10.6), V(4.6, 4.4, -10.6), u, T), 40
end)
-- s56 and the wall behind me opened: low behind Theo, the back wall splits, stones fall away, starlight floods in
shot(76.95, 78.87, "s56 the wall opened", "cellvoid", function(t, u, d, T)
  cellFx(T); door(0)
  local k = ease(u / 0.8); plug(k, 0.4 + 1.6 * math.sin(math.pi * math.min(k, 1)) + 0.6 * k)
  local th = actor("Theo"); put(th, CO.X + 2.8, 3, -7.8, CO.X + 2.4, -40); Act.play(th, "startled", t, { ph = T }); face(th, "Theo", "shocked2")
  local sh = prop("Shield", "Cell"); sh:PivotTo(CFrame.lookAt(CO + V(4.6, 2.9, -11.35), CO + V(4.6, 3.2, -6))); gem(sh, 3.6); crack(sh, 1)
  return lens(CO, V(-2.0, 4.2, 7.4), V(-1.7, 4.3, 6.8), V(2.0, 5.2, -12), V(2.0, 5.6, -12), u, T), 64   -- wide from the corridor, through the bars
end)
-- the opening done: Theo at the edge, the void beyond
local function edge(T, z, emo)
  plug(1); door(0)
  local th = actor("Theo"); put(th, CO.X + 2, 3, z or -10.8, CO.X + 2, -60); clip(th, "breathing_idle", T); face(th, "Theo", emo or "shocked2")
  local sh = prop("Shield", "Cell"); sh:PivotTo(CFrame.lookAt(CO + V(4.6, 2.9, -11.35), CO + V(4.6, 3.2, -6))); gem(sh, 2.4); crack(sh, 1)
  return th, sh
end
-- s57 Stars: through the opening, an endless star field
shot(78.87, 79.63, "s57 stars", "cellvoid", function(t, u, d, T)
  edge(T)
  return lens(CO, V(2.0, 5.0, -12.6), V(2.0, 5.2, -14.4), V(2.0, 9.0, -200), V(2.0, 12.0, -200), u, T), 50
end)
-- s58 Silence: Theo silhouetted in the opening
shot(79.63, 80.37, "s58 silence", "cellvoid", function(t, u, d, T)
  edge(T)
  return lens(CO, V(4.0, 2.8, -0.6), V(3.8, 2.8, -1.2), V(1.6, 6.6, -14), V(1.6, 6.6, -14), u, T), 60   -- low and wide: him small in the opening
end)
-- s59 Nothing but space: deep space, the cell a tiny box of light behind him
shot(80.37, 81.61, "s59 nothing but space", "cellvoid", function(t, u, d, T)
  edge(T)
  return lens(CO, V(2.4, 8.0, -52), V(2.4, 8.6, -60), V(2.0, 4.6, -11), V(2.0, 4.6, -11), u, T), 46
end)
-- s60 A calm, old voice came out of it: he looks up into the stars, lit blue
shot(81.61, 83.77, "s60 a calm old voice", "cellvoid", function(t, u, d, T)
  local th = edge(T); head(th, 14 + 4 * ease(u), 6 * math.sin(T * 0.7))
  return lens(CO, V(2.6, 3.2, -17.0), V(2.5, 3.3, -16.2), V(2.0, 5.2, -10.8), V(2.0, 5.2, -10.8), u, T), 40
end)
-- the voice's glow out in the void, gathering
local function glow(k)
  local g = ball("VoiceGlow", 10, Color3.fromRGB(150, 170, 255), Enum.Material.Neon); g.CastShadow = false
  g.Position = CO + V(2, 10, -70); g.Transparency = 1 - 0.55 * k; g.Size = V(1, 1, 1) * (4 + 8 * k)
end
-- s61 "They took everything from you.: past Theo's back, a faint glow gathers in the stars
shot(83.77, 85.63, "s61 took everything", "cellvoid", function(t, u, d, T)
  edge(T); glow(ease(u) * (0.8 + 0.2 * math.sin(T * 6)))
  return lens(CO, V(-1.6, 4.4, 7.4), V(-1.3, 4.5, 6.8), V(2.0, 6.6, -30), V(2.0, 7.2, -30), u, T), 54
end)
-- s62 Do you want revenge?": his face hardens (hold)
shot(85.63, 87.01, "s62 revenge", "cellvoid", function(t, u, d, T)
  local th = edge(T, -10.8, u > 0.45 and "angry" or "worried2"); head(th, 6, 0); glow(0.9)
  local e = th.Head.Position - CO
  return lens(CO, e + V(0.4, -0.2, -4.4), e + V(0.3, -0.2, -3.7), e, e, u, T), 38
end)
-- s63a I thought about: eyes down, remembering
shot(87.01, 87.64, "s63a I thought about", "cellvoid", function(t, u, d, T)
  local th = edge(T, -10.8, "sad2"); head(th, -16, 0); glow(0.9)
  local e = th.Head.Position - CO
  return lens(CO, e + V(0.5, -0.4, -4.0), e + V(0.4, -0.4, -3.4), e, e, u, T), 38
end)
-- s63b her soup: memory, the bowl steaming on the guest-room table (warm)
shot(87.64, 88.40, "s63b her soup", "guestroom", function(t, u, d, T)
  table2(t, T)
  local b = G + V(-5.9, TB, -5.1) - G
  return lens(G, b + V(2.6, 2.4, 2.2), b + V(2.3, 2.2, 1.9), b + V(0, 0.4, 0), b + V(0, 0.5, 0), u, T), 40
end)
-- s64 Her laugh: flash, Vera laughing (guest room)
shot(88.40, 89.05, "s64 her laugh", "guestroom", function(t, u, d, T)
  local _, v = table2(t, T); talk(v, "Vera", nil, t * 1.3); arm(v, "R", 130, -20); head(v, 8, 0)
  local e = v.Head.Position - G
  return lens(G, e + V(-3.2, -0.1, 1.2), e + V(-2.7, -0.1, 1.0), e, e, u, T), 36
end)
-- s65 Her scream: flash, Vera screaming (the hall, drained)
shot(89.05, 89.74, "s65 her scream", "stairsfb", function(t, u, d, T)
  hallFx(T)
  local v = actor("Vera"); put(v, SO.X - 0.5, HF + 6, VZ + 0.4, SO.X + 0.4, -80); clip(v, "breathing_idle", T); talk(v, "Vera", "shocked2", t)
  arm(v, "R", 60, 10); arm(v, "L", 60, 10); bend(v, -8, 0)
  local e = v.Head.Position - SO
  return lens(SO, e + V(0.8, -0.1, -3.4), e + V(0.7, -0.1, -2.8), e, e, u, T), 36
end)
-- he takes up the shield: standing at the edge, the shield on his arm, the cracked gem blazing
local function armed(T, up, emo)
  local th = actor("Theo"); put(th, CO.X + 2, 3, -10.8, CO.X + 2, -60); clip(th, "breathing_idle", T); face(th, "Theo", emo or "angry")
  plug(1); door(0)
  local sh = shieldHold(th, up); gem(sh, 3.4 + 0.6 * math.sin(T * 7)); crack(sh, 1); glow(0.9)
  return th, sh
end
-- s66a I picked up my: his hand closes on the shield strap, the cracked gem blazes
shot(89.74, 90.41, "s66a I picked up my", "cellvoid", function(t, u, d, T)
  local th, sh = armed(T, 20 + 20 * ease(u / 0.7))
  local c = sh.GemCore.Position - CO
  return lens(CO, c + V(1.0, 0.6, -2.4), c + V(0.8, 0.5, -2.0), c, c, u, T), 42
end)
-- s66b shield.: low, looking up: he stands, grips it, the gem blazes
shot(90.41, 91.80, "s66b shield", "cellvoid", function(t, u, d, T)
  local th = armed(T, 22 + 12 * ease(u / 0.5)); head(th, 4, 0)
  return lens(CO, V(5.6, 3.4, -16.0), V(5.2, 3.5, -15.4), V(2.0, 5.6, -10.8), V(2.0, 6.0, -10.8), u, T), 44
end)
-- s67 "Yes.": close, angry, determined eyes, the gem light on his face (hold to the end)
shot(91.80, END, "s67 yes", "cellvoid", function(t, u, d, T)
  local th = armed(T, 30); head(th, 2, 0)
  if t > 1.0 and t < 1.6 then talk(th, "Theo", "angry", t) end
  local e = th.Head.Position - CO
  return lens(CO, e + V(0.6, -0.3, -4.6), e + V(0.5, -0.25, -3.9), e + V(0, -0.2, 0), e + V(0, -0.2, 0), u, T), 34
end)
table.sort(SH, function(a, b) return a.t0 < b.t0 end)

---------------------------------------------------------------- driver (studio_rec.py: count / frame / finish)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS = M.count(), A, P   -- overlap_check reads these
function M.cuts() local o = {}; for _, s in SH do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
function M.frame(i)
  local T = i / FPS
  local k = 1; for j, s in SH do if s.t0 <= T + 1e-6 then k = j end end
  local s = SH[k]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.set)
  local lu = workspace:FindFirstChild("SS_Lineup"); if lu then lu.Parent = SS end
  local cf, vf
  for _ = 1, 2 do   -- twice: the second pass poses held props on the solved hands
    table.clear(used)
    cf, vf = s.fn(t, u, s.d, T)
    for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  end
  for _, r in A:GetChildren() do if not used[r] then r:PivotTo(CFrame.new(0, -900, 0)) end end
  for _, m in P:GetChildren() do if not used[m] then m:PivotTo(CFrame.new(0, -900, 0)) end end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.set)   -- set= picks the REC_SETGRADE entry
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
