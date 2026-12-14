-- Look-gate stills (stage 3): 6 per set WITH the cast, one frame each (frames 0..5 = class).
-- Camera heights follow camera-height-proportions: chest-height lenses, a few low ones; vfov 38-50 like his wides.
local F = 1 / 30
local function ct(x, y, z) return V(16000 + x, y, z) end
-- 1. the full class from the back corner: sun beams across the desks, teacher on the platform
shot(0 * F, F, "G1", "class", function(t)
  classFull(t, { ["1,6"] = true }); seatAt(rig("MC"), 1, 6, t)
  put(rig("Teacher"), 16000, -13.2, 16000, 10, { y = 0.6 }); clip(rig("Teacher"), "breathing_idle", t)
  return still(ct(8.8, 4.4, 16.2), ct(-3, 3.6, -14), 46, 7)()
end)
-- 2. MC at his window desk, low 3/4 from the front, the sakura through the window behind him
shot(1 * F, F, "G2", "class", function(t)
  classFull(t, { ["1,6"] = true, ["1,5"] = true, ["2,4"] = true, ["2,5"] = true }); seatAt(rig("MC"), 1, 6, t)
  return still(ct(-8.8, 3.8, 5.9), ct(-11.2, 4.2, 13), 46)()
end)
-- 3. the teacher's view from the platform: rows of students, the back lockers and cork board
shot(2 * F, F, "G3", "class", function(t)
  classFull(t, { ["1,6"] = true }); seatAt(rig("MC"), 1, 6, t)
  return still(ct(3, 4.4, -15.6), ct(-3, 3.6, 10), 48, 7)()
end)
-- 4. along the window wall: the window column of desks back to MC, the yard and sakura outside
shot(3 * F, F, "G4", "class", function(t)
  classFull(t, { ["1,6"] = true }); seatAt(rig("MC"), 1, 6, t)
  return still(ct(-14.2, 4.3, -13.5), ct(-11, 4, 12), 44, 7)()
end)
-- 5. Hana at the front door, the class behind (her pink hair tie on the wrist)
shot(4 * F, F, "G5", "class", function(t)
  classFull(t, { ["1,6"] = true }); seatAt(rig("MC"), 1, 6, t)
  local h = rig("Hana"); put(h, 16013.6, -12.2, 16000, -6); clip(h, "breathing_idle", t)
  return still(ct(8.6, 4.6, -10.7), ct(13.4, 4.4, -12.2), 46, 5)()
end)
-- 6. the delinquents' corner by the back door, the cold after-twist light (classcold)
shot(5 * F, F, "G6", "classcold", function(t)
  classFull(t, { ["1,6"] = true, ["5,6"] = true, ["6,6"] = true, ["6,5"] = true, ["5,5"] = true, ["6,4"] = true }); seatAt(rig("MC"), 1, 6, t)
  seatAt(rig("Ryo"), 6, 6, t, -6); seatAt(rig("RyoA"), 5, 6, t, 6)
  local b = rig("RyoB"); put(b, 16013.2, 9, 16006, 12); clip(b, "breathing_idle", t)
  return still(ct(8.8, 4.2, 5.85), ct(11, 4, 12.5), 46, 6.5)()
end)
-- ===== GENKAN (frames 6..11): school floor y -12, getabako rows x 15996 / 16000.6 / 16005.2 / 16009.8, z 46..62;
-- MC's locker: row 2, aisle side (x 15999.67), z 54.0, y -7.07
local function gk(x, y, z) return V(x, y, z) end
local function genkanPeople(t)
  for k, p in { { 15988, 47 }, { 15990, 51 }, { 15992.5, 58 }, { 16012, 50 } } do
    local r = rig("X" .. k); put(r, p[1], p[2], p[1] - 6, p[2] + (k - 2.5) * 2); clip(r, "breathing_idle", t)
  end
end
shot(6 * F, F, "G7", "genkan", function(t)
  genkanPeople(t); local r = rig("MC"); put(r, 15998.2, 50, 15999.7, 50); clip(r, "breathing_idle", t)
  return still(gk(15986, -7.5, 64.5), gk(16004, -9, 47), 46, 12)()
end)
shot(7 * F, F, "G8", "genkan", function(t)
  local r = rig("Ryo"); put(r, 15998.6, 54.6, 15998.2, 64); clip(r, "breathing_idle", t)
  return still(gk(15998.3, -7.5, 62.5), gk(15998.6, -7.9, 54.6), 38, 8)()
end)
shot(8 * F, F, "G9", "genkan", function(t)
  local h = rig("Hana"); put(h, 15994.2, 53, 15984, 53); clip(h, "breathing_idle", t)
  return still(gk(15979, -7.6, 54.6), gk(15994.2, -8.0, 53.2), 40, 15.2)()
end)
shot(9 * F, F, "G10", "genkan", function(t)
  genkanPeople(t)
  return still(gk(15992.2, -10.2, 43.5), gk(15994.4, -9.4, 62), 46, 8)()
end)
shot(10 * F, F, "G11", "genkan", function(t)
  local r = rig("MC"); put(r, 15998.3, 53.6, 15998.5, 40); clip(r, "breathing_idle", t)   -- at his locker, turned to the aisle
  return still(gk(15998.4, -7.3, 48.4), gk(15998.3, -7.45, 53.6), 34, 5.2)()
end)
shot(11 * F, F, "G12", "genkan", function(t)
  genkanPeople(t)
  return still(gk(16012.5, -7.2, 43), gk(15990, -8.6, 49), 48, 12)()
end)
-- ===== STAIRS (frames 12..17): landing x 15984..15988 top y -6 at the window; flight 2 (z -37.5..-31.5) rises +X
-- from the landing to the 2F arrival; MC and Hana sit on its third step facing the window (-X)
local function sitStep(r, k, z, t)
  local s = r:GetScale(); local x = 15988 + 7 * (k + 0.5) / 9; local top = -6 + 6 * (k + 1) / 9
  put(r, x + 0.3, z, x - 10, z, { y = top, dy = -1.5 * s }); clip(r, "breathing_idle", t); r:SetAttribute("QA_Air", true)
  -- relaxed stair sit (zaiyh 2026-12-14: "fix the sitting animation to look normal"): legs down onto the lower step,
  -- not straight out at the lens; arms hang, slight lean
  hips(r, 50); bend(r, 6); arm(r, "R", 10, 0); arm(r, "L", 10, 0)
end
local function pair(t) sitStep(rig("MC"), 4, -33.4, t); sitStep(rig("Hana"), 4, -35.6, t) end
for i, c in { { "stairs", gk(15998.6, 3.4, -32.4), gk(15990, -2.5, -34.5), 50, 9 },        -- wide from the 2F arrival, window beyond
              { "stairs", gk(15983.8, -1.2, -31.9), gk(15991.5, -2.2, -34.5), 54, 8.2 },    -- wide two-shot from the landing corner
              { "stairs", gk(15986.4, -0.3, -37.1), gk(15991.6, -0.75, -35.6), 38, 5.4 },      -- Hana medium (waist up)
              { "stairsset", gk(15984.2, -4.6, -36.8), gk(15992, -1.8, -34.5), 54, 8.5 },   -- low from the landing, up the flight
              { "stairsset", gk(15984.0, -0.6, -37.3), gk(15991.5, -1.8, -34.2), 52, 8 },   -- landing far corner, wide
              { "stairsset", gk(15986.4, -0.2, -32.0), gk(15991.6, -0.65, -33.4), 38, 5.4 } } do -- MC medium (waist up)
  shot((11 + i) * F, F, "G" .. (12 + i), c[1], function(t) pair(t); return still(c[2], c[3], c[4], c[5])() end)
end
-- ===== YARD (frames 18..23): yard ground y -12, building front x 15983, sakura trunk (15975, 9)
local function yardKids(t)
  for k, p in { { 15940, -20 }, { 15944, -17 }, { 15925, 30 }, { 15950, 40 } } do
    local r = rig("X" .. (k + 4)); put(r, p[1], p[2], p[1] + 3, p[2] + 6); clip(r, "breathing_idle", t)
  end
end
shot(18 * F, F, "G19", "yard", function(t)
  return still(gk(15960, -10.5, 2), gk(15978, 3, 10), 50)()
end)
shot(19 * F, F, "G20", "yard", function(t)
  yardKids(t); return still(gk(15900, -8, 10), gk(15983, 4, 0), 46)()
end)
shot(20 * F, F, "G21", "yard", function(t)
  yardKids(t); return still(gk(15950, -8.5, -46), gk(15983, -2, -20), 46)()
end)
shot(21 * F, F, "G22", "yard", function(t)
  yardKids(t); return still(gk(15940, -8.5, -30), gk(15975, -6, 0), 46)()
end)
shot(22 * F, F, "G23", "yarddusk", function(t)
  local r = rig("MC"); put(r, 15968.5, 4, 15983, 9); clip(r, "breathing_idle", t); head(r, 24)
  return still(gk(15977.5, -8.4, 7.5), gk(15968.5, -7.4, 4), 44, 9)()
end)
shot(23 * F, F, "G24", "yarddusk", function(t)
  return still(gk(15910, -8, -10), gk(15983, 2, 5), 46)()
end)
