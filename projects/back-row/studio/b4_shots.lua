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
