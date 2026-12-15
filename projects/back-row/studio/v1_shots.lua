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
