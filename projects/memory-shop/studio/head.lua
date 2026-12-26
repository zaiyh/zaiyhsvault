-- Memory Shop helpers: rigs, faces and solve, from projects/streetlight/studio/SLGateStills.lua (approved in Streetlight).
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.MSMoods:Clone())
local CAST = SS.MS_Cast
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = game:GetService("HttpService"):JSONDecode(SS.EDFaces.Value)   -- assets/roblox/talkfaces/eyesdown/ids.json
local FACEACC = { Eli = "Accessory (seriousboyfaceAccessory)", Nate = "Cute Freckle Face", Kemp = "Accessory (Meshes/kawaiAccessory)",
  Mom = "Anime Face Girl", LunchLady = "Anime Face", Mia = "Accessory (Blue Girl)" }
-- The boy wears Eli's head, so he gets all of Eli's One More Second faces (assets/roblox/talkfaces/oms/ids.json; zaiyh 2026-12-23:
-- "the facial expressions need to match the scene"). The Eyes Down Eli_shocked2 / worried2 keep his half-shut eyes: not used here.
for k, v in { Eli_alarm = "rbxassetid://104596868863313", Eli_awe = "rbxassetid://89053471034783", Eli_dread = "rbxassetid://119723474246698", Eli_flat = "rbxassetid://83424363856257", Eli_glad = "rbxassetid://75717031679551", Eli_glad_talk = "rbxassetid://108477691187943", Eli_grin = "rbxassetid://83250187734045", Eli_hurt = "rbxassetid://108080458349038", Eli_numb = "rbxassetid://139934072477724", Eli_smile = "rbxassetid://80271333612496", Eli_strain = "rbxassetid://88611801884295", Eli_tear = "rbxassetid://104388810945623", Eli_worry = "rbxassetid://112235815289977", Eli_worry_talk = "rbxassetid://108895555088186" } do FACES[k] = v end

-- Mr. Pike is the One More Second teacher re-dressed; that face had no emotion set. Drawn from his own face texture
-- by projects/streetlight/studio/pike_faces.py (ids: assets/roblox/talkfaces/streetlight/ids.json). Pike_ alone = his own stern face.
for k, v in { Pike_ = "rbxassetid://106061474953489", Pike_tired = "rbxassetid://91811929147185", Pike_tired_talk = "rbxassetid://70902907199637", Pike_relief = "rbxassetid://79374194689881", Pike_relief_shut = "rbxassetid://138867928103488", Pike_relief_talk = "rbxassetid://122973827571644" } do FACES[k] = v end

---------------------------------------------------------------- rigs
local A = workspace:FindFirstChild("MSActors") or Instance.new("Folder"); A.Name = "MSActors"; A.Parent = workspace
local used = {}
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function rest(m) local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c end
local function resetJoints(r) for _, m in r:GetDescendants() do if m:IsA("Motor6D") and m:GetAttribute("RestC0") then m.C0 = m:GetAttribute("RestC0") end end end
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
local function ground(x, z, y0)
  rp.FilterDescendantsInstances = { A }
  local r = workspace:Raycast(V(x, y0, z), V(0, -40, 0), rp)
  return r and r.Position.Y or y0 - 10
end
local function actor(who, k)
  local key = k or who
  local r = A:FindFirstChild(key)
  if not r then r = CAST[who]:Clone(); r.Name = key; r.Parent = A end
  used[r] = true; resetJoints(r)
  return r
end
local function put(r, x, y0, z, tx, tz, opt)
  opt = opt or {}
  local s = r:GetScale()
  local g = opt.y or ground(x, z, y0)
  local p = V(x, g + 3 * s + (opt.dy or 0) * s, z)
  r:PivotTo(CFrame.lookAt(p, V(tx, p.Y, tz)))
  return p
end
local function clip(r, name, t) R.clip(r, name, (t or 0) + hash(r.Name) * 5) end
local function arm(r, side, up, out)
  local m = joint(r, side == "R" and "Right Shoulder" or "Left Shoulder"); local sg = side == "R" and 1 or -1
  m.C0 = rest(m) * CFrame.Angles(0, 0, rad(up) * sg) * CFrame.Angles(-rad(out or 0) * sg, 0, 0); m.Transform = CFrame.identity
end
local function bend(r, fwd, turn) local m = joint(r, "RootJoint"); m.C0 = rest(m) * CFrame.Angles(-rad(fwd or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function head(r, up, turn) local m = joint(r, "Neck"); m.C0 = rest(m) * CFrame.Angles(-rad(up or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function hips(r, a)
  for n, sg in { ["Right Hip"] = 1, ["Left Hip"] = -1 } do local m = joint(r, n); m.C0 = rest(m) * CFrame.Angles(0, 0, rad(a) * sg); m.Transform = CFrame.identity end
end
local function solve(r)
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  if not r:GetAttribute("AllAnchored") then
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
    r:SetAttribute("AllAnchored", true)
  end
  local js = {}
  for _, j in r:GetDescendants() do
    if (j:IsA("JointInstance") or j:IsA("WeldConstraint")) and j.Part0 and j.Part1 and j.Part0:IsDescendantOf(r) and j.Part1:IsDescendantOf(r) then js[#js + 1] = j end
  end
  local wo = {}
  for _, j in js do if j:IsA("WeldConstraint") then
    local o = j:GetAttribute("Off"); if not o then o = j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame); j:SetAttribute("Off", o) end
    wo[j] = o end end
  local done, changed = { [root] = true }, true
  while changed do
    changed = false
    for _, j in js do
      local a, b = j.Part0, j.Part1
      local off = j:IsA("WeldConstraint") and wo[j] or (j.C0 * (j:IsA("Motor6D") and j.Transform or CFrame.identity) * j.C1:Inverse())
      if done[a] and not done[b] then b.CFrame = a.CFrame * off; done[b] = true; changed = true
      elseif done[b] and not done[a] then a.CFrame = b.CFrame * off:Inverse(); done[a] = true; changed = true end
    end
  end
end
local PRE = {}   -- face textures to preload before the first frame (a fresh TextureID rendered blank in frame 0)
local function face(r, who, emo)
  local id = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")]; if not id then return end
  local a = r:FindFirstChild(FACEACC[who]); local h = a and a:FindFirstChild("Handle")
  if h and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end
end
-- Every face texture is held by a Decal in the place and loaded before the first frame. Preloading the id strings
-- alone left a face blank grey on the first frames that used it (2026-12-23: new emotion faces, s5-s7 stills).
local function preFaces()
  local CP = game:GetService("ContentProvider")
  local f = workspace:FindFirstChild("MSFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "MSFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V(1, 1, 1); f.Transparency = 1
  f.CFrame = CFrame.new(0, -950, 0)
  local list, bad = {}, {}
  for k, v in FACES do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace
  CP:PreloadAsync(list, function(id, st) if st ~= Enum.AssetFetchStatus.Success then bad[#bad + 1] = id .. " " .. st.Name end end)
  local t = os.clock(); while CP.RequestQueueSize > 0 and os.clock() - t < 8 do task.wait() end
  task.wait(1)
  workspace:SetAttribute("MSFaceBad", table.concat(bad, "; "))
  if #bad > 0 then warn("faces not loaded: " .. table.concat(bad, "; ")) end
end
-- seated at a desk: seat top y, facing (tx, tz); hips 90, a breathing upper body (the Mixamo sitting clips slump)
local function sit(r, x, seatY, z, tx, tz, t)
  put(r, x, seatY + 2, z, tx, tz, { y = seatY, dy = -1.5 }); clip(r, "breathing_idle", t or 0); hips(r, 90)
end


---------------------------------------------------------------- sets
local function Wp(x, z, y) return V(60000 - x, y or 0, z) end
FACEACC.Boy = FACEACC.Eli; FACEACC.Mum = FACEACC.Mom
local function bface(r, emo) local a = r:FindFirstChild(FACEACC.Eli); local id = FACES["Eli_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
FACEACC.Pike = "Accessory (Meshes/nladeAccessory)"
local function pface(r, emo) local a = r:FindFirstChild(FACEACC.Pike); local id = FACES["Pike_" .. (emo or "")]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
local function mface(r, emo) local a = r:FindFirstChild(FACEACC.Mom); local id = FACES["Mom_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
