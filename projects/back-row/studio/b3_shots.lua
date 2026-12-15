-- Never Sit By The Window: block 3 = s35-s56 (shots.md), appended after b2_shots.lua.
-- Genkan: raised floor y -11.5, MC's locker row 2 face x 15999.67, z 54; the aisle is only x 15996.93..15999.67.
-- Stairs: flight 2 rises +X from the landing (x 15988) to 2F, step k top y -6 + 6(k+1)/9 at x 15988 + 7(k+0.5)/9;
-- MC and Hana sit on step 4 (z -33.4 / -35.6) facing the landing window (-X, glass at x 15983, clear from the yard).
CUTS = { 34.042, 34.842, 36.333, 38.033, 39.058, 40.692, 41.617, 42.942, 43.775, 45.367, 46.575, 48.167, 49.033, 49.7, 51.208, 51.942, 52.783, 53.633, 54.425, 55.817, 57.292, 58.358, 59.5 }
n = 0
local NOFRONT = { ["1,6"] = true, ["1,5"] = true }

local function pr(name, make)
  local x = P:FindFirstChild(name)
  if not x then x = make(); x.Name = name; x.Parent = P end
  used[x] = true; return x
end
local function gui(part, face, build)   -- a SurfaceGui drawn once on a prop
  if part:FindFirstChild("G") then return end
  local g = Instance.new("SurfaceGui"); g.Name = "G"; g.Face = face; g.LightInfluence = 1; g.CanvasSize = Vector2.new(400, 300); g.Parent = part
  build(g)
end
local function box(g, x, y, w, h, c, round)
  local f = Instance.new("Frame"); f.Position = UDim2.fromScale(x, y); f.Size = UDim2.fromScale(w, h); f.BackgroundColor3 = c; f.BorderSizePixel = 0; f.Parent = g
  if round then local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(round, 0); u.Parent = f end
  return f
end
-- a stair sit facing (fx, fz)
local function sitStair(r, k, z, t, fx, fz)
  local s = r:GetScale(); local x = 15988 + 7 * (k + 0.5) / 9; local top = -6 + 6 * (k + 1) / 9
  put(r, x + 0.3, z, fx or (x - 10), fz or z, { y = top, dy = -1.5 * s }); clip(r, "breathing_idle", t); r:SetAttribute("QA_Air", true)
  hips(r, 50); bend(r, 6); arm(r, "R", 10, 0); arm(r, "L", 10, 0)
end
local function pair(t, mcTurn, hTurn)
  local m, h = rig("MC"), rig("Hana")
  -- bodies face the window (turned bodies crossed their legs on the narrow tread); the heads turn to each other
  sitStair(m, 4, -33.4, t); sitStair(h, 4, -35.6, t); hips(m, 58); hips(h, 58)
  if mcTurn then head(m, 0, -3 * mcTurn) end; if hTurn then head(h, 0, -3 * hTurn) end
  return m, h
end
local function bento(name, r, side)
  local b = pr(name, function()
    local p = mk(P, name, V(0.9, 0.35, 0.65), CFrame.new(), Color3.fromRGB(150, 40, 40))
    local lid = mk(p, "Rice", V(0.8, 0.05, 0.55), CFrame.new(), Color3.fromRGB(246, 244, 236)); lid.Name = "Rice"
    local eg = mk(p, "Egg", V(0.28, 0.12, 0.2), CFrame.new(), Color3.fromRGB(246, 206, 80)); eg.Name = "Egg"
    return p
  end)
  local hand = limbCF(r, side == "L" and "Left Arm" or "Right Arm") * CFrame.new(0, -1.05 * r:GetScale(), -0.25)
  b.CFrame = CFrame.new(hand.Position) * CFrame.Angles(0, math.rad(r.HumanoidRootPart.Orientation.Y), 0)
  b.Rice.CFrame = b.CFrame * CFrame.new(0, 0.18, 0); b.Egg.CFrame = b.CFrame * CFrame.new(0.22, 0.26, 0)
  return b
end
local function slipper(cf)
  local sl = pr("Slipper", function() return mk(P, "Slipper", V(0.9, 0.3, 1.5), CFrame.new(), Color3.fromRGB(70, 120, 200)) end); sl.CFrame = cf
  local gl = pr("GlueSmear", function() return mk(P, "GlueSmear", V(0.6, 0.04, 0.9), CFrame.new(), Color3.fromRGB(240, 240, 232), Enum.Material.Glass) end)
  gl.CFrame = cf * CFrame.new(0, 0.16, 0.1); return sl, gl
end
local function ruler(r, side)
  local ru = pr("Ruler", function() return mk(P, "Ruler", V(0.12, 0.03, 1.4), CFrame.new(), Color3.fromRGB(190, 220, 240), Enum.Material.Glass) end)
  hold(r, ru, side or "R", CFrame.Angles(math.rad(-90), 0, 0) * CFrame.new(0, 0, -0.5)); return ru
end
-- Hana on one knee in the aisle facing MC (his back to his locker), scraping the slipper she holds with her ruler
local function genkanScrape(t, u)
  local h = rig("Hana"); put(h, 15998.2, 52.6, 15998.2 + 4.2, 52.6 + 9); clip(h, "breathing_idle", t); Act.play(h, "kneel", 1); bend(h, 4); head(h, -16, 30)
  local sc = math.sin(t * 9); arm(h, "L", 62, 22); arm(h, "R", 66 + 6 * sc, -18 - 6 * sc)
  slipper(limbCF(h, "Left Arm") * CFrame.new(0.15, -1.25, -0.25) * CFrame.Angles(math.rad(-90), math.rad(-70), 0))
  ruler(h, "R")
  local m = rig("MC"); put(m, 15999.0, 55.4, 15990, 52.0); clip(m, "breathing_idle", t); head(m, -12, 0)
  return h, m
end

-- s35 GENKAN: Hana crouched, scraping his slipper with a ruler
add("s35 Hana scrapes the glue", "genkan", function(t, u, d, T)
  genkanScrape(t, u)
  return move(V(15997.4, -8.3, 58.8), V(15997.42, -8.35, 58.4), V(15998.1, -8.8, 52.6), V(15998.1, -8.8, 52.6), u, T), 52, 6
end, { Hana = "worried", MC = "sad" })
-- s36 waist-up on her: scraping, pink hair tie on the wrist, looking up at him
add("s36 the ruler and the tie", "genkan", function(t, u, d, T)
  local h = genkanScrape(t, u); head(h, 8, -6); arm(h, "L", 42, 26); arm(h, "R", 46 + 6 * math.sin(t * 9), -24)
  return move(V(15997.6, -7.6, 55.0), V(15997.62, -7.62, 54.85), V(15998.0, -7.9, 52.6), V(15998.0, -7.9, 52.6), u, T), 50, 2.7
end, { Hana = "worried", MC = "sad" })
-- s37 over MC's shoulder: "They're animals," frowning toward the class
add("s37 they're animals", "genkan", function(t, u, d, T)
  local h = genkanScrape(t, u); head(h, 8, 34 - 8 * smooth(clamp(u / 0.5)))
  return move(V(15997.9, -6.7, 57.8), V(15997.92, -6.72, 57.6), V(15998.1, -7.9, 52.6), V(15998.1, -7.9, 52.6), u, T), 50, 5
end, { Hana = "worried" })
-- s38 "Just ignore them.": she smiles and hands his slipper back up
add("s38 slipper handed back", "genkan", function(t, u, d, T)
  local h, m = genkanScrape(t, u); local k = ease(clamp(u / 0.6))
  arm(h, "L", 62 + 26 * k, 22 - 20 * k); arm(h, "R", 20, -8); head(h, 8, -32); arm(m, "R", 30 + 40 * k, 8)
  slipper(limbCF(h, "Left Arm") * CFrame.new(0.15, -1.25, -0.25) * CFrame.Angles(math.rad(-90), math.rad(-70), 0))
  return move(V(15997.5, -7.6, 57.6), V(15997.52, -7.6, 57.3), V(15998.1, -7.8, 52.6), V(15998.1, -7.8, 52.6), u, T), 52, 4.8
end, { Hana = "happy", MC = "sad" })
-- s39 CLASS: Hana comes in through the back door
add("s39 Hana walks in", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true }); mcSeat(rig("MC"), t)
  local h = rig("Hana"); walk(h, Vector2.new(16019.5, 13.2), Vector2.new(16010.5, 13.2), t, { speed = 3.4 })
  for i, nm in { "Ryo", "RyoA", "RyoB" } do local r = rig(nm); put(r, 15990.0 + i * 0.9, 10.6 + i * 1.3, 15989, 11); clip(r, "breathing_idle", t); head(r, 0, -40) end
  return move(V(16002.4, 4.9, 8.2), V(16003.2, 4.7, 8.9), V(16013.4, 4.2, 13.2), V(16012.8, 4.2, 13.2), u, T), 50, 10.6
end, { Hana = "happy", Ryo = "worried", RyoA = "worried", RyoB = "worried" })
-- s40 W: the bullies slide off MC's desk and leave; Ryo gives Hana a tiny nod (clue 3)
add("s40 they walk away", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["6,1"] = true, ["5,1"] = true, ["5,6"] = true, ["6,6"] = true }); mcSeat(rig("MC"), t)
  local h = rig("Hana"); put(h, 16012.8, 13.2, 15990, 13); clip(h, "breathing_idle", t)
  for i, nm in { "Ryo", "RyoA", "RyoB" } do
    local zz = ({ 15.2, 14.2, 15.9 })[i]; local r = rig(nm); local p = walk(r, Vector2.new(15989.6 + i * 2.0, zz), Vector2.new(16002.4 + i * 2.0, zz), t, { speed = 3.0 })
    if nm == "Ryo" then head(r, -12 * math.sin(math.pi * clamp((u - 0.4) / 0.35)), 30) end
  end
  return move(V(16012.2, 9.4, -17.0), V(16011.6, 9.0, -16.0), V(15997, 3.8, 13), V(15997, 3.6, 13.4), u, T), 74, 31
end, { Ryo = "worried", RyoA = "worried", RyoB = "worried", Hana = "neutral" })
-- s41 W: the empty back corner: MC looks at her amazed, she shrugs (the s14 angle again)
add("s41 she shrugs", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["1,1"] = true, ["1,2"] = true }); local m = rig("MC"); mcSeat(m, t); head(m, 8, 30)
  local h = rig("Hana"); put(h, 15991.4, 12.2, 15989, 13.2); clip(h, "breathing_idle", t)
  local k = math.sin(math.pi * clamp((u - 0.3) / 0.45)); arm(h, "R", 30 + 40 * k, -40 * k); arm(h, "L", 30 + 40 * k, -40 * k); head(h, 6 * k, 10)
  return move(V(15985.3, 8.0, -15.4), V(15985.4, 7.7, -13.8), V(15989.4, 3.4, 13), V(15989.4, 3.3, 13), u, T), 72, 29
end, { MC = "happy", Hana = "happy" })
-- s42 W STAIRS: two small figures on the steps, seen from the yard through the landing window
add("s42 a whole month", "stairs", function(t, u, d, T)
  pair(t)
  return move(V(15974.4, -1.8, -36.2), V(15975.6, -1.6, -35.2), V(15991.5, -1.6, -34.5), V(15991.5, -1.6, -34.5), u, T), 70, 16.5
end, { MC = "happy", Hana = "happy" })
-- s43 F: eating bentos; Hana steals his egg roll, he laughs
add("s43 lunch on the stairs", "stairs", function(t, u, d, T)
  local m, h = pair(t); arm(m, "L", 40, 10); arm(m, "R", 55, -10); arm(h, "L", 40, -10)
  local b = bento("BentoMC", m, "L"); bento("BentoH", h, "L")
  local k = math.sin(math.pi * clamp((u - 0.15) / 0.5)); arm(h, "R", 40 + 40 * k, -40 * k); head(h, 0, -20 * k)
  b.Egg.Transparency = u > 0.4 and 1 or 0
  if u > 0.45 then local w = math.sin(t * 13); head(m, 10 + 5 * w, 10); bend(m, 8 + 3 * w) end
  return move(V(15983.9, -1.1, -31.6), V(15984.5, -1.2, -32.2), V(15991.5, -2.1, -34.5), V(15991.5, -2.2, -34.5), u, T), 54, 8.2
end, { MC = "happy", Hana = "happy" })
-- s44 M two-shot: she passes him a PURPLE pen (clue 2), he takes it
add("s44 the purple pen", "stairs", function(t, u, d, T)
  local m, h = pair(t, -6, 6); local k = ease(clamp(u / 0.5))
  arm(h, "L", 40 + 40 * k, 30 * k); arm(m, "R", 30 + 40 * k, -30 * k)
  local pen = pr("PurplePen", function() return mk(P, "PurplePen", V(0.08, 0.08, 0.7), CFrame.new(), Color3.fromRGB(120, 40, 190)) end)
  hold(u < 0.55 and h or m, pen, u < 0.55 and "L" or "R", CFrame.Angles(math.rad(-90), 0, 0))
  return move(V(15985.4, 0.0, -34.6), V(15985.9, -0.05, -34.5), V(15991.6, -0.3, -34.5), V(15991.6, -0.3, -34.5), u, T), 46, 6.1
end, { MC = "happy", Hana = "happy" })
-- s45 W: Hana laughs behind her hand, MC grins (from the yard, low)
add("s45 she laughed", "stairs", function(t, u, d, T)
  local m, h = pair(t, -4, 4); local w = math.sin(t * 12)
  arm(h, "R", 150, -30); head(h, 10 + 6 * w, -16); bend(h, 8 + 4 * w); head(m, 4, 18)
  return move(V(15975.4, -2.7, -34.0), V(15976.3, -2.5, -34.8), V(15991.5, -1.4, -34.5), V(15991.5, -1.3, -34.5), u, T), 66, 16.5
end, { MC = "happy", Hana = "happy" })
-- s46 W: the stairs at sunset, orange light, both sitting
add("s46 so one day", "stairsset", function(t, u, d, T)
  pair(t)
  return move(V(15974.8, -1.0, -35.0), V(15975.8, -1.2, -34.4), V(15991.5, -1.5, -34.5), V(15991.5, -1.5, -34.5), u, T), 70, 17
end, { MC = "happy", Hana = "happy" })
-- s47 M: MC looks down, turning his hands over
add("s47 I told her something", "stairsset", function(t, u, d, T)
  local m = pair(t); local w = math.sin(t * 3)
  arm(m, "R", 48, 18 + 14 * w); arm(m, "L", 48, -18 - 14 * w); head(m, -24, 0); bend(m, 14)
  return move(V(15986.4, -0.2, -32.0), V(15986.9, -0.3, -32.3), V(15991.6, -0.75, -33.4), V(15991.6, -0.8, -33.4), u, T), 38, 5.4
end, { MC = "sad" })
-- s48 Hana leans in, listening; MC's shoulder at the frame edge (the stairwell wall is 1.9 behind him: no room for a true OTS)
add("s48 never told anyone", "stairsset", function(t, u, d, T)
  local m, h = pair(t, -5, 5); bend(h, 6 + 10 * ease(clamp(u / 0.7))); head(h, -4, -20); head(m, -18, 20)
  return move(V(15987.4, 0.1, -32.9), V(15987.7, 0.05, -33.1), V(15991.6, -0.1, -35.6), V(15991.6, -0.15, -35.6), u, T), 40, 4.8
end, { Hana = "worried", MC = "sad" })
-- s49 C (peak 1): "My mom died": eyes down, jaw tight
add("s49 my mom died", "stairsset", function(t, u, d, T)
  local m = pair(t); head(m, -16, 0); bend(m, 10)
  return move(V(15987.5, 0.2, -33.25), V(15987.8, 0.15, -33.3), V(15991.6, 0.2, -33.4), V(15991.6, 0.15, -33.4), u, T), 34, 4
end, { MC = "sad" })
-- the inserts (s50-s52) lie on the landing floor below the pair, in the sunset light
local STEP3 = V(15986.0, -6.0, -34.0)   -- the landing floor by the window (a tread is only 0.8 deep)
-- s50 I: a small photo in his hand: his mom under a sakura tree
add("s50 the photo", "stairsset", function(t, u, d, T)
  local ph = pr("Photo", function() return mk(P, "Photo", V(0.9, 0.02, 1.2), CFrame.new(), Color3.fromRGB(250, 248, 240)) end)
  gui(ph, Enum.NormalId.Top, function(g)
    box(g, 0.06, 0.05, 0.88, 0.78, Color3.fromRGB(170, 205, 235))
    box(g, 0.18, 0.12, 0.64, 0.36, Color3.fromRGB(246, 182, 204), 0.5); box(g, 0.47, 0.42, 0.06, 0.38, Color3.fromRGB(96, 64, 50))
    box(g, 0.06, 0.7, 0.88, 0.13, Color3.fromRGB(120, 170, 90))
    box(g, 0.62, 0.44, 0.1, 0.1, Color3.fromRGB(240, 210, 170), 0.5); box(g, 0.6, 0.53, 0.14, 0.24, Color3.fromRGB(236, 236, 228), 0.2)
  end)
  ph.CFrame = CFrame.new(STEP3 + V(0, 0.04, 0)) * CFrame.Angles(0, math.rad(180 + 6 * u), 0)
  return move(STEP3 + V(-0.7, 2.5, -0.3), STEP3 + V(-0.55, 2.2, -0.2), STEP3, STEP3, u, T), 44, 2.4
end)
-- s51 I: "Dear Mom," handwritten on blue paper
add("s51 dear mom", "stairsset", function(t, u, d, T)
  local lt = pr("Letter", function() return mk(P, "Letter", V(1.0, 0.02, 1.3), CFrame.new(), Color3.fromRGB(176, 206, 240)) end)
  gui(lt, Enum.NormalId.Top, function(g)
    local l = Instance.new("TextLabel"); l.Size = UDim2.fromScale(0.86, 0.3); l.Position = UDim2.fromScale(0.08, 0.08); l.BackgroundTransparency = 1
    l.Text = "Dear Mom,"; l.Font = Enum.Font.PatrickHand; l.TextScaled = true; l.TextXAlignment = Enum.TextXAlignment.Left; l.TextColor3 = Color3.fromRGB(30, 40, 90); l.Parent = g
    for i = 0, 4 do box(g, 0.08, 0.45 + i * 0.1, 0.84, 0.006, Color3.fromRGB(120, 150, 200)) end
  end)
  lt.CFrame = CFrame.new(STEP3 + V(0, 0.04, 0)) * CFrame.Angles(0, math.rad(-90), 0)
  return move(STEP3 + V(-0.6, 2.5, 0.2), STEP3 + V(-0.5, 2.2, 0.15), STEP3, STEP3, u, T), 44, 2.4
end)
-- s52 I: a stack of blue envelopes tied with string
add("s52 the envelopes", "stairsset", function(t, u, d, T)
  for i = 1, 9 do
    local e = pr("Env" .. i, function() return mk(P, "Env" .. i, V(1.0, 0.05, 0.62), CFrame.new(), Color3.fromRGB(150 + i * 3, 186 + i * 2, 232)) end)
    e.CFrame = CFrame.new(STEP3 + V((hash("x" .. i) - 0.5) * 0.14, 0.03 + i * 0.065, (hash("z" .. i) - 0.5) * 0.14)) * CFrame.Angles(0, math.rad(90 + (hash("e" .. i) - 0.5) * 16), 0)
  end
  local s1 = pr("Twine1", function() return mk(P, "Twine1", V(0.05, 0.66, 0.7), CFrame.new(), Color3.fromRGB(120, 84, 52)) end); s1.CFrame = CFrame.new(STEP3 + V(0, 0.33, 0))
  local s2 = pr("Twine2", function() return mk(P, "Twine2", V(1.08, 0.66, 0.05), CFrame.new(), Color3.fromRGB(120, 84, 52)) end); s2.CFrame = CFrame.new(STEP3 + V(0, 0.33, 0)) * CFrame.Angles(0, math.rad(90), 0)
  return move(STEP3 + V(-1.6, 1.1, -1.0), STEP3 + V(-1.4, 0.95, -0.85), STEP3 + V(0, 0.25, 0), STEP3 + V(0, 0.25, 0), u, T), 44, 2.1
end)
-- s53 F: the empty classroom in late light: he slides the stack into his desk
add("s53 into the desk", "classcold", function(t, u, d, T)
  door(0)
  local m = rig("MC"); put(m, 15991.1, 11.4, 15988, 11.4); clip(m, "breathing_idle", t); bend(m, 18); head(m, -16, 0)
  local k = ease(clamp(u / 0.7)); arm(m, "R", 72 + 10 * k, 8); arm(m, "L", 72 + 10 * k, -8)
  local st = pr("Stack", function() return mk(P, "Stack", V(1.0, 0.4, 0.62), CFrame.new(), Color3.fromRGB(160, 194, 234)) end)
  st.CFrame = CFrame.new(15989.9 - 0.9 * k, 3.2, 11.0) * CFrame.Angles(0, math.rad(90), 0)
  return move(V(15996.6, 5.2, 4.2), V(15995.9, 5.0, 5.2), V(15989.9, 3.4, 11.2), V(15989.9, 3.3, 11.2), u, T), 52, 9
end, { MC = "sad" })
-- s54 M two-shot: Hana (pink tie) squeezes his hand, hands in frame
add("s54 she squeezed my hand", "stairsset", function(t, u, d, T)
  local m, h = pair(t, -6, 6); arm(m, "R", 40, -26)
  local sq = 0.5 + 0.5 * math.sin(math.pi * clamp((u - 0.3) / 0.4)); arm(h, "L", 40 + 4 * sq, 26 + 4 * sq); head(h, -6, -14); head(m, -10, 10)
  return move(V(15985.3, -0.2, -34.5), V(15985.8, -0.25, -34.5), V(15991.3, -0.5, -34.5), V(15991.3, -0.5, -34.5), u, T), 48, 6
end, { Hana = "worried", MC = "sad" })
-- s55 M: "That's the sweetest thing": her soft smile, sunset on her face
add("s55 sweetest thing", "stairsset", function(t, u, d, T)
  local m, h = pair(t, -6, 8); head(h, 2, -18)
  return move(V(15986.4, -0.3, -37.1), V(15986.9, -0.4, -36.8), V(15991.6, -0.75, -35.6), V(15991.6, -0.8, -35.6), u, T), 38, 5.4
end, { Hana = "happy" })
-- s56 M two-shot on the stairs: "I've ever heard."
add("s56 ever heard", "stairsset", function(t, u, d, T)
  local m, h = pair(t, -6, 6); head(h, 4, -14); head(m, 4, 14)
  return move(V(15985.0, 0.0, -34.3), V(15985.6, -0.05, -34.4), V(15991.5, -0.2, -34.5), V(15991.5, -0.2, -34.5), u, T), 48, 6.5
end, { Hana = "happy", MC = "happy" })
