-- Never Sit By The Window: block 5 = s83-s110 (shots.md), the letter torn, the notebook falls, the ending.
-- The 2-A window is open between the mullions at z 9.5 and 14.25 (x 15983.5, sill ~y 3); the yard floor is y -12; the
-- sakura trunk stands at (15975, 9); MC's spot at the window is (15984.7, 11.9).
CUTS = { 95.481, 95.973, 97.164, 98.114, 98.939, 100.614, 101.831, 102.681, 104.589, 105.306, 106.214, 107.427, 107.902, 109.519, 110.444, 111.244, 112.619, 114.244, 115.485, 116.085, 116.852, 117.635, 119.627, 120.527, 122.468, 123.077, 125.393 }
n = 0
local WIN = V(15983.5, 6.0, 11.9)
local TREE = Vector2.new(15975.0, 9.0)
local BOOKAT = V(15962.8, -11.93, 12.6)   -- where the notebook lands, in the grass (off the concrete path) under the tree

local function halves(r, k)   -- the blue letter in two halves, one per hand, pulled k (0..1) apart
  for i, side in { "L", "R" } do
    local h = pr("Half" .. side, function() return mk(P, "Half" .. side, V(0.42, 1.05, 0.02), CFrame.new(), Color3.fromRGB(176, 206, 240)) end)
    local hand = limbCF(r, side == "L" and "Left Arm" or "Right Arm") * CFrame.new(0, -1.05, -0.2)
    h.CFrame = CFrame.new(hand.Position) * CFrame.Angles(0, math.rad(r.HumanoidRootPart.Orientation.Y), (i == 1 and 1 or -1) * 0.5 * k)
  end
end
local function flutter(prefix, k, origin, t, spread)   -- k torn scraps drifting from origin
  for i = 1, k do
    local p = pr(prefix .. i, function() return mk(P, prefix .. i, V(0.36, 0.015, 0.42), CFrame.new(), Color3.fromRGB(170, 200, 236)) end)
    local a = i * 2.4
    p.CFrame = CFrame.new(origin + V(-spread * (0.4 + 0.6 * math.abs(math.sin(a))), -0.5 * i % 3 + 0.4 * math.sin(t * 2 + i), spread * math.cos(a) * 0.8)) * tilt(i, t)
  end
end
local function notebook(cf)   -- the black notebook, DEATH NOTE in plain white letters on the cover (+Y face)
  local b = pr("NotebookC", function()
    local p = mk(P, "NotebookC", V(1.05, 0.14, 1.45), CFrame.new(), Color3.fromRGB(18, 18, 20))
    local g = Instance.new("SurfaceGui"); g.Name = "G"; g.Face = Enum.NormalId.Top; g.LightInfluence = 1; g.CanvasSize = Vector2.new(300, 420); g.Parent = p
    local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Size = UDim2.fromScale(0.66, 0.12); l.Position = UDim2.fromScale(0.17, 0.44)
    l.Text = "DEATH NOTE"; l.TextColor3 = Color3.fromRGB(238, 238, 238); l.Font = Enum.Font.Garamond; l.TextScaled = true; l.Parent = g
    return p
  end)
  b.CFrame = cf; return b
end
local function mcWindow(t, look)   -- MC at the open window, hands on the sill
  local r = rig("MC"); put(r, 15985.3, 11.9, 15970, 11.9, { y = 0 }); clip(r, "breathing_idle", t); arm(r, "L", 34, 8); arm(r, "R", 34, -8); head(r, look or -20, 0); return r
end
local function fallY(k) return 6.5 - 18.43 * k * k end   -- from the window (y 6.5) to the grass (-11.93)
local function fallCF(k, t)
  local p = V(15982.2 - 19.4 * k, fallY(k), 11.9 + 0.7 * k)
  if k >= 1 then return CFrame.new(BOOKAT) * CFrame.Angles(0, 0.4 + math.pi, 0) end
  return CFrame.new(p) * CFrame.Angles(t * 5, t * 3.1, t * 4.2)
end

-- s83 I: the letter tears
add("s83 rip", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", HP); local h = hanaFront(t); arm(h, "R", 96, -16 - 10 * u); arm(h, "L", 96, 16 + 10 * u); halves(h, ease(clamp(u / 0.5)))
  local c = ((limbCF(h, "Left Arm") * CFrame.new(0, -1.05, 0)).Position + (limbCF(h, "Right Arm") * CFrame.new(0, -1.05, 0)).Position) / 2
  return look(c + V(1.5, 0.35, 1.0), c), 46, 1.8
end)
-- s84 F: she tears it in half, grinning
add("s84 tore it in half", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15999.2, 16.4), Vector2.new(16000.4, 14.8), Vector2.new(16000.4, 10.8), Vector2.new(15999.6, 12.8) }); ryoOnDesk(t); mcStop(t)
  local h = hanaFront(t); local k = ease(clamp(u / 0.4)); arm(h, "R", 96, -16 - 26 * k); arm(h, "L", 96, 16 + 26 * k); halves(h, k); head(h, 6, 0)
  return move(V(16001.8, 4.6, 16.0), V(16001.6, 4.55, 15.8), V(15995.1, 3.8, 12.6), V(15995.1, 3.8, 12.6), u, T), 66, 7.6
end, { Hana = "happy" })
-- s85 F: at the open window she throws the pieces
add("s85 tossed the pieces", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15987.0, 11.6), Vector2.new(15987.0, 14.0), Vector2.new(15986.6, 6.8), Vector2.new(15986.6, 9.2) })
  local h = rig("Hana"); put(h, 15985.2, 12.1, 15970, 12.1); clip(h, "breathing_idle", t)
  local k = clamp((u - 0.2) / 0.35); arm(h, "R", 40 + 120 * math.sin(math.pi * k), -10); head(h, 6, 0)
  if k > 0.5 then flutter("Scrap", 6, V(15983.6 - 2.2 * (k - 0.5), 6.2, 12.0), t, 1.0 + 2 * (k - 0.5)) end
  return move(V(15985.7, 5.0, 7.4), V(15985.6, 4.95, 7.7), V(15985.0, 4.4, 12.1), V(15984.6, 4.4, 12.1), u, T), 70, 4.7
end, { Hana = "happy" })
-- s86 W YARD from the ground: the pieces flutter out of the 2-A window toward the sakura
add("s86 out the window", "yard", function(t, u, d, T)
  flutter("Scrap", 6, V(15980.5 - 2.5 * u, 6.0 - 2.4 * u, 12.0), t, 2.2 + 1.5 * u)
  return move(V(15968.0, 14.0, 24.0), V(15968.8, 13.6, 23.2), V(15981.0, 5.0, 12.0), V(15980.0, 4.4, 12.0), u, T), 56, 18
end)
-- s87 F: the teacher, back turned, writing on the board
add("s87 kept writing", "classcold", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local r = rig("Teacher"); put(r, 16000.6, -17.3, 16000.6, -30, { y = 0.6 }); clip(r, "breathing_idle", t); arm(r, "R", 150 + 8 * math.sin(t * 7), -10 + 12 * math.sin(t * 3)); head(r, 6, 0)
  return move(V(16006.2, 4.4, -10.6), V(16005.6, 4.3, -11.2), V(16000.6, 4.0, -17.3), V(16000.4, 4.0, -17.3), u, T), 58, 9
end, { Teacher = "neutral" })
-- s88 M: his back, chalk ticking, the class blurred behind
add("s88 didn't turn around", "classcold", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local r = rig("Teacher"); put(r, 16000.6, -17.3, 16000.6, -30, { y = 0.6 }); clip(r, "breathing_idle", t); arm(r, "R", 150 + 8 * math.sin(t * 7), -10 + 12 * math.sin(t * 3)); head(r, 6, 0)
  return move(V(16005.4, 6.2, -12.2), V(16005.2, 6.15, -12.6), V(16000.4, 5.4, -17.8), V(16000.4, 5.4, -17.8), u, T), 48, 7.4
end, { Teacher = "neutral" })
-- s89 W YARD: MC small at the 2-A window, cold light
add("s89 I watched", "yard", function(t, u, d, T)
  mcWindow(t, -24); flutter("Scrap", 6, V(15978.0, 3.0 - 1.2 * u, 11.0), t, 2.6)
  return move(V(15962.0, 16.0, 28.0), V(15962.6, 15.8, 27.4), V(15984.6, 4.6, 11.9), V(15984.6, 4.6, 11.9), u, T), 36, 29
end, { MC = "sad" })
-- s90 W: the pieces drift down into the blossom
add("s90 into the sakura", "yard", function(t, u, d, T)
  flutter("Scrap", 6, V(15977.5, 4.0 - 2.6 * u, 10.8), t, 2.4)
  return move(V(15971.0, 16.0, 22.0), V(15971.4, 15.6, 21.6), V(15977.5, 4.0, 10.8), V(15977.5, 3.0, 10.8), u, T), 56, 15
end)
-- s91 W: a black shape drops past the window
add("s91 something else", "yard", function(t, u, d, T)
  notebook(fallCF(0.25 * u, t))
  return move(V(15974.0, 12.0, 22.0), V(15974.3, 11.8, 21.6), V(15982.0, 5.0, 11.9), V(15982.0, 4.4, 11.9), u, T), 56, 13
end)
-- s92 I: the black notebook tumbling through the petals
add("s92 fell with them", "yard", function(t, u, d, T)
  local k = 0.05 + 0.1 * u; local b = notebook(fallCF(k, t))
  return look(V(15981.4, 7.6, 16.0), b.Position), 40, (b.Position - V(15981.4, 7.6, 16.0)).Magnitude
end)
-- s93 W: the notebook falls past the building; MC tiny at the window above
add("s93 black heavy", "yard", function(t, u, d, T)
  mcWindow(t, -36); notebook(fallCF(0.45 + 0.4 * u, t))
  return move(V(15965.0, 22.0, 25.0), V(15965.6, 21.4, 24.4), V(15980.0, 2.0, 12.0), V(15980.0, 0.5, 12.0), u, T), 60, 26
end, { MC = "sad" })
-- s95 I: thud, the notebook hits the grass, petals jump
add("s95 thud", "yard", function(t, u, d, T)
  local k = clamp(0.85 + 0.15 * (u / 0.2)); notebook(fallCF(k, t))
  for i = 1, 5 do
    local p = pr("Jump" .. i, function() return mk(P, "Jump" .. i, V(0.16, 0.02, 0.12), CFrame.new(), Color3.fromRGB(246, 188, 206)) end)
    local j = clamp((u - 0.2) / 0.8); local a = i * 1.26
    p.CFrame = CFrame.new(BOOKAT + V(math.cos(a) * (0.8 + 0.6 * j), 0.05 + 0.9 * math.sin(math.pi * j), math.sin(a) * (0.8 + 0.6 * j))) * CFrame.Angles(j * 4, i, j * 3)
  end
  return look(BOOKAT + V(-1.5, 0.45, 0.9), BOOKAT + V(0, 0.05, 0)), 48, 1.8
end)
-- s96 W: the notebook in the grass, tree and building behind
add("s96 lying in the grass", "yard", function(t, u, d, T)
  notebook(fallCF(1, t))
  return move(BOOKAT + V(-6.0, 1.0, 2.2), BOOKAT + V(-5.5, 1.05, 1.9), BOOKAT + V(4, 3.0, -1.2), BOOKAT + V(4, 3.4, -1.2), u, T), 64, 6.4
end)
-- s97 F: MC at the window above, looking down, shocked
add("s97 under the tree", "yard", function(t, u, d, T)
  notebook(fallCF(1, t)); mcWindow(t, -38)
  return move(V(15980.0, 8.0, 16.0), V(15980.2, 7.9, 15.7), V(15984.4, 4.4, 12.2), V(15984.4, 4.4, 12.2), u, T), 50, 6.4
end, { MC = "shocked" })
-- s98 W YARD at dusk, empty
add("s98 after school", "yarddusk", function(t, u, d, T)
  notebook(fallCF(1, t))
  return move(V(15948.0, -10.3, -8.0), V(15949.4, -10.2, -6.8), V(15974.0, -6.0, 9.0), V(15974.0, -6.0, 9.0), u, T), 62, 34
end)
-- s99 F: MC walks across the yard to the tree, crouches, picks up the notebook
add("s99 picked it up", "yarddusk", function(t, u, d, T)
  local r = rig("MC"); local stop = Vector2.new(15964.0, 13.0)
  local k = clamp(u / 0.6)
  local p = stop
  if k < 1 then p = walk(r, Vector2.new(15956.0, 18.6), stop, t, { speed = 3.4 })
  else p = walk(r, Vector2.new(15956.0, 18.6), stop, t * 0.6 / u, { speed = 3.4 }) end  -- 2026-12-15: hold the last walk pose (idle snapped the arm at 3362)
  local c = ease(clamp((u - 0.6) / 0.25))  -- 2026-12-15: no fast rise at the end (book flipped dark at 3375)
  bend(r, 42 * c); arm(r, "R", 70 * c, 0); head(r, -24 * c, 0)
  if u > 0.82 then notebook(limbCF(r, "Right Arm") * CFrame.new(0, -1.1, -0.2)) else notebook(fallCF(1, t)) end
  local at = V(p.X, -9.6, p.Y)
  return handheld(look(at + V(5.6, 1.3, 0.6), at), T, 1.0), 62, 5.7
end, { MC = "neutral" })
-- held notebook, cover up toward MC's face, in both hands at chest height
local function mcBook(t, tiltUp)
  local r = rig("MC"); put(r, 15970.6, 12.4, 15960, 12.4); clip(r, "breathing_idle", t); arm(r, "L", 62, 16); arm(r, "R", 62, -16); head(r, -26, 0)
  local hand = (limbCF(r, "Left Arm").Position + limbCF(r, "Right Arm").Position) / 2 + V(-0.9, -0.6, 0)
  return r, CFrame.new(hand) * CFrame.Angles(0, 0, math.rad(tiltUp or 30)) * CFrame.Angles(0, math.pi, 0)
end
-- s101 M: low, under the book: he looks down at the cover
add("s101 two white words", "yarddusk", function(t, u, d, T)
  local r, cf = mcBook(t); notebook(cf)
  local f = r.Head.Position
  return move(f + V(-3.0, -2.0, 0.6), f + V(-2.8, -1.9, 0.5), f + V(0, -0.8, 0), f + V(0, -0.8, 0), u, T), 64, 3.4
end, { MC = "shocked" })
-- s102 M: DEATH NOTE big in the near foreground, his face above
add("s102 death note", "yarddusk", function(t, u, d, T)
  local r, cf = mcBook(t, 70); local b = notebook(cf)
  local f = r.Head.Position
  return move(b.Position + V(-2.0, -0.3, -0.16), b.Position + V(-1.85, -0.25, -0.15), (b.Position + f) / 2 + V(0, 0, -0.14), (b.Position + f) / 2 + V(0, 0, -0.14), u, T), 62, 2.0
end, { MC = "shocked" })
-- s103 M: he opens it
add("s103 I opened it", "yarddusk", function(t, u, d, T)
  local r, cf = mcBook(t, 30); notebook(cf)
  local pg = pr("Page", function() return mk(P, "Page", V(1.0, 0.02, 1.4), CFrame.new(), Color3.fromRGB(240, 236, 226)) end)
  local k = ease(clamp(u / 0.7))
  pg.CFrame = cf * CFrame.new(0, 0.09, 0) * CFrame.new(0, 0, -0.7) * CFrame.Angles(math.rad(-170 * k), 0, 0) * CFrame.new(0, 0, 0.7)
  local f = r.Head.Position
  return move(f + V(-4.2, -0.4, 1.0), f + V(-4.0, -0.4, 0.9), f + V(0, -0.9, 0), f + V(0, -0.9, 0), u, T), 54, 4.3
end, { MC = "neutral" })
-- s104 I: the empty first page
add("s104 the first page", "yarddusk", function(t, u, d, T)
  local r, cf = mcBook(t, 30); notebook(cf)
  local pg = pr("Page", function() return mk(P, "Page", V(1.0, 0.02, 1.4), CFrame.new(), Color3.fromRGB(240, 236, 226)) end)
  gui(pg, Enum.NormalId.Top, function(g) for i = 1, 14 do box(g, 0.08, 0.1 + i * 0.058, 0.84, 0.004, Color3.fromRGB(176, 186, 206)) end; box(g, 0.16, 0.06, 0.004, 0.9, Color3.fromRGB(214, 150, 150)) end)
  pg.CFrame = cf * CFrame.new(0, 0.09, -1.42)
  local c = pg.Position
  return move(c + cf.UpVector * 1.75 - cf.LookVector * 0.3, c + cf.UpVector * 1.4 - cf.LookVector * 0.2,  -- 2026-12-15: bigger push (was 15 frozen frames)
    c + cf.LookVector * 0.08, c + cf.LookVector * 0.08, u, T), 46, 1.75
end)
-- s105 C: blank stare (peak 4)
add("s105 and I thought", "yarddusk", function(t, u, d, T)
  local r, cf = mcBook(t, 30); notebook(cf); head(r, -6, 0)
  local f = r.Head.Position
  return move(f + V(-3.0, 0.0, 0.3), f + V(-2.8, 0.0, 0.28), f, f, u, T), 40, 3
end, { MC = "neutral" })
-- s106 M fb of s69: Hana twirling the purple pen, smirking
add("s106 fb grape candy", "classfb", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15998.2, 13.6), Vector2.new(15999.6, 12.8) }); ryoOnDesk(t)
  local h = hanaFront(t); head(h, 8 + 3 * math.sin(t * 11), 0); arm(h, "R", 128, -30)
  local pen = purplePen(h, "R"); pen.CFrame = pen.CFrame * CFrame.Angles(0, t * 9, 0)
  return look(V(15998.4, 4.3, 13.5), V(15995.1, 4.0, 12.6)), 56, 3.5
end, { Hana = "happy" })
-- s107 I fb of s1: the hand writing FREAK
add("s107 fb every morning", "classfb", function(t, u, d, T)
  door(0)
  local g = rig("Hana"); put(g, 15987.25, 12.9, 15987.25, 0); clip(g, "breathing_idle", t)
  bend(g, 28); arm(g, "R", 76 + 6 * math.sin(t * 9), -8); arm(g, "L", 30, 0); head(g, -20, 0)
  local pen = pr("PurplePen", function() return mk(P, "PurplePen", V(0.08, 0.08, 0.7), CFrame.new(), Color3.fromRGB(120, 40, 190)) end)
  hold(g, pen, "R", CFrame.Angles(math.rad(-90), 0, 0))
  return look(V(15991.2, 6.4, 12.2), V(15988.4, 3.6, 11.6)), 54, 3.3
end)
-- s108 F: under the tree he takes out a pen and uncaps it
add("s108 someone wrote", "yarddusk", function(t, u, d, T)
  local r = rig("MC"); put(r, 15971.6, 12.6, 15960, 12.6); clip(r, "breathing_idle", t); head(r, -18, 0)
  arm(r, "L", 62, 16); local k = ease(clamp(u / 0.5)); arm(r, "R", 30 + 40 * k, -16 * k)
  notebook(limbCF(r, "Left Arm") * CFrame.new(0, -1.1, -0.3) * CFrame.Angles(math.rad(90), 0, 0))
  local pen = pr("MCPen", function() return mk(P, "MCPen", V(0.08, 0.08, 0.7), CFrame.new(), Color3.fromRGB(20, 20, 24)) end)
  pen.CFrame = limbCF(r, "Right Arm") * CFrame.new(0, -1.1, -0.2) * CFrame.Angles(math.rad(-90), 0, 0)
  local cap = pr("MCPenCap", function() return mk(P, "MCPenCap", V(0.1, 0.1, 0.22), CFrame.new(), Color3.fromRGB(40, 40, 46)) end)
  cap.CFrame = pen.CFrame * CFrame.new(0, 0, -0.45 - 0.5 * ease(clamp((u - 0.55) / 0.3)))
  return move(V(15964.0, -8.2, 17.0), V(15964.8, -8.3, 16.4), V(15971.6, -9.4, 12.6), V(15971.6, -9.4, 12.6), u, T), 56, 9.2
end, { MC = "sad" })
-- s109 W YARD dusk: MC small under the tree, looks up at the 2-A window
add("s109 tomorrow", "yarddusk", function(t, u, d, T)
  local r = rig("MC"); put(r, 15971.6, 12.6, 15990, 12.0); clip(r, "breathing_idle", t); head(r, 20 * ease(clamp(u / 0.6)), 0); arm(r, "L", 40, 10)
  notebook(limbCF(r, "Left Arm") * CFrame.new(0, -1.1, -0.3) * CFrame.Angles(math.rad(90), 0, 0))
  return move(V(15952.0, -9.6, 22.0), V(15952.8, -9.4, 21.2), V(15976.0, -4.0, 11.0), V(15976.0, -3.2, 11.0), u, T), 64, 24
end, { MC = "neutral" })
-- s110 C: slow smile, push in, holds into the silence (peak 5)
add("s110 I'm the one writing", "yarddusk", function(t, u, d, T)
  local r = rig("MC"); put(r, 15971.6, 12.6, 15960, 12.6); clip(r, "breathing_idle", t); head(r, 2, 0); arm(r, "L", 40, 10)
  notebook(limbCF(r, "Left Arm") * CFrame.new(0, -1.1, -0.3) * CFrame.Angles(math.rad(90), 0, 0))
  local f = r.Head.Position
  return move(f + V(-4.8, 0.1, 0.5), f + V(-3.5, 0.06, 0.36), f, f, u, T), 40, 3.9
end, { MC = "neutral" })
