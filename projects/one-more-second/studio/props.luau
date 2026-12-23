-- One More Second story props built from parts (2026-12-22): the ball, Mia's bag, key tag 114, The Man's LEFT gauntlet
-- (hinged: ServerStorage.OMSRig.gauntlet(g, wristCF, t)), the "FIRST DAY" slate, the tear drop.
-- Masters go to ServerStorage.OMS_Kit; a preview copy of each stands on the grey stage (Workspace.OMS_Props.KitPreview).
-- Run with run_set.py AFTER pushing OMSRig.lua. SLEEVE = the cross-section of Eli's blazer sleeve the gauntlet closes on.
local O = Vector3.new(46040, 0, 6000)
local props = workspace:FindFirstChild("OMS_Props") or Instance.new("Folder", workspace); props.Name = "OMS_Props"
local old = props:FindFirstChild("KitPreview"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "KitPreview"; root.Parent = props
-- @helpers
local Rig = require(game.ServerStorage.OMSRig)
local SS = game.ServerStorage
local kit = SS:FindFirstChild("OMS_Kit"); if kit then kit:Destroy() end
kit = Instance.new("Folder"); kit.Name = "OMS_Kit"; kit.Parent = SS
local W0 = CF(O)
local STEEL, STEELD, STEELL, DARK, BRASS = C(122, 128, 140), C(74, 78, 90), C(160, 166, 178), C(30, 30, 36), C(200, 164, 90)
local function txt(part, face, s, col, font, ppu) local g = gui(part, face, ppu or 60); return label(g, s, 0.5, 0.5, 0.94, 0.86, col, font or Enum.Font.GothamBlack) end
local stage = P(root, "PreviewPad", V(40, 1, 14), W0 * CF(8, -0.5, 0), C(128, 128, 132))

-- ---------- ball: red rubber, one white band so the roll shows ----------
do
  local b = G("Ball"); local c = W0 * CF(-6, 0.55, 0)
  local s = ball(b, "Rubber", 1.1, c, C(206, 44, 40)); s.Reflectance = 0.05
  cyl(b, "Band", 1.1, 0.16, c, C(244, 240, 232))
  b.PrimaryPart = s; b.WorldPivot = c
end

-- ---------- Mia's bag: teal, rounded, orange grab loop on a three-piece hinge ----------
do
  local b = G("MiaBag"); local c = W0 * CF(-3, 1.2, 0)   -- c = centre of the body; the back panel (-Z) sits on her back
  local TEAL, TEALD, ORANGE = C(40, 150, 150), C(28, 112, 116), C(240, 130, 40)
  local body = P(b, "Body", V(1.3, 1.5, 0.6), c, TEAL, M.Fabric)
  for _, s in { -1, 1 } do cyl(b, "Round", 0.6, 1.5, c * CF(s * 0.65, 0, 0), TEAL, M.Fabric) end
  cyl(b, "TopRound", 0.6, 1.9, c * CF(0, 0.75, 0) * CFrame.Angles(0, 0, rad(90)), TEAL, M.Fabric)
  P(b, "Flap", V(1.6, 0.7, 0.1), c * CF(0, 0.5, 0.33), TEALD, M.Fabric); P(b, "FlapEdge", V(1.6, 0.08, 0.12), c * CF(0, 0.15, 0.33), ORANGE, M.Fabric)
  P(b, "Buckle", V(0.3, 0.3, 0.08), c * CF(0, 0.2, 0.4), C(240, 236, 226), M.Metal)
  P(b, "Pocket", V(1.1, 0.6, 0.14), c * CF(0, -0.38, 0.34), TEALD, M.Fabric); P(b, "Zip", V(1, 0.05, 0.16), c * CF(0, -0.12, 0.34), C(240, 236, 226), M.Metal)
  for _, s in { -1, 1 } do P(b, "Strap", V(0.26, 1.7, 0.1), c * CF(s * 0.45, 0, -0.36), TEALD, M.Fabric) end
  local star = P(b, "Keyring", V(0.3, 0.3, 0.06), c * CF(0.75, -0.5, 0.36) * CFrame.Angles(0, 0, rad(45)), C(250, 210, 70)); star:SetAttribute("Swings", true)
  -- the loop: two legs and a top bar, each its own part so the driver can hang it, swing it or pull it taut
  local lp = G("Loop", b); local top = c * CF(0, 0.98, -0.1)
  for _, s in { -1, 1 } do P(lp, s < 0 and "LegL" or "LegR", V(0.2, 0.62, 0.2), top * CF(s * 0.35, 0.31, 0), ORANGE, M.Fabric) end
  P(lp, "Top", V(0.9, 0.2, 0.2), top * CF(0, 0.66, 0), ORANGE, M.Fabric)
  lp.WorldPivot = top; lp:SetAttribute("GrabPoint", Vector3.new(0, 0.66, 0))
  b.PrimaryPart = body; b.WorldPivot = c * CF(0, 0, -0.3)   -- pivot = middle of the back panel
end

-- ---------- key tag 114 ----------
do
  local k = G("KeyTag114"); local c = W0 * CF(0, 1.2, 0)
  cyl(k, "Ring", 0.34, 0.04, c * CFrame.Angles(rad(90), 0, 0), C(190, 194, 204), M.Metal)
  local disc = cyl(k, "Disc", 0.55, 0.08, c * CF(0, -0.42, 0) * CFrame.Angles(rad(90), 0, 0), C(46, 96, 170)); disc.Reflectance = 0.08
  for _, s in { -1, 1 } do
    local face = P(k, "Face", V(0.42, 0.3, 0.01), c * CF(0, -0.42, s * 0.045) * CFrame.Angles(0, s < 0 and math.pi or 0, 0), C(46, 96, 170)); face.Transparency = 1
    txt(face, Enum.NormalId.Front, "114", C(250, 250, 250), Enum.Font.GothamBlack, 200)
  end
  P(k, "KeyBow", V(0.3, 0.3, 0.05), c * CF(0.16, -0.3, 0.02) * CFrame.Angles(0, 0, rad(30)), BRASS, M.Metal)
  P(k, "KeyBlade", V(0.1, 0.5, 0.04), c * CF(0.36, -0.62, 0.02) * CFrame.Angles(0, 0, rad(30)), BRASS, M.Metal)
  k.WorldPivot = c
end

-- ---------- The Man's left gauntlet ----------
-- Wrist frame: origin at the wrist joint, -Y down the hand, +Z the palm side, fingers spread along X.
local SLEEVE = 0.86   -- measured from Eli's rig when the cast is built (cast.luau prints it); the closed channel is 1.02 x this
do
  local g = G("Gauntlet"); local Wc = W0 * CF(4, 3.2, 0)
  local function rel(p) p:SetAttribute("Rel", Wc:ToObjectSpace(p.CFrame)); return p end
  local wrist = rel(P(g, "Wrist", V(0.2, 0.2, 0.2), Wc, STEEL)); wrist.Transparency = 1
  -- forearm cuff: flared, two rims, rivets, a ridge down the back
  rel(cyl(g, "Cuff", 1.3, 1.5, Wc * CF(0, 0.85, 0), STEEL, M.Metal)); rel(cyl(g, "CuffFlare", 1.56, 0.5, Wc * CF(0, 1.5, 0), STEELD, M.Metal))
  rel(cyl(g, "CuffRim", 1.66, 0.14, Wc * CF(0, 1.78, 0), STEELL, M.Metal)); rel(cyl(g, "WristRim", 1.4, 0.16, Wc * CF(0, 0.12, 0), STEELL, M.Metal))
  rel(P(g, "CuffRidge", V(0.2, 1.4, 0.2), Wc * CF(0, 0.9, -0.62), STEELL, M.Metal))
  for k = 0, 5 do rel(ball(g, "Rivet", 0.13, Wc * CFrame.Angles(0, k * math.pi / 3, 0) * CF(0, 1.5, 0.79), STEELL, M.Metal)) end
  -- hand: back plate with a raised panel, palm, knuckle guard
  local PH = 1.05   -- palm height
  rel(P(g, "Palm", V(1.34, PH, 0.36), Wc * CF(0, -PH / 2, 0), STEELD, M.Metal))
  rel(P(g, "BackPlate", V(1.4, PH - 0.1, 0.14), Wc * CF(0, -PH / 2, -0.24), STEEL, M.Metal))
  rel(P(g, "BackPanel", V(0.9, 0.5, 0.08), Wc * CF(0, -0.42, -0.34), STEELL, M.Metal))
  rel(P(g, "KnuckleGuard", V(1.44, 0.26, 0.3), Wc * CF(0, -PH + 0.08, -0.2) * CFrame.Angles(rad(-18), 0, 0), STEELL, M.Metal))
  for _, s in { -1, 1 } do rel(ball(g, "Rivet", 0.12, Wc * CF(s * 0.56, -0.16, -0.33), STEELL, M.Metal)) end
  -- fingers: three plates each, hinged about the wrist frame's X axis
  local FT = 0.27
  local L1, L2, L3 = 0.36 / 2 + 1.02 * SLEEVE + FT / 2, SLEEVE * 0.62, 0.3
  local function finger(n, name, kOpen, kShut, a0, a1, L, w)
    local f = G(name, g); f:SetAttribute("Order", n); f:SetAttribute("KnuckleOpen", kOpen); f:SetAttribute("Knuckle", kShut)
    f:SetAttribute("A0", a0); f:SetAttribute("A1", a1); f:SetAttribute("L", L)
    for k = 1, 3 do local len = ({ L.X, L.Y, L.Z })[k]
      P(f, "Seg" .. k, V(w, len - 0.03, FT - (k - 1) * 0.02), CF(O), k == 2 and STEEL or (k == 1 and STEELL or STEELD), M.Metal)
      cyl(f, "Knuckle" .. k, FT + 0.05, w + 0.03, CF(O), STEELD, M.Metal) end
    return f
  end
  for i = 1, 4 do local x = -0.51 + (i - 1) * 0.34
    local shut = CF(x, -PH + FT / 2 - 0.02, 0)
    finger(i, "Finger" .. i, shut * CFrame.Angles(0, 0, rad((i - 2.5) * 8)), shut, V(-14, 10, 12), V(90, 90, 28), V(L1, L2, L3) * (i == 4 and 0.94 or 1), 0.3)
  end
  -- thumb: comes over the sleeve from the other side (the top of the channel), last
  local ty = -PH + FT - 0.02 + 1.02 * SLEEVE + FT / 2
  finger(5, "Thumb", CF(0.78, -0.42, 0.06) * CFrame.Angles(0, 0, rad(62)), CF(0.3, math.min(ty, -0.06), 0), V(8, 12, 10), V(90, -78, -24), V(L1 * 0.78, 0.4, 0.26), 0.34)
  g.PrimaryPart = wrist; g.WorldPivot = Wc; g:SetAttribute("Sleeve", SLEEVE)
  Rig.gauntlet(g, Wc * CFrame.Angles(0, rad(180), 0), 0)   -- preview: palm toward the lens (lens looks from -Z... see snap)
  -- a second copy shut on a sleeve-sized dummy block, to judge the grip
  local g2 = g:Clone(); g2.Name = "GauntletShutPreview"; g2.Parent = root
  local W2 = W0 * CF(8, 3.2, 0) * CFrame.Angles(0, rad(180), 0)
  Rig.gauntlet(g2, W2, 1)
  local sl = P(root, "SleeveDummy", V(3.2, SLEEVE, SLEEVE), W2 * CF(0, -PH + FT - 0.02 + 1.02 * SLEEVE / 2, 0.18 + 1.02 * SLEEVE / 2), C(28, 40, 76), M.Fabric)
end

-- ---------- slate for the SEVEN photo, tear drop ----------
do
  local s = G("Slate"); local c = W0 * CF(12, 1.4, 0)
  P(s, "Frame", V(1.5, 1.1, 0.12), c, C(150, 110, 76), M.Wood); local b = P(s, "Board", V(1.3, 0.9, 0.14), c, C(36, 44, 42))
  txt(b, Enum.NormalId.Front, "FIRST DAY", C(244, 244, 236), Enum.Font.PatrickHand, 80); s.PrimaryPart = b
  local t = ball(root, "Tear", 0.09, W0 * CF(14, 1.4, 0), C(190, 220, 255), M.Glass); t.Transparency = 0.25; t.Reflectance = 0.3
end

local n = 0
for _, m in root:GetChildren() do
  if m.Name ~= "PreviewPad" and m.Name ~= "SleeveDummy" and m.Name ~= "GauntletShutPreview" then
    local c = m:Clone(); for _, p in c:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end
    c.Parent = kit; n += 1
  end
end
return "OMS_Kit: " .. n .. " props"
