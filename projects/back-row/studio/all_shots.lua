-- Never Sit By The Window: V1 = shots s1-s12 (projects/back-row/shots.md), cut on the word starts of words.json.
-- Classroom 2-A (library/sets/classroom/build.luau): MC's desk = workspace.SetClass.Desks.MC (15989, z 11, top y 3.45),
-- chair seat z 12.75; window wall x ~15983; back door at x 16016.5, z 13 (Slide model, slides along +Z); platform
-- top y 0.6 at z -16.75. Faces: the "face" column of shots.md (zaiyh 2026-12-14: faces must act).
local CUTS = { 0, 1.12, 2.15, 3.04, 4.22, 4.75, 6.92, 8.30, 9.92, 11.04, 11.96 }
local n = 0
-- PULL[code] = k: that shot's lens backs off along its own axis to k x its focus distance (framing sheet 2026-12-14:
-- close inserts of flat paper/blossom measured detail 0.13-0.4x Old Souls; their surroundings carry the detail). V1 has none.
local PULL = { s27 = 1.6, s28 = 1.5, s32 = 1.4, s50 = 1.7, s51 = 1.7, s52 = 1.7, s61 = 1.5, s68 = 1.25, s74 = 1.25,
  s77 = 1.2, s81 = 1.4, s86 = 1.4, s87 = 1.35, s90 = 1.5, s91 = 1.4,  s95 = 1.8, }
local function add(name, set, fn, emo)
  n += 1; local k = PULL[name:match("^(%S+)")]
  local f = k and function(...) local cf, vf, foc = fn(...); return cf * CFrame.new(0, 0, foc * (k - 1)), vf, foc * k end or fn
  shot(CUTS[n], CUTS[n + 1] - CUTS[n], name, set, f, emo)
end
local MCS, TN = { MC = "sad" }, { Teacher = "neutral" }

-- hand-set lenses never stop (half eased, half linear) and drift a little by hand (video_check: frozen tails)
local function LIN(x) return 0.5 * ease(x) + 0.5 * clamp(x) end
local function move(p0, p1, l0, l1, u, T) return handheld(dolly(p0, p1, l0, l1, u, LIN), T, 1.0) end
local SL = workspace.SetClass.Doors.BackDoor.Slide
local SL0 = SL:GetAttribute("CF0") or SL:GetPivot(); SL:SetAttribute("CF0", SL0)
local FS = workspace.SetClass.Doors.FrontDoor.Slide
function frontDoor(k) FS:PivotTo(FS:GetPivot() + V(0, 0, (-13 - 3.6 * k) - FS.Panel.Position.Z)) end   -- 0 shut (panel z -13) .. 1 open (-Z)
local function door(k) SL:PivotTo(SL0 * CFrame.new(0, 0, 0) + V(0, 0, 3.6 * k)); frontDoor(0) end   -- 0 shut .. 1 open (+Z); the front door shuts unless a shot opens it after
-- MC at his desk: seated (k 1) or standing beside it in the aisle (k 0)
local function mcSeat(r, t, lean)
  local s = r:GetScale()   -- Light is a size up on the extras: his seat sits 0.4 further back so his knees clear the tray
  put(r, 15989, 13.35, 15989, 3.35, { y = 2.0, dy = -1.5 * s - 0.015 * (lean or 0) }); clip(r, "breathing_idle", t); hips(r, 90 - (lean or 0)); r:SetAttribute("QA_Air", true)
  bend(r, lean or 0)
end

-- s1 empty class at dawn: a girl bent over MC's desk writing (face never shown; pink tie on her wrist)
add("s1 girl writes on his desk", "classcold", function(t, u, d, T)
  door(0)
  local g = rig("Hana"); put(g, 15991.2, 11.6, 15980, 11.6); clip(g, "breathing_idle", t)
  bend(g, 28); arm(g, "R", 62 + 6 * math.sin(t * 9), -8); arm(g, "L", 30, 0); head(g, -20, 0)
  return move(V(16004.6, 7.2, 15.6), V(16002.8, 6.6, 14.6), V(15990.6, 3.4, 11.2), V(15990.4, 3.4, 11.2), u, T), 74, 14
end)
-- s2 MC slides the back door open, steps in, stops
add("s2 MC at the back door", "classcold", function(t, u, d, T)
  door(ease(clamp(u / 0.35)))
  local r = rig("MC")
  local a, b = Vector2.new(16018.4, 13.2), Vector2.new(16014.4, 13.2)
  if u < 0.3 then put(r, a.X, a.Y, a.X - 10, a.Y); clip(r, "breathing_idle", t); arm(r, "L", 60, 0)
  else walk(r, a, b, t - 0.3 * d, { speed = 3.4 }) end
  return move(V(16009.0, 4.8, 8.2), V(16009.6, 4.75, 8.8), V(16015.6, 4.5, 13.2), V(16015.0, 4.45, 13.2), u, T), 52, 8
end, MCS)
-- s3 insert: his desk covered in purple words
add("s3 insert desk words", "classcold", function(t, u, d, T)
  door(1)
  return move(V(15989.2, 7.4, 13.4), V(15989.15, 6.0, 12.4), V(15989, 3.5, 11), V(15989, 3.5, 11.05), u, T), 40, 3.4
end)
-- s4 FREAK, LOSER big in the foreground; MC behind them, reading, head down
add("s4 MC reads the words", "classcold", function(t, u, d, T)
  door(1)
  local r = rig("MC"); put(r, 15991.1, 11.3, 15980, 11.3); clip(r, "breathing_idle", t); bend(r, 10 + 8 * u); head(r, -18 - 14 * u, 8 * math.sin(u * 4))
  arm(r, "R", 20 + 30 * smooth(u), 6)
  return move(V(15985.6, 4.1, 10.5), V(15986.9, 3.85, 10.9), V(15990.7, 4.9, 11.25), V(15990.7, 4.75, 11.25), u, T), 50, 4.6
end, MCS)
-- s6 drops into his chair, staring at GHOST
add("s6 drops into his chair", "classcold", function(t, u, d, T)
  door(1)
  local r = rig("MC"); local k = 0.8 + 0.2 * smooth(clamp(u / 0.7))   -- the cut lands as his seat meets the chair (k 0.35 read as standing on it, zaiyh)
  local s = r:GetScale()
  put(r, 15989, 13.35, 15989, 3.35, { y = 2.0, dy = (-1.5 * s - 0.2) * k + 0.6 * (1 - k) }); clip(r, "breathing_idle", t)
  hips(r, 78 * k); r:SetAttribute("QA_Air", true); bend(r, 12 * k); head(r, -18, 0)
  return move(V(15994.2, 4.4, 6.2), V(15993.0, 4.1, 7.4), V(15989, 3.9, 13), V(15989, 3.7, 13), u, T), 50, 7
end, MCS)
-- s7 rubs the word with his thumb, purple smears; sniffs his thumb, frowns
add("s7 rubs the word, sniffs", "classcold", function(t, u, d, T)
  door(1)
  local r = rig("MC"); mcSeat(r, t, 14)
  if u < 0.55 then arm(r, "R", 44 + 9 * math.sin(t * 16), 6 + 5 * math.sin(t * 8)); head(r, -22 + 3 * math.sin(t * 8), 6 * math.sin(t * 3))
  else local k = ease(clamp((u - 0.55) / 0.2)); arm(r, "R", 42 + 95 * k, 6 + 14 * k); head(r, -22 + 18 * k, 0) end
  return move(V(15995.4, 4.7, 5.8), V(15992.4, 3.9, 8.8), V(15989.4, 4.1, 12.9), V(15989.0, 3.9, 12.9), u, T), 52, 6
end, { MC = "worried" })
-- s9 the full class 2-A, sun beams, teacher on the platform
add("s9 the class, teacher", "class", function(t, u, d, T)
  door(1)
  classFull(t, { ["1,6"] = true }); mcSeat(rig("MC"), t)
  local tc = rig("Teacher"); put(tc, 16003, -15.6, 16003, 0, { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 48, 6)
  return move(V(16012.6, 8.2, 17.4), V(16011.0, 7.4, 15.8), V(15999, 3.2, -12), V(15999, 3.1, -12), u, T), 80, 16
end, TN)
-- s10 the teacher reads the register, glances at MC's desk, reads on
add("s10 teacher reads the register", "class", function(t, u, d, T)
  door(1)
  classFull(t, { ["1,6"] = true }); mcSeat(rig("MC"), t)
  local tc = rig("Teacher"); walk(tc, Vector2.new(16004.6, -15.6), Vector2.new(16002.6, -15.6), t, { y = 0.6, speed = 1.4, lookAt = Vector2.new(16002.6, 0) })
  arm(tc, "R", 48, 6)
  local g = math.sin(math.pi * clamp((u - 0.3) / 0.45)); head(tc, -12 + 10 * g, 35 * g)
  return move(V(16008.8, 6.0, -3.4), V(16008.8, 5.0, -7.6), V(16004.0, 3.9, -15.6), V(16002.8, 3.8, -15.6), u, T), 50, 8
end, TN)
-- s11 MC alone at the back by the window, the desk in front of him empty (paper W -> F: every lens over the front desks lost him behind col 1)
add("s11 MC far, last row", "class", function(t, u, d, T)
  door(1)
  classFull(t, { ["1,6"] = true, ["1,5"] = true }); mcSeat(rig("MC"), t)   -- nobody sits in front of him
  return move(V(15991.6, 6.6, -0.6), V(15991.3, 5.2, 3.4), V(15989.6, 4.4, 12.6), V(15989.1, 4.1, 12.6), u, T), 58, 9
end, MCS)
-- s12 sits by the window, hangs his bag on the desk hook
add("s12 hangs his bag", "class", function(t, u, d, T)
  door(1)
  classFull(t, { ["1,6"] = true })
  local r = rig("MC"); mcSeat(r, t, 6); local k = ease(clamp(u / 0.6)); arm(r, "R", 25 + 30 * k, 25 * k); head(r, -8, -20 * k)
  return move(V(15994.4, 4.5, 7.0), V(15993.0, 4.2, 8.4), V(15989.2, 3.9, 13), V(15989.2, 3.9, 13), u, T), 52, 6
end, MCS)
-- Never Sit By The Window: block 2 = s13-s34 (shots.md), appended after v1_shots.lua (uses its move / door / mcSeat).
-- Class: desks COLS x 16000 + {-11,-6.6,-2.2,2.2,6.6,11}, ROWS z {-9,-5,-1,3,7,11} (seat +1.95); back cubbies front
-- z 17.25 (doors 1.8 x 1.75, rows y 1.27 / 3.22, x 15991 / 15993 / 15995 ...); board z -18.9, platform top y 0.6.
-- Yard ground y -12, sakura trunk (15975, 9). Genkan floor y -12, MC's locker x 15999.67 z 54 y -7.07.
-- Faces: the shots.md face column (zaiyh: emotions must read on the face, eyes carry them).
CUTS = { 11.963, 13.654, 14.613, 16.254, 17.213, 18.079, 19.171, 20.004, 20.796, 21.779, 22.663, 23.404, 24.829, 25.829, 26.421, 27.346, 28.938, 29.829, 30.954, 32.1, 32.833, 34.042 }
n = 0
local NOFRONT = { ["1,6"] = true, ["1,5"] = true }   -- MC's desk + the empty one in front of him (from s11 on)

-- shot props live in ShotProps (parked when a frame doesn't use them)
local function pr(name, make)
  local x = P:FindFirstChild(name)
  if not x then x = make(); x.Name = name; x.Parent = P end
  used[x] = true; return x
end
local function sheet(name, col) return pr(name, function() return mk(P, name, V(0.85, 0.02, 1.15), CFrame.new(), col or Color3.fromRGB(246, 244, 236)) end) end
local function scrapsAt(prefix, k, cfFn)   -- k paper scraps placed by cfFn(i)
  for i = 1, k do local p = pr(prefix .. i, function() return mk(P, prefix .. i, V(0.42, 0.015, 0.55), CFrame.new(), Color3.fromRGB(244, 242, 234)) end); p.CFrame = cfFn(i) end
end
local function tilt(i, t) return CFrame.Angles(math.sin(t * 3 + i) * 0.9, i * 1.7 + t * 0.6, math.cos(t * 2.4 + i) * 0.9) end
local function lerpV(a, b, u) return a + (b - a) * u end
local function MCback(t)   -- MC standing against the back cubbies, shoulders to the upper door at x 15993
  local r = rig("MC"); put(r, 15992.8, 16.55, 15992.8, 0); clip(r, "breathing_idle", t); return r
end

-- s13 YARD: the old sakura in bloom under the 2-A window
add("s13 the sakura", "yard", function(t, u, d, T)
  return move(V(15947.60, -10.40, -6.40), V(15952.64, -9.68, -2.44), V(15978.00, 1.60, 9.00), V(15978.78, 2.91, 9.62), u, T), 56, 30
end)
-- s14 CLASS from the side: MC chin on hand by the window, petals past the glass, the class busy
add("s14 MC chin on hand", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["1,1"] = true, ["1,2"] = true })
  local r = rig("MC"); mcSeat(r, t, 8); arm(r, "R", 128, -28); head(r, -6, -24 + 4 * math.sin(t * 0.8))
  return move(V(15985.30, 8.00, -15.40), V(15985.55, 7.25, -11.43), V(15988.40, 3.40, 13.00), V(15988.45, 3.14, 13.83), u, T), 72, 29
end, { MC = "sad" })
-- s15 a petal lands on his desk; he moves his book so it stays
add("s15 petal on the desk", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local r = rig("MC"); mcSeat(r, t, 10)
  local kp = clamp(u / 0.55); local pet = pr("Petal", function() return mk(P, "Petal", V(0.16, 0.02, 0.12), CFrame.new(), Color3.fromRGB(246, 188, 206)) end)
  pet.CFrame = CFrame.new(15988.6 + 0.25 * math.sin(kp * 7), 3.55 + 2.6 * (1 - ease(kp)), 10.5 + 0.15 * math.cos(kp * 5)) * CFrame.Angles(0, kp * 4, (1 - kp) * 0.8)
  local kb = ease(clamp((u - 0.55) / 0.35)); local bk = pr("Book", function() return mk(P, "Book", V(0.9, 0.12, 1.2), CFrame.new(), Color3.fromRGB(70, 110, 170)) end)
  bk.CFrame = CFrame.new(15988.9 + 0.9 * kb, 3.59, 10.7) * CFrame.Angles(0, 0.2 * kb, 0)
  arm(r, "R", 46 + 10 * kb, -6 - 14 * kb); head(r, -30, 0)
  return move(V(15991.60, 3.90, 6.00), V(15990.88, 4.08, 8.52), V(15988.80, 3.70, 11.60), V(15988.69, 3.83, 12.19), u, T), 58, 5
end, { MC = "sad" })
-- s16 Hana at the front door, smiling, the sun behind her; pink tie on the wrist
add("s16 Hana at the door", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT); mcSeat(rig("MC"), t)
  frontDoor(1); local h = rig("Hana"); put(h, 16015.9, -13.0, 16000, -7); clip(h, "breathing_idle", t)
  local w = ease(clamp((u - 0.2) / 0.3)); arm(h, "R", 40 + 110 * w, 10 + 8 * math.sin(t * 9) * w); head(h, 4, 8)
  return move(V(16009.4, 4.7, -9.6), V(16010.8, 4.55, -10.8), V(16016.2, 4.6, -13.0), V(16016.2, 4.5, -13.0), u, T), 44, 6.6
end, { Hana = "happy" })
-- s17 the back corner: the three delinquents sprawled at their desks; Ryo cracks his knuckles, grins
add("s17 the bullies' corner", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true, ["6,5"] = true, ["5,5"] = true, ["6,4"] = true }); mcSeat(rig("MC"), t)
  local ry = rig("Ryo"); seatAt(ry, 6, 6, t, -6); bend(ry, -14)
  local c = math.sin(t * 10); arm(ry, "R", 84, -32 + 4 * c); arm(ry, "L", 84, -32 - 4 * c); head(ry, 6, -10)
  local a = rig("RyoA"); seatAt(a, 5, 6, t, 0); bend(a, -10); arm(a, "R", 170, 20); arm(a, "L", 150, -10)
  local b = rig("RyoB"); put(b, 16009.0, 9.6, 16011, 12.9); clip(b, "breathing_idle", t); laugh(b, t)
  return move(V(16025.40, 5.20, 14.40), V(16023.50, 4.82, 13.26), V(16009.50, 4.00, 12.20), V(16009.18, 3.94, 12.01), u, T), 74, 14.5
end, { Ryo = "happy", RyoA = "happy", RyoB = "happy" })
-- s19 his two friends high-five, laughing
add("s19 high-five", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true })
  local a, b = rig("RyoA"), rig("RyoB")
  put(a, 15997.9, 15.4, 16002, 15.4); put(b, 16000.7, 15.4, 15996, 15.4); clip(a, "breathing_idle", t); clip(b, "breathing_idle", t)
  local k = math.sin(math.pi * clamp(u / 0.45)); local after = clamp((u - 0.45) / 0.55)
  arm(a, "R", 60 + 110 * k, 8); arm(b, "L", 60 + 110 * k, 8)
  if after > 0 then laugh(a, t); laugh(b, t + 0.3) end
  return move(V(15998.8, 4.7, 7.4), V(15999.1, 4.6, 8.4), V(15999.3, 4.4, 15.4), V(15999.3, 4.4, 15.4), u, T), 50, 7.6
end, { RyoA = "happy", RyoB = "happy" })
-- s20 GENKAN: Ryo squeezes glue into MC's slippers in his shoe locker
add("s20 glue in the slippers", "genkan", function(t, u, d, T)
  local r = rig("Ryo"); put(r, 15998.3, 54.6, 15999.7, 54.6); clip(r, "breathing_idle", t)
  local sq = math.sin(t * 7); arm(r, "R", 86 + 4 * sq, 6); arm(r, "L", 60, -10); head(r, -16, 12); bend(r, 8)
  local g = pr("Glue", function() local p = mk(P, "Glue", V(0.5, 0.22, 0.22), CFrame.new(), Color3.fromRGB(236, 236, 228), nil, Enum.PartType.Cylinder); return p end)
  hold(r, g, "R", CFrame.Angles(0, 0, rad(-60)))
  return move(V(15998.2, -6.8, 45.2), V(15998.3, -7.0, 46.6), V(15998.7, -7.7, 54.6), V(15998.7, -7.8, 54.6), u, T), 46, 8.6
end, { Ryo = "happy" })
-- s21 insert: his foot sinks into the slipper, glue oozes
add("s21 foot in the glue", "genkan", function(t, u, d, T)
  local r = rig("MC"); put(r, 15998.1, 50.9, 15998.1, 40, { dy = -0.08 * ease(u) }); clip(r, "breathing_idle", t)
  local sl = pr("Slipper", function() return mk(P, "Slipper", V(0.9, 0.3, 1.5), CFrame.new(), Color3.fromRGB(70, 120, 200)) end)
  sl.CFrame = CFrame.new(15998.55, -11.35, 50.7)
  local ooze = pr("Glue", function() return mk(P, "Glue", V(1, 0.1, 1), CFrame.new(), Color3.fromRGB(250, 246, 226), Enum.Material.SmoothPlastic) end); ooze.Reflectance = 0.12
  local k = ease(clamp(u / 0.8)); ooze.Size = V(1.3 + 0.7 * k, 0.12, 1.9 + 0.7 * k); ooze.CFrame = CFrame.new(15998.55, -11.44, 50.7); ooze.Transparency = 0
  return move(V(15997.45, -9.1, 48.2), V(15997.6, -9.5, 48.7), V(15998.55, -11.3, 50.9), V(15998.55, -11.35, 50.9), u, T), 52, 3.2
end)
-- s22 Ryo rips a worksheet in half over MC's desk
add("s22 homework ripped", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT); local m = rig("MC"); mcSeat(m, t, 4); head(m, 14, 0)
  local r = rig("Ryo"); put(r, 15991.3, 11.6, 15988, 11.6); clip(r, "breathing_idle", t)
  local k = ease(clamp((u - 0.3) / 0.4)); arm(r, "R", 96, 8 + 40 * k); arm(r, "L", 96, 8 + 40 * k); head(r, -10, 0)
  local L, Rr = sheet("HalfL"), sheet("HalfR"); L.Size = V(0.85, 0.02, 0.58); Rr.Size = V(0.85, 0.02, 0.58)
  local c = CFrame.new(15990.4, 5.0, 11.6) * CFrame.Angles(rad(80), 0, 0)
  L.CFrame = c * CFrame.new(0, 0, -0.3 - 0.9 * k) * CFrame.Angles(0, 0, -0.3 * k); Rr.CFrame = c * CFrame.new(0, 0, 0.3 + 0.9 * k) * CFrame.Angles(0, 0, 0.3 * k)
  return move(V(15983.96, 4.90, 6.45), V(15984.86, 4.75, 7.64), V(15990.80, 4.90, 11.80), V(15990.80, 4.90, 11.80), u, T), 50, 7.4
end, { Ryo = "happy", MC = "sad" })
-- s23 the friends fling handfuls of paper up (whip)
add("s23 papers thrown", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT); mcSeat(rig("MC"), t)
  local a, b = rig("RyoA"), rig("RyoB"); put(a, 15991.6, 10.0, 15988, 11); put(b, 15991.8, 13.4, 15988, 12); clip(a, "breathing_idle", t); clip(b, "breathing_idle", t)
  local k = ease(clamp(u / 0.55)); arm(a, "R", 50 + 120 * k, 10); arm(a, "L", 50 + 120 * k, 10); arm(b, "R", 40 + 130 * k, 6); arm(b, "L", 40 + 130 * k, 6)
  if u > 0.5 then laugh(a, t); laugh(b, t + 0.2) end
  scrapsAt("Scrap", 14, function(i) local h = hash("sc" .. i); local up = clamp((u - 0.2) / 0.8)
    return CFrame.new(15990.5 + (h - 0.5) * 4 * up, 5.2 + up * (3 + 2 * h), 11.6 + (hash("sz" .. i) - 0.5) * 4 * up) * tilt(i, t) end)
  return move(V(15985.9, 4.6, 7.4), V(15986.6, 5.4, 8.6), V(15991.4, 5.4, 11.6), V(15991.0, 7.0, 11.6), u, T), 56, 6
end, { RyoA = "happy", RyoB = "happy" })
-- s24 the paper drifts down over the class like snow; MC sits still under it
add("s24 paper like snow", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["6,1"] = true, ["5,1"] = true }); local r = rig("MC"); mcSeat(r, t, 12); head(r, -26, 0)
  scrapsAt("Scrap", 14, function(i) local h = hash("sc" .. i); local y = 9.2 - 5.4 * clamp(u * (0.7 + 0.6 * h) + h * 0.2)
    return CFrame.new(15986.5 + h * 10 + 0.4 * math.sin(t * 2 + i), y, 6 + hash("sz" .. i) * 8 + 0.3 * math.cos(t * 1.7 + i)) * tilt(i, t) end)
  return move(V(16012.20, 9.40, -17.00), V(16010.40, 8.20, -14.00), V(15990.00, 3.80, 11.00), V(15989.58, 3.32, 12.10), u, T), 74, 33
end, { MC = "sad" })
-- s25 Ryo grabs MC's collar at the back of the class and shoves (whip)
add("s25 Ryo shoves MC", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local m = rig("MC"); local k = ease(clamp((u - 0.45) / 0.3))
  put(m, 15992.8, 16.0 + 0.5 * k, 15992.8, 0); clip(m, "breathing_idle", t); bend(m, -14 * k); arm(m, "R", 30 + 30 * k, 20); arm(m, "L", 30 + 30 * k, 20); head(m, 10 * k, 0)
  local r = rig("Ryo"); put(r, 15992.8, 14.0 + 0.6 * k, 15992.8, 30); clip(r, "breathing_idle", t); arm(r, "R", 92, -6); arm(r, "L", 92, -6); bend(r, 3 * k)
  return move(V(15999.8, 5.0, 10.0), V(15999.5, 4.95, 10.4), V(15992.8, 4.5, 14.6), V(15992.8, 4.5, 15.2), u, T), 56, 8
end, { Ryo = "happy", MC = "shocked" })
-- s26 MC hits the metal cubby lockers
add("s26 into the lockers", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local m = MCback(t); local hit = math.exp(-u * 6); bend(m, -10 * hit); head(m, -6 - 14 * (1 - hit), 6 * math.sin(t * 20) * hit)
  arm(m, "R", 18, 24); arm(m, "L", 18, 24)
  local cf = move(V(15998.52, 4.40, 8.88), V(15997.64, 4.30, 10.64), V(15992.80, 4.40, 16.80), V(15992.80, 4.30, 16.80), u, T)
  return shake(cf, T, 3 * hit), 51, 8.8
end, { MC = "sad" })
-- the dented locker door (x 15993, upper row): an overlay that buckles, then swings
local function bentDoor(k, swing)
  local dr = pr("BentDoor", function() return mk(P, "BentDoor", V(1.8, 1.75, 0.1), CFrame.new(), Color3.fromRGB(214, 210, 198), Enum.Material.Metal) end)
  local dn = pr("Dent", function() return mk(P, "Dent", V(0.6, 0.5, 0.06), CFrame.new(), Color3.fromRGB(170, 166, 156), Enum.Material.Metal) end)
  local hinge = CFrame.new(15992.1, 3.22, 17.19) * CFrame.Angles(0, -rad(swing), 0)
  dr.CFrame = hinge * CFrame.new(0.9, 0, 0) * CFrame.Angles(rad(4 * k), 0, rad(2 * k))
  dn.CFrame = dr.CFrame * CFrame.new(0.2, 0.1, -0.06 + 0.02 * k); dn.Transparency = 1 - k
end
-- s27 insert: a little locker door slams and dents (Bang.)
add("s27 the door dents", "class", function(t, u, d, T)
  door(1); local k = clamp(u / 0.15); bentDoor(k, 0)
  local cf = move(V(15993.90, 3.70, 13.90), V(15993.72, 3.52, 14.62), V(15993.00, 3.00, 17.20), V(15992.97, 2.92, 17.31), u, T)
  return shake(cf, T, 4 * math.exp(-u * 5)), 50, 3.3
end)
-- s28 insert: the bent door swings open, a book falls out
add("s28 the door swings", "class", function(t, u, d, T)
  door(1); bentDoor(1, 50 * ease(clamp(u / 0.6)))
  local bk = pr("FallBook", function() return mk(P, "FallBook", V(0.9, 1.2, 0.2), CFrame.new(), Color3.fromRGB(170, 60, 60)) end)
  local f = clamp((u - 0.3) / 0.7); bk.CFrame = CFrame.new(15993.1, 3.1 - 2.6 * f * f, 16.9 - 0.6 * f) * CFrame.Angles(rad(-80 * f), 0.3, 0)
  return move(V(15994.8, 3.4, 14.4), V(15994.5, 3.0, 14.8), V(15993.1, 2.8, 17.0), V(15993.1, 2.2, 17.0), u, T), 50, 3
end)
-- s29 the teacher at his podium, chalk in hand, watching; MC against the lockers at the back
add("s29 the teacher watches", "class", function(t, u, d, T)
  door(1); frontDoor(1); classFull(t, NOFRONT); local m = MCback(t); head(m, -14, 0)
  local tc = rig("Teacher"); put(tc, 16000, -15.2, 15993, 16, { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60 + 8 * math.sin(t * 5), 10); head(tc, -4, 14 * math.sin(t * 1.3))
  return move(V(16025.40, 5.40, -12.00), V(16022.40, 4.80, -13.80), V(16000.00, 4.60, -16.20), V(15999.30, 4.46, -16.62), u, T), 56, 24
end, { Teacher = "neutral", MC = "sad" })
local function teacherLight()
  local f = pr("TeacherKey", function() local q = mk(P, "TeacherKey", V(0.2, 0.2, 0.2), CFrame.new(), Color3.new(1, 1, 1)); q.Transparency = 1; q.CastShadow = false
    local l = Instance.new("PointLight"); l.Color = Color3.fromRGB(255, 236, 214); l.Brightness = 2.2; l.Range = 14; l.Shadows = false; l.Parent = q; return q end)
  f.CFrame = CFrame.new(16003.5, 8.6, -10.5)
end
-- s30 his eyes on MC, no expression
add("s30 he looked at me", "class", function(t, u, d, T)
  door(1); teacherLight(); classFull(t, NOFRONT)
  local tc = rig("Teacher"); put(tc, 16000, -15.2, 15993, 16, { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60, 10)
  return move(V(15998.6, 5.6, -8.6), V(15998.9, 5.4, -9.4), V(16000, 5.2, -15.2), V(16000, 5.1, -15.2), u, T), 40, 6.4
end, { Teacher = "neutral" })
-- s31 then he turns to the board (seen from the side: the teacher's shirt texture has text printed on its back)
add("s31 turns to the board", "class", function(t, u, d, T)
  door(1); teacherLight(); classFull(t, NOFRONT)
  local tc = rig("Teacher"); local k = ease(clamp(u / 0.7))
  put(tc, 16000, -15.2 - 0.6 * k, 16000 + 7 * (1 - k), -13.6 + 30 * math.cos(math.pi * k), { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60 + 20 * k, 10)
  return move(V(16008.80, 4.80, -9.00), V(16007.36, 4.44, -10.44), V(16000.00, 4.40, -14.20), V(15999.78, 4.34, -14.82), u, T), 50, 9.4
end, { Teacher = "neutral" })
-- s32 "Page forty, everyone.": he writes P.40 on the board
add("s32 P.40 on the board", "class", function(t, u, d, T)
  door(1); teacherLight(); classFull(t, NOFRONT)
  local tc = rig("Teacher"); put(tc, 16000, -17.2, 16000, -30, { y = 0.6 }); clip(tc, "breathing_idle", t)
  arm(tc, "R", 150 + 6 * math.sin(t * 12), -10 + 10 * math.sin(t * 6)); head(tc, 10, 0)
  local p = pr("P40", function()
    local q = mk(P, "P40", V(3.6, 1.8, 0.02), CFrame.new(), Color3.new(0, 0, 0)); q.Transparency = 1
    local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.LightInfluence = 1; g.Parent = q
    local l = Instance.new("TextLabel"); l.Name = "T"; l.Size = UDim2.fromScale(1, 1); l.BackgroundTransparency = 1; l.Text = "P.40"
    l.Font = Enum.Font.PatrickHand; l.TextScaled = true; l.TextColor3 = Color3.fromRGB(236, 236, 226); l.Parent = g
    return q
  end)
  p.CFrame = CFrame.new(16003.2, 5.6, -18.55) * CFrame.Angles(0, math.pi, 0)
  p.SurfaceGui.T.MaxVisibleGraphemes = math.floor(clamp(u / 0.8) * 4 + 0.5)
  return move(V(16004.8, 5.1, -13.0), V(16004.5, 5.08, -13.4), V(16001.4, 5.2, -18.4), V(16001.4, 5.2, -18.4), u, T), 52, 6.2
end, { Teacher = "neutral" })
-- s33 Hana walks down the aisle toward the lens (travel)
add("s33 Hana down the aisle", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT); mcSeat(rig("MC"), t)
  local h = rig("Hana"); local p = walk(h, Vector2.new(15991.2, -4), Vector2.new(15991.2, 8), t, { speed = 3.2 })
  local z = p.Y
  return handheld(look(V(15991.3, 4.9, z + 9.2), V(15991.2, 4.4, z)), T, 0.8), 46, 9.2
end, { Hana = "happy" })
-- s34 two-shot at the desks: she sits down next to him
add("s34 she sits beside him", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["2,6"] = true, ["2,5"] = true, ["1,4"] = true, ["2,4"] = true }); local m = rig("MC"); mcSeat(m, t); head(m, 0, 24)
  local h = rig("Hana"); local k = 0.55 + 0.45 * smooth(clamp(u / 0.6)); local s = h:GetScale()
  put(h, 15993.4, 12.95, 15993.4, 2.95, { y = 2.0, dy = -1.5 * s * k + 0.9 * (1 - k) }); clip(h, "breathing_idle", t); hips(h, 90 * k); h:SetAttribute("QA_Air", true)
  head(h, 0, -22 * k)
  return move(V(15986.0, 4.6, 7.6), V(15986.3, 4.55, 8.1), V(15990.6, 4.0, 12.4), V(15990.6, 4.0, 12.4), u, T), 70, 7.2
end, { Hana = "happy", MC = "worried" })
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
  return move(V(15997.4, -8.3, 58.8), V(15997.42, -8.35, 58.4), V(15998.1, -8.8, 52.6), V(15998.1, -8.8, 52.6), u, T), 60, 6
end, { Hana = "worried", MC = "sad" })
-- s36 waist-up on her: scraping, pink hair tie on the wrist, looking up at him
add("s36 the ruler and the tie", "genkan", function(t, u, d, T)
  local h = genkanScrape(t, u); head(h, 8, -6); arm(h, "L", 42, 26); arm(h, "R", 46 + 6 * math.sin(t * 9), -24)
  return move(V(15997.6, -7.6, 55.4), V(15997.62, -7.62, 55.3), V(15998.0, -8.1, 52.6), V(15998.0, -8.1, 52.6), u, T), 66, 2.9
end, { Hana = "worried", MC = "sad" })
-- s37 over MC's shoulder: "They're animals," frowning toward the class
add("s37 they're animals", "genkan", function(t, u, d, T)
  local h = genkanScrape(t, u); head(h, 8, 34 - 8 * smooth(clamp(u / 0.5)))
  return move(V(15997.45, -7.3, 57.6), V(15997.47, -7.32, 57.4), V(15998.0, -7.9, 52.6), V(15998.0, -7.9, 52.6), u, T), 52, 5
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
  local s2 = pr("Twine2", function() return mk(P, "Twine2", V(1.08, 0.66, 0.05), CFrame.new(), Color3.fromRGB(120, 84, 52)) end); s2.CFrame = CFrame.new(STEP3 + V(0, 0.33, 0))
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
-- Never Sit By The Window: block 4 = s57-s82 (shots.md), the twist. Appended after b3_shots.lua.
-- The crowd rings MC's desk (desk top y 3.53 at 15989, 11); Ryo stands ON the desk; MC stops in the aisle at
-- (15996.2, 12.6) facing the crowd; Hana stands at the front of the crowd facing him. Light goes cold from s66.
-- Flashbacks (fb) use the drained moods classfb / stairsfb.
CUTS = { 59.5, 60.6, 61.767, 62.808, 64.292, 65.25, 66.758, 67.883, 69.654, 71.344, 72.691, 73.428, 74.607, 77.154, 78.586, 80.396, 81.828, 83.439, 85.381, 86.614, 87.748, 89.473, 90.306, 91.848, 93.623, 94.289, 95.481 }
n = 0
local DESK = V(15989.4, 0, 11.6)
local MCP, HP = Vector2.new(15996.6, 12.6), Vector2.new(15995.1, 12.6)

local function pr(name, make)
  local x = P:FindFirstChild(name)
  if not x then x = make(); x.Name = name; x.Parent = P end
  used[x] = true; return x
end
-- the ring: 12 extras round the desk, all facing it, on free floor (Studio box test against SetClass: no desk, chair
-- or bag inside a 2.0 x 4.6 x 1.1 body; >= 2.1 studs apart; clear of MC and Hana in the aisle)
local RING = { Vector2.new(15991.0, 12.8), Vector2.new(15987.0, 11.6), Vector2.new(15991.0, 9.6), Vector2.new(15989.4, 14.4),
  Vector2.new(15987.0, 14.0), Vector2.new(15986.6, 9.2), Vector2.new(15991.8, 14.8), Vector2.new(15987.8, 16.0),
  Vector2.new(15990.2, 16.4), Vector2.new(15986.6, 6.8), Vector2.new(15994.2, 14.8), Vector2.new(15995.4, 9.6) }
-- the outer crowd (reviewer round 1: "everyone laughed" showed a near-empty room): 11 more on free floor 5-13 studs out
for _, q in { Vector2.new(15991.2, 5.6), Vector2.new(15986.8, 4.4), Vector2.new(15996.4, 14.8), Vector2.new(15995.6, 5.6),
  Vector2.new(15998.4, 15.6), Vector2.new(15986.4, 2.0), Vector2.new(15999.6, 12.8), Vector2.new(15999.6, 8.8),
  Vector2.new(16000.4, 10.8), Vector2.new(16000.4, 14.8), Vector2.new(16000.0, 6.4) } do RING[#RING + 1] = q end
local function crowdAround(t, mode, skipNear)
  for i, p in RING do
    local near = false
    for _, q in (typeof(skipNear) == "Vector2" and { skipNear } or skipNear or {}) do if (p - q).Magnitude < 2.0 then near = true end end
    if not near then
      local r = rig("X" .. i); local j = hash("X" .. i)
      put(r, p.X + 0.08 * math.sin(t * 3 + j * 9), p.Y, DESK.X, DESK.Z); clip(r, "breathing_idle", t + j * 3)
      head(r, 14, 0)
      if mode == "phones" and i % 3 ~= 0 then
        arm(r, "R", 118 + 6 * math.sin(t * 4 + j * 5), 0)
        local ph = pr("Phone" .. i, function() return mk(P, "Phone" .. i, V(0.36, 0.7, 0.06), CFrame.new(), Color3.fromRGB(28, 30, 36)) end)
        hold(r, ph, "R", CFrame.Angles(0, 0, 0) * CFrame.new(0, -0.1, 0))
      elseif mode == "laugh" then
        laugh(r, t + j); if i % 4 == 0 then arm(r, "R", 92, 0) end
      end
    end
  end
end
local function ryoOnDesk(t)
  local r = rig("Ryo"); put(r, 15989.0, 11.2, 16000, 11.2, { y = 3.53 }); clip(r, "breathing_idle", t); return r
end
local function letterIn(r, side, name)
  local l = pr(name or "RyoLetter", function() return mk(P, name or "RyoLetter", V(0.8, 1.05, 0.02), CFrame.new(), Color3.fromRGB(176, 206, 240)) end)
  hold(r, l, side, CFrame.Angles(math.rad(-80), 0, 0) * CFrame.new(0, 0, -0.3)); return l
end
local function purplePen(r, side)
  local pen = pr("PurplePen", function() return mk(P, "PurplePen", V(0.08, 0.08, 0.7), CFrame.new(), Color3.fromRGB(120, 40, 190)) end)
  hold(r, pen, side or "R", CFrame.Angles(math.rad(-90), 0, 0)); return pen
end
local function mcStop(t) local m = rig("MC"); put(m, MCP.X, MCP.Y, DESK.X, DESK.Z); clip(m, "breathing_idle", t); return m end
local function hanaFront(t) local h = rig("Hana"); put(h, HP.X, HP.Y, MCP.X, MCP.Y); clip(h, "breathing_idle", t); return h end

-- s57 W CLASS morning: a crowd packed at the back (from the high front corner)
add("s57 the next morning", "class", function(t, u, d, T)
  door(0); crowdAround(t); ryoOnDesk(t)
  return move(V(16012.2, 9.4, -17.0), V(16011.2, 8.8, -15.4), V(15991, 4.2, 11), V(15991, 4.0, 11.4), u, T), 74, 31
end)
-- s58 F: MC slides the back door open and stops
add("s58 the door opens", "class", function(t, u, d, T)
  door(ease(clamp(u / 0.45))); crowdAround(t)
  local m = rig("MC"); put(m, 16017.6, 13.0, 15990, 12.6); clip(m, "breathing_idle", t); arm(m, "L", 40 * (1 - ease(clamp(u / 0.5))), 10); head(m, 4, 0)
  return move(V(16008.4, 4.9, 10.4), V(16009.4, 4.7, 11.0), V(16017.2, 4.6, 13.0), V(16017.2, 4.5, 13.0), u, T), 50, 9
end, { MC = "shocked" })
-- s59 W: packed, phones up, pushing (from the doorway)
add("s59 around my desk", "class", function(t, u, d, T)
  door(1); crowdAround(t, "phones", { Vector2.new(16000.4, 14.8), Vector2.new(16000.4, 10.8), Vector2.new(15999.6, 12.8) }); ryoOnDesk(t)
  return move(V(16016.0, 5.6, 13.2), V(16014.2, 5.4, 13.0), V(15990, 4.8, 11.6), V(15990, 4.8, 11.6), u, T), 66, 22
end)
-- s60 F: Ryo standing on top of MC's desk
add("s60 Ryo on the desk", "class", function(t, u, d, T)
  door(1); crowdAround(t, "phones"); local r = ryoOnDesk(t); arm(r, "L", 30, -10); arm(r, "R", 40 + 10 * math.sin(t * 3), 20); head(r, 4, 0)
  letterIn(r, "R")
  return move(V(16001.4, 6.8, 4.4), V(16000.4, 6.6, 5.4), V(15989.2, 6.8, 11.2), V(15989.2, 6.9, 11.2), u, T), 52, 13
end, { Ryo = "happy" })
-- s61 I: Ryo's hand fanning the blue envelopes
add("s61 my letters", "class", function(t, u, d, T)
  door(1); local r = ryoOnDesk(t); arm(r, "R", 70, 30 + 14 * math.sin(t * 6)); head(r, 0, 0)
  for i = 1, 5 do
    local e = pr("Fan" .. i, function() return mk(P, "Fan" .. i, V(1.0, 0.62, 0.03), CFrame.new(), Color3.fromRGB(150 + i * 5, 186 + i * 3, 232)) end)
    local hand = limbCF(r, "Right Arm") * CFrame.new(0, -1.1, -0.1)
    e.CFrame = CFrame.new(hand.Position) * CFrame.Angles(0, math.rad(90), 0) * CFrame.Angles(0, 0, math.rad(-40 + i * 16 + 4 * math.sin(t * 6)))
  end
  local hp = (limbCF(r, "Right Arm") * CFrame.new(0, -1.1, 0)).Position
  return move(hp + V(1.6, 0.2, -1.3), hp + V(1.4, 0.1, -1.1), hp, hp, u, T), 46, 2.1
end)
-- s62 M: Ryo reads a letter out, mocking
add("s62 dear mom he read", "class", function(t, u, d, T)
  door(1); crowdAround(t); local r = ryoOnDesk(t); arm(r, "R", 96, 14); arm(r, "L", 96, -14); head(r, -14 + 4 * math.sin(t * 7), 0)
  letterIn(r, "R")
  return move(V(15993.0, 7.3, 8.6), V(15992.6, 7.35, 9.0), V(15989.0, 7.9, 11.2), V(15989.0, 7.9, 11.2), u, T), 46, 4.6
end, { Ryo = "happy" })
-- s63 W: Ryo pouts on the desk; the crowd cracks up around him
add("s63 in a baby voice", "class", function(t, u, d, T)
  door(1); crowdAround(t, "laugh"); local r = ryoOnDesk(t); arm(r, "R", 96, 14); arm(r, "L", 60, -40); bend(r, 10); head(r, 10, 14)
  letterIn(r, "R")
  return move(V(16008.2, 8.8, -14.4), V(16007.2, 8.4, -13.0), V(15991, 4.6, 11.4), V(15991, 4.6, 11.4), u, T), 70, 28
end, { Ryo = "happy" })
-- s64 M: "I miss you so much": hugs the letter, fake crying
add("s64 I miss you", "class", function(t, u, d, T)
  door(1); crowdAround(t, "laugh"); local r = ryoOnDesk(t); local w = math.sin(t * 9)
  arm(r, "R", 70, -48); arm(r, "L", 70, 48); bend(r, 12 + 4 * w); head(r, 12 + 5 * w, 0)
  local l = letterIn(r, "R"); l.CFrame = limbCF(r, "Torso") * CFrame.new(0, 0.2, -0.62)
  return move(V(15992.6, 7.2, 8.8), V(15992.3, 7.25, 9.2), V(15989.0, 7.6, 11.2), V(15989.0, 7.6, 11.2), u, T), 50, 4.2
end, { Ryo = "happy" })
-- s65 W: the whole class laughing, pointing
add("s65 everyone laughed", "class", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(16000.4, 10.8) }); local r = ryoOnDesk(t); laugh(r, t)
  return move(V(16001.0, 4.6, -13.0), V(16000.4, 4.5, -11.8), V(15992.0, 4.0, 11.6), V(15992.0, 4.0, 11.6), u, T), 60, 25
end)
-- s66 M (cold light from here): MC scans the crowd
add("s66 I looked for Hana", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(15994.6, 9.9) }); ryoOnDesk(t)
  local m = mcStop(t); head(m, 2, -24 + 48 * smooth(clamp(u / 0.9)))
  return move(V(15994.4, 4.5, 9.7), V(15994.7, 4.45, 10.1), V(15996.2, 4.6, 12.6), V(15996.2, 4.6, 12.6), u, T), 56, 3.4
end, { MC = "shocked" })
-- s67 F: the crowd parts: Hana at the front, laughing (his eyes)
add("s67 she was laughing", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(16001.2, 13.6) }); ryoOnDesk(t)
  local h = hanaFront(t); laugh(h, t); arm(h, "R", 30, 10)
  return move(V(16001.2, 4.4, 13.6), V(16000.4, 4.35, 13.4), V(15994.8, 3.6, 12.6), V(15994.8, 3.6, 12.6), u, T), 60, 6.4
end, { Hana = "happy" })
-- s68 C (peak 2): head back, laughing hardest
add("s68 the loudest", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15997.7, 12.0), Vector2.new(15999.6, 12.8) }); ryoOnDesk(t)
  local h = hanaFront(t); laugh(h, t); head(h, 12 + 5 * math.sin(t * 13), 0)
  return move(V(15997.7, 4.2, 12.0), V(15997.5, 4.2, 12.1), V(15994.8, 4.2, 12.6), V(15994.8, 4.2, 12.6), u, T), 44, 3
end, { Hana = "happy" })
-- s69 M: twirls a purple pen by her face, still laughing; pink tie on the wrist (clue 1+2 pay off)
add("s69 the purple pen", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15998.2, 13.6) }); ryoOnDesk(t)
  local h = hanaFront(t); head(h, 8 + 3 * math.sin(t * 11), 0); arm(h, "R", 128, -30)
  local pen = purplePen(h, "R"); pen.CFrame = pen.CFrame * CFrame.Angles(0, t * 9, 0)
  return move(V(15998.2, 4.3, 13.6), V(15998.0, 4.3, 13.4), V(15994.8, 4.0, 12.6), V(15994.8, 4.0, 12.6), u, T), 56, 3.5
end, { Hana = "happy" })
-- s70 M: MC freezes
add("s70 grape candy", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(15995.0, 10.0) }); local m = mcStop(t); head(m, -4, 0); arm(m, "R", 8, 4); arm(m, "L", 8, 4)
  return move(V(15994.9, 4.5, 9.9), V(15995.1, 4.45, 10.1), V(15996.2, 4.5, 12.6), V(15996.2, 4.5, 12.6), u, T), 56, 3
end, { MC = "sad" })
-- s71 F fb (of s39): every time she walked in
add("s71 fb she walks in", "classfb", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true }); mcSeat(rig("MC"), t)
  local h = rig("Hana"); walk(h, Vector2.new(16019.5, 13.2), Vector2.new(16010.5, 13.2), t, { speed = 3.4 })
  for i, nm in { "Ryo", "RyoA", "RyoB" } do local r = rig(nm); put(r, 15990.0 + i * 0.9, 10.6 + i * 1.3, 15989, 11); clip(r, "breathing_idle", t); head(r, 0, -40) end
  return move(V(16004.6, 4.7, 13.0), V(16005.0, 4.65, 13.05), V(16016.0, 4.3, 13.2), V(16011.0, 4.3, 13.2), u, T), 50, 9
end, { Hana = "happy" })
-- s72 M fb: Ryo's nod to Hana as he leaves, now clear
add("s72 fb the nod", "classfb", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true, ["4,6"] = true, ["3,6"] = true })
  local h = rig("Hana"); put(h, 16012.8, 13.2, 15990, 13); clip(h, "breathing_idle", t)
  local r = rig("Ryo"); local p = walk(r, Vector2.new(15999.0, 15.2), Vector2.new(16008.0, 15.2), t, { speed = 3.0 })  -- 2026-12-15: walks the whole shot (arrival snapped at 2450)
  head(r, -16 * math.sin(math.pi * clamp((u - 0.25) / 0.5)), 34)
  local at = V(p.X, 4.1, p.Y)
  return handheld(look(at + V(3.8, 0.6, -2.6), at), T, 0.8), 50, 4.6  -- 2026-12-15: medium, not a tight close-up (arm swings popped through the lens)
end, { Ryo = "neutral" })
-- s73 W fb: MC at his desk, Hana behind him; her smile drops, cold
add("s73 fb not scaring them", "classfb", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["1,1"] = true, ["1,2"] = true }); local m = rig("MC"); mcSeat(m, t)
  local h = rig("Hana"); put(h, 15990.6, 15.4, 15989, 11); clip(h, "breathing_idle", t); head(h, -10 * smooth(clamp(u / 0.6)), 0)
  return move(V(15985.3, 8.0, -15.4), V(15985.6, 7.6, -13.4), V(15989.6, 3.6, 13.4), V(15989.6, 3.5, 13.4), u, T), 72, 29
end, { MC = "sad", Hana = "happy" })
-- s74 C (peak 3): now: she uncaps the purple pen, smirks at MC
add("s74 just her turn", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15999.6, 8.8), Vector2.new(16000.4, 10.8) }); ryoOnDesk(t)
  local h = hanaFront(t); head(h, -2, 6); arm(h, "R", 118, -8); arm(h, "L", 40, 16)
  local pen = purplePen(h, "R"); local cap = pr("PenCap", function() return mk(P, "PenCap", V(0.1, 0.1, 0.24), CFrame.new(), Color3.fromRGB(90, 30, 150)) end)
  cap.CFrame = pen.CFrame * CFrame.new(0, 0, -0.45 - 0.5 * ease(clamp((u - 0.3) / 0.3)))
  return move(V(15998.3, 4.1, 10.6), V(15998.1, 4.12, 10.75), V(15995.7, 4.1, 13.4), V(15995.7, 4.1, 13.4), u, T), 62, 3.4
end, { Hana = "happy" })
-- s75 F: Hana plucks the letter from Ryo on the desk
add("s75 took the letter", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(15991.2, 12.0), Vector2.new(15995.4, 9.6) }); local r = ryoOnDesk(t); local k = ease(clamp(u / 0.5))
  local h = rig("Hana"); put(h, 15991.3, 12.0, 15989, 11.2); clip(h, "breathing_idle", t); arm(h, "R", 160 - 60 * k, -10); head(h, 26, 0)
  arm(r, "R", 70 - 30 * k, 10); local l = letterIn(u < 0.4 and r or h, "R")
  return move(V(15998.2, 6.2, 7.6), V(15997.4, 6.0, 8.2), V(15990.4, 6.2, 11.8), V(15990.4, 6.2, 11.8), u, T), 60, 8.2
end, { Hana = "happy", Ryo = "happy" })
-- s76 M over MC's shoulder: she leans in close
add("s76 leaned in close", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15993.2, 15.2) }); ryoOnDesk(t); mcStop(t)
  local h = hanaFront(t); bend(h, 14 * ease(clamp(u / 0.6))); letterIn(h, "L", "HanaLetter")
  return move(V(15997.6, 4.8, 10.6), V(15997.4, 4.75, 10.75), V(15994.5, 4.3, 12.6), V(15994.5, 4.3, 12.6), u, T), 46, 3.6
end, { Hana = "happy" })
-- s77 M: "You really thought I liked you?" she sneers
add("s77 she sneers", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", HP); ryoOnDesk(t)
  local h = hanaFront(t); bend(h, 12); head(h, 4, -8 + 4 * math.sin(t * 3)); letterIn(h, "L", "HanaLetter")
  return move(V(15997.0, 4.4, 10.4), V(15996.8, 4.35, 10.6), V(15994.8, 4.2, 12.6), V(15994.8, 4.2, 12.6), u, T), 60, 3
end, { Hana = "happy" })
-- s78 M over Hana's shoulder: MC's face
add("s78 the best joke", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15993.4, 10.4) }); ryoOnDesk(t); local m = mcStop(t); head(m, 8, 0)
  local h = hanaFront(t); bend(h, 12)
  return move(V(15993.4, 4.2, 10.4), V(15993.5, 4.18, 10.5), V(15996.6, 4.6, 12.6), V(15996.6, 4.6, 12.6), u, T), 50, 3.9
end, { MC = "sad" })
-- s79 W: the class roars; Ryo claps
add("s79 the class roars", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(15986.4, 2.0), Vector2.new(15986.8, 4.4), Vector2.new(15986.6, 6.8) }); local r = ryoOnDesk(t); local c = math.abs(math.sin(t * 8)); arm(r, "R", 80, -30 * c); arm(r, "L", 80, 30 * c); head(r, 12, 0)
  mcStop(t); hanaFront(t)
  return move(V(15985.6, 5.0, -7.0), V(15985.8, 4.9, -5.6), V(15991.0, 4.0, 11.6), V(15991.0, 4.0, 11.6), u, T), 72, 18
end)
-- s80 F: she wipes her hand on her skirt, disgusted
add("s80 wiped her hand", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { HP, Vector2.new(15993.2, 15.2), Vector2.new(16000.4, 14.8), Vector2.new(16000.4, 10.8), Vector2.new(15999.6, 12.8) }); ryoOnDesk(t)
  local h = hanaFront(t); local w = math.sin(t * 10); arm(h, "R", 12 + 8 * w, -6); head(h, -14, 0); bend(h, 6)
  return move(V(16003.0, 4.4, 14.0), V(16002.4, 4.3, 13.9), V(15995.1, 3.0, 12.6), V(15995.1, 3.0, 12.6), u, T), 64, 8
end, { Hana = "neutral" })
-- s81 I fb (of s54): her hand squeezing his, on the stairs at sunset
add("s81 fb the same hand", "stairsfb", function(t, u, d, T)
  local m, h = pair(t, -6, 6); arm(m, "R", 40, -26); arm(h, "L", 44, 30); head(h, -6, -14); head(m, -10, 10)
  local a = (limbCF(m, "Right Arm") * CFrame.new(0, -1.05, 0)).Position; local b = (limbCF(h, "Left Arm") * CFrame.new(0, -1.05, 0)).Position
  local c = (a + b) / 2
  return move(c + V(-3.4, 1.4, 0), c + V(-2.9, 1.25, 0.15), c + V(0, 0.9, 0), c + V(0, 0.9, 0), u, T), 46, 3.6  -- 2026-12-15: slow push-in (was 17 frozen frames)
end)
-- s82 M: MC stares at his hand
add("s82 held mine with", "classcold", function(t, u, d, T)
  door(1); crowdAround(t, "laugh", { Vector2.new(15994.9, 10.7) }); local m = mcStop(t); arm(m, "L", 108, 46); head(m, -16, 20)
  return move(V(15994.8, 3.6, 10.0), V(15994.9, 3.62, 10.1), V(15996.4, 3.9, 12.6), V(15996.4, 3.9, 12.6), u, T), 70, 3
end, { MC = "sad" })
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
