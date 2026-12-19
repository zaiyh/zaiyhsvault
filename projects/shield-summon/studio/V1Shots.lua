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

---------------------------------------------------------------- V1: shots s1-s11 (projects/shield-summon/shots.md v2), 30 fps
-- Cuts are the plan's word starts (words.json): s1 0, s2 1.15, s3 2.72, s4 3.91, s5 5.92, s6 8.22, s7 9.38, s9 10.84,
-- s10 11.95, s11 13.19, end 14.07. zaiyh 2026-12-15: "we need talking faces and no still characters" -> every person
-- in frame has a motion (background included) and every speaker's mouth moves; Theo's mouth stays shut (narration).
local FPS, END = 30, 14.07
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
