-- Never Sit By The Window: V1 = shots s1-s12 (projects/back-row/shots.md), cut on the word starts of words.json.
-- Classroom 2-A (library/sets/classroom/build.luau): MC's desk = workspace.SetClass.Desks.MC (15989, z 11, top y 3.45),
-- chair seat z 12.75; window wall x ~15983; back door at x 16016.5, z 13 (Slide model, slides along +Z); platform
-- top y 0.6 at z -16.75. Faces: the "face" column of shots.md (zaiyh 2026-12-14: faces must act).
local CUTS = { 0, 1.12, 2.15, 3.04, 4.22, 4.75, 6.92, 8.30, 9.92, 11.04, 11.96 }
local n = 0
local function add(name, set, fn, emo) n += 1; shot(CUTS[n], CUTS[n + 1] - CUTS[n], name, set, fn, emo) end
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
  return move(V(15947.6, -10.4, -6.4), V(15950.4, -10.0, -4.2), V(15978, 1.6, 9), V(15978, 2.8, 9), u, T), 56, 30
end)
-- s14 CLASS from the side: MC chin on hand by the window, petals past the glass, the class busy
add("s14 MC chin on hand", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["1,1"] = true, ["1,2"] = true })
  local r = rig("MC"); mcSeat(r, t, 8); arm(r, "R", 128, -28); head(r, -6, -24 + 4 * math.sin(t * 0.8))
  return move(V(15985.3, 8.0, -15.4), V(15985.4, 7.7, -13.8), V(15988.4, 3.4, 13), V(15988.4, 3.3, 13), u, T), 72, 29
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
  return move(V(15991.6, 3.9, 6.0), V(15991.2, 4.0, 7.4), V(15988.8, 3.7, 11.6), V(15988.8, 3.8, 11.8), u, T), 58, 5
end, { MC = "sad" })
-- s16 Hana at the front door, smiling, the sun behind her; pink tie on the wrist
add("s16 Hana at the door", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT); mcSeat(rig("MC"), t)
  local h = rig("Hana"); put(h, 16013.6, -12.2, 16000, -6); clip(h, "breathing_idle", t)
  local w = ease(clamp((u - 0.2) / 0.3)); arm(h, "R", 40 + 110 * w, 10 + 8 * math.sin(t * 9) * w); head(h, 4, 8)
  return move(V(16008.2, 4.7, -10.4), V(16009.6, 4.55, -11.2), V(16013.4, 4.6, -12.2), V(16013.4, 4.5, -12.2), u, T), 44, 5
end, { Hana = "happy" })
-- s17 the back corner: the three delinquents sprawled at their desks; Ryo cracks his knuckles, grins
add("s17 the bullies' corner", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true, ["6,5"] = true, ["5,5"] = true, ["6,4"] = true }); mcSeat(rig("MC"), t)
  local ry = rig("Ryo"); seatAt(ry, 6, 6, t, -6); bend(ry, -14)
  local c = math.sin(t * 10); arm(ry, "R", 84, -32 + 4 * c); arm(ry, "L", 84, -32 - 4 * c); head(ry, 6, -10)
  local a = rig("RyoA"); seatAt(a, 5, 6, t, 0); bend(a, -10); arm(a, "R", 170, 20); arm(a, "L", 150, -10)
  local b = rig("RyoB"); put(b, 16009.0, 9.6, 16011, 12.9); clip(b, "breathing_idle", t); laugh(b, t)
  return move(V(16025.4, 5.2, 14.4), V(16024.4, 5.0, 13.8), V(16009.5, 4.0, 12.2), V(16009.5, 4.0, 12.2), u, T), 74, 14.5
end, { Ryo = "happy", RyoA = "happy", RyoB = "happy" })
-- s19 his two friends high-five, laughing
add("s19 high-five", "class", function(t, u, d, T)
  door(1); classFull(t, { ["1,6"] = true, ["1,5"] = true, ["5,6"] = true, ["6,6"] = true })
  local a, b = rig("RyoA"), rig("RyoB")
  put(a, 16008.4, 15.6, 16012, 15.6); put(b, 16010.6, 15.6, 16006, 15.6); clip(a, "breathing_idle", t); clip(b, "breathing_idle", t)
  local k = math.sin(math.pi * clamp(u / 0.45)); local after = clamp((u - 0.45) / 0.55)
  arm(a, "R", 60 + 110 * k, 8); arm(b, "L", 60 + 110 * k, 8)
  if after > 0 then laugh(a, t); laugh(b, t + 0.3) end
  return move(V(16005.02, 4.74, 6.64), V(16006.47, 4.46, 8.09), V(16009.50, 4.60, 15.60), V(16009.50, 4.60, 15.60), u, T), 50, 8.7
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
  local ooze = pr("Ooze", function() return mk(P, "Ooze", V(1, 0.1, 1), CFrame.new(), Color3.fromRGB(240, 240, 232), Enum.Material.Glass) end)
  local k = ease(clamp(u / 0.8)); ooze.Size = V(0.95 + 0.5 * k, 0.08, 1.4 + 0.5 * k); ooze.CFrame = CFrame.new(15998.55, -11.18, 50.7); ooze.Transparency = 0.15
  return move(V(15997.3, -9.6, 48.9), V(15997.5, -9.9, 49.2), V(15998.55, -11.25, 50.7), V(15998.55, -11.3, 50.7), u, T), 42, 2.6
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
  local k = ease(clamp(u / 0.35)); arm(a, "R", 50 + 120 * k, 10); arm(a, "L", 50 + 120 * k, 10); arm(b, "R", 40 + 130 * k, 6); arm(b, "L", 40 + 130 * k, 6)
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
  return move(V(16012.2, 9.4, -17.0), V(16011.6, 9.0, -16.0), V(15990, 3.8, 11), V(15990, 3.6, 11.4), u, T), 74, 33
end, { MC = "sad" })
-- s25 Ryo grabs MC's collar at the back of the class and shoves (whip)
add("s25 Ryo shoves MC", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local m = rig("MC"); local k = ease(clamp((u - 0.45) / 0.3))
  put(m, 15992.8, 15.6 + 0.9 * k, 15992.8, 0); clip(m, "breathing_idle", t); bend(m, -14 * k); arm(m, "R", 30 + 30 * k, 20); arm(m, "L", 30 + 30 * k, 20); head(m, 10 * k, 0)
  local r = rig("Ryo"); put(r, 15992.8, 14.0 + 0.6 * k, 15992.8, 30); clip(r, "breathing_idle", t); arm(r, "R", 92, -6); arm(r, "L", 92, -6); bend(r, 3 * k)
  return move(V(15999.54, 5.41, 8.33), V(15997.65, 5.04, 10.21), V(15992.80, 4.60, 14.80), V(15992.80, 4.50, 15.60), u, T), 56, 7.5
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
  local cf = move(V(15993.9, 3.7, 13.9), V(15993.8, 3.6, 14.3), V(15993, 3.0, 17.2), V(15993, 2.95, 17.2), u, T)
  return shake(cf, T, 4 * math.exp(-u * 5)), 50, 3.3
end)
-- s28 insert: the bent door swings open, a book falls out
add("s28 the door swings", "class", function(t, u, d, T)
  door(1); bentDoor(1, 50 * ease(clamp(u / 0.6)))
  local bk = pr("FallBook", function() return mk(P, "FallBook", V(0.9, 1.2, 0.2), CFrame.new(), Color3.fromRGB(170, 60, 60)) end)
  local f = clamp((u - 0.35) / 0.5); bk.CFrame = CFrame.new(15993.1, 3.1 - 2.6 * f * f, 16.9 - 0.6 * f) * CFrame.Angles(rad(-80 * f), 0.3, 0)
  return move(V(15994.8, 3.4, 14.4), V(15994.5, 3.0, 14.8), V(15993.1, 2.8, 17.0), V(15993.1, 2.2, 17.0), u, T), 50, 3
end)
-- s29 the teacher at his podium, chalk in hand, watching; MC against the lockers at the back
add("s29 the teacher watches", "class", function(t, u, d, T)
  door(1); frontDoor(1); classFull(t, NOFRONT); local m = MCback(t); head(m, -14, 0)
  local tc = rig("Teacher"); put(tc, 16000, -15.2, 15993, 16, { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60, 10)
  return move(V(16025.4, 5.4, -12.0), V(16024.4, 5.2, -12.6), V(16000, 4.6, -16.2), V(16000, 4.6, -16.2), u, T), 56, 24
end, { Teacher = "neutral", MC = "sad" })
-- s30 his eyes on MC, no expression
add("s30 he looked at me", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local tc = rig("Teacher"); put(tc, 16000, -15.2, 15993, 16, { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60, 10)
  return move(V(15998.6, 5.6, -8.6), V(15998.9, 5.4, -9.4), V(16000, 5.2, -15.2), V(16000, 5.1, -15.2), u, T), 40, 6.4
end, { Teacher = "neutral" })
-- s31 then he turns to the board (seen from the side: the teacher's shirt texture has text printed on its back)
add("s31 turns to the board", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
  local tc = rig("Teacher"); local k = ease(clamp(u / 0.7))
  put(tc, 16000, -15.2 - 0.6 * k, 16000 + 7 * (1 - k), -13.6 + 30 * math.cos(math.pi * k), { y = 0.6 }); clip(tc, "breathing_idle", t); arm(tc, "R", 60 + 20 * k, 10)
  return move(V(16008.8, 4.8, -9.0), V(16008.0, 4.6, -9.8), V(16000, 4.4, -14.2), V(16000, 4.4, -14.6), u, T), 50, 9.4
end, { Teacher = "neutral" })
-- s32 "Page forty, everyone.": he writes P.40 on the board
add("s32 P.40 on the board", "class", function(t, u, d, T)
  door(1); classFull(t, NOFRONT)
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
  return move(V(16005.6, 5.4, -14.8), V(16005.0, 5.3, -15.4), V(16002.6, 5.8, -18.2), V(16002.6, 5.8, -18.4), u, T), 52, 4.6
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
  return move(V(15991.2, 4.8, 4.9), V(15991.2, 4.65, 5.9), V(15991.2, 4.3, 13.0), V(15991.2, 4.3, 13.0), u, T), 58, 7.4
end, { Hana = "happy", MC = "worried" })
