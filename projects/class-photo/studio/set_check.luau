-- Dressed sets: closed on every side (rays from head height across the floor) and the plan's counts.
local CS, HS = workspace.SET_CLASSROOM, workspace.SET_HALLWAY; local out = {}
local act = workspace:FindFirstChild("Actors"); local ex = { act }
local function rays(name, set, x0, x1, y0, y1)
  local pr = RaycastParams.new(); pr.FilterType = Enum.RaycastFilterType.Exclude; pr.FilterDescendantsInstances = ex; local sky, n, names = 0, 0, {}
  for x = x0, x1, 4 do for y = y0, y1, 4 do for a = 0, 330, 30 do for p = -60, 75, 15 do
    local d = CFrame.Angles(0, math.rad(a), 0) * CFrame.Angles(math.rad(p), 0, 0); local h = workspace:Raycast(Vector3.new(x, 3, -y), d.LookVector * 400, pr); n += 1; if not h then sky += 1; local k = "from " .. x .. "," .. y .. " yaw " .. a .. " pitch " .. p; if #names < 6 then table.insert(names, k) end end end end end end
  table.insert(out, name .. ": " .. n .. " rays, " .. sky .. " reach open sky " .. table.concat(names, " / ")) end
rays("classroom", CS, 0, 28, -20, 16); rays("hallway", HS, 196, 204, -8, 40)
for _, q in { { "up", 0, 1, 0 }, { "down", 0, -1, 0 }, { "west", -1, 0, 0 }, { "east", 1, 0, 0 }, { "north", 0, 0, -1 }, { "south", 0, 0, 1 } } do local v = Vector3.new(q[2], q[3], q[4]) * 200; local t = q[1]; for _, o in { Vector3.new(11, 5.5, 0), Vector3.new(200, 5.5, -20) } do local pr = RaycastParams.new(); pr.FilterDescendantsInstances = ex; local h = workspace:Raycast(o, v, pr); t ..= " | " .. (h and h.Instance.Name .. " " .. math.floor(h.Distance * 10) / 10 or "NOTHING") end; table.insert(out, t) end
local function count(set, pat) local n = 0; for _, d in set:GetDescendants() do if d.Name:match(pat) then n += 1 end end return n end
table.insert(out, "desks " .. count(CS, "^r%dc%d$") .. " coats " .. count(CS, "^Coat %d+$") .. " class photo " .. count(CS, "^class photo$") .. " hall photos " .. count(HS, "^hall photo %d$"))
local red = {}; for _, s in { CS, HS } do for _, d in s:GetDescendants() do if d:IsA("BasePart") and d.Transparency < 0.9 then local h, sa, v = d.Color:ToHSV(); if (h < 0.025 or h > 0.96) and sa > 0.6 and v > 0.5 then red[d.Name] = true end end end end; local r = {}; for k in red do table.insert(r, k) end; table.insert(out, "red parts in the sets: " .. (#r == 0 and "none" or table.concat(r, ", ")))
return table.concat(out, "\n")
