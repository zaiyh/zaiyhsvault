-- The school steps where every class photo is taken (x 400), and one year's class on them. YEAR 0 = this year, 1..5 = the hall's.
local OXP = 400
local set = workspace:FindFirstChild("PHOTO_STEPS")
if not set then OX = OXP; set = G("PHOTO_STEPS", workspace)
  B(set, "Bench", 0, 5.4, 0, 15, 1.1, 0.62, WOOD, M.Wood)
  for k = 0, 3 do B(set, "Step", 0, 6 + k * 2.2, -0.4, 26, 2.2, 0.4 + (k + 1) * 0.95 - 0.95, C(196, 180, 150)); B(set, "Step nose", 0, 4.95 + k * 2.2, k * 0.95 - 0.12, 26, 0.16, 0.14, C(160, 140, 112)) end
  B(set, "Ground", 0, -4, -0.5, 60, 18, 0.5, C(206, 178, 130)); B(set, "Wall", 0, 16.5, 0, 60, 1, 22, C(178, 98, 70))
  for r = 0, 30 do for c = -10, 10 do if (r * 7 + c * 5) % 3 == 0 then B(set, "Brick", c * 2 + (r % 2), 15.97, r * 0.6 + 0.1, 1.86, 0.1, 0.5, C(178, 98, 70):Lerp(C(120, 62, 50), ((r + c) % 4) * 0.16)) end end end
  B(set, "Door", 0, 15.9, 2.85, 7, 0.3, 9, C(62, 110, 104)); for _, x in { -3.7, 3.7 } do B(set, "Pillar", x, 15.6, 2.85, 0.8, 0.8, 9, C(240, 226, 196)) end
  for _, x in { -11, 11 } do B(set, "Window", x, 15.9, 4, 5, 0.2, 6, C(150, 190, 204)); B(set, "Window bar", x, 15.75, 4, 0.2, 0.2, 6, C(240, 226, 196)); B(set, "Window bar", x, 15.75, 6.9, 5, 0.2, 0.2, C(240, 226, 196)); B(set, "Ledge", x, 15.6, 3.7, 5.8, 0.8, 0.3, C(240, 226, 196)) end
end
local old = set:FindFirstChild("People"); if old then old:Destroy() end
local ppl = Instance.new("Model"); ppl.Name = "People"; ppl.Parent = set
local r = Random.new(100 + YEAR); local order = {}; for i = 1, 19 do order[i] = i end; if YEAR > 0 then r:Shuffle(order) end
local TINT = { [0] = C(255, 255, 255), C(255, 255, 255), C(236, 214, 190), C(190, 214, 196), C(214, 200, 236), C(226, 196, 150) }
local n = 0
local function kid(row, col, seat) n += 1; local i = order[(n - 1) % 19 + 1]; local who = YEAR == 0 and n == 11 and "Junie" or "K" .. i
  local m = put(ppl, who, "p" .. n, OXP, (col - 2) * 2.75 + (row % 2) * 0.5 + r:NextNumber(-0.12, 0.12), 5.4 + row * 2.2, seat and 0.62 or row * 0.95, 180 + r:NextInteger(-7, 7), { RA = { seat and 34 or 4, 3 }, LA = { seat and 34 or 4, 3 }, HU = r:NextInteger(-3, 4), HT = r:NextInteger(-8, 8) }, seat)
  if YEAR > 0 then local sh = m:FindFirstChildOfClass("Shirt"); sh.Color3 = TINT[YEAR]; local donor = CAST["K" .. order[(n + YEAR * 3) % 19 + 1]]   -- other hair on the same heads: other children
    m.Hair:Destroy(); local h = donor.Hair:Clone(); h.Handle.CFrame = m.Head.CFrame * donor.Head.CFrame:ToObjectSpace(donor.Hair.Handle.CFrame); h.Parent = m end end
for row = 0, 3 do for c = 0, 4 do kid(row, c, row == 0) end end
-- the same boy, the same place, the same pose, every year: the end of the back row at the picture's left (he and the class face us)
put(ppl, "Boy", "RedBoy", OXP, -2 * 2.75 - 2.3, 12, 2.85, 180, { RA = { 0, 0 }, LA = { 0, 0 }, HU = -26 })
return "year " .. YEAR .. ": " .. #ppl:GetChildren() .. " children on the steps"
