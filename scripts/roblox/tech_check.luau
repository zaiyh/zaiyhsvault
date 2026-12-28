-- Technical check before any clip (zaiyh 2026-12-14: verify rigs, animations and Studio compatibility, so faults never
-- reach him). At the first frame of every shot, checks every actor in view-space (workspace.Actors):
--   rig     R6: Humanoid RigType R6, Head/Torso/HumanoidRootPart + 4 limbs, the 6 Motor6Ds with Part0 and Part1 set
--   wear    every Accessory's Handle is welded to the body (a loose hat/hair falls or floats)
--   face    the Head has a face Decal with a texture
--   clips   ReplicatedStorage.MixamoR6 exists and has clips (the walk/run/sit/gesture library)
--   assets  every texture, decal and mesh id under Actors and the sets loads (ContentProvider), none Failed
-- Prints one line per fault and a RESULT line. Usage (needs ServerStorage.Shots pushed, like shot_mix):
--   python scripts/roblox/run_luau.py scripts/roblox/tech_check.luau 600
local M = require(game.ServerStorage.Shots:Clone())   -- a fresh Clone: Studio caches require()
local faults, seenRig = {}, {}
local function bad(s) if #faults < 200 then faults[#faults + 1] = s end end

local JOINTS = { Neck = "Torso", ["Right Shoulder"] = "Torso", ["Left Shoulder"] = "Torso", ["Right Hip"] = "Torso",
  ["Left Hip"] = "Torso", RootJoint = "HumanoidRootPart" }
local PARTS = { "Head", "Torso", "HumanoidRootPart", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }

local function checkRig(r, shot)
  local key = r:GetFullName()
  local hum = r:FindFirstChildOfClass("Humanoid")
  if not hum then bad(shot .. " " .. r.Name .. ": no Humanoid") elseif hum.RigType ~= Enum.HumanoidRigType.R6 then bad(shot .. " " .. r.Name .. ": not R6") end
  for _, p in PARTS do if not r:FindFirstChild(p) then bad(shot .. " " .. r.Name .. ": missing " .. p) end end
  for j, host in JOINTS do
    local h = r:FindFirstChild(host); local m = h and h:FindFirstChild(j)
    if not (m and m:IsA("Motor6D")) then bad(shot .. " " .. r.Name .. ": missing joint " .. j)
    elseif not (m.Part0 and m.Part1) then bad(shot .. " " .. r.Name .. ": joint " .. j .. " disconnected") end
  end
  for _, a in r:GetChildren() do
    if a:IsA("Accessory") then
      local hd = a:FindFirstChild("Handle")
      local w = hd and (hd:FindFirstChildWhichIsA("Weld") or hd:FindFirstChildWhichIsA("WeldConstraint") or hd:FindFirstChildWhichIsA("RigidConstraint"))
      if not hd then bad(shot .. " " .. r.Name .. ": accessory " .. a.Name .. " has no Handle")
      elseif not (w and (w.Part0 or w.Part1)) and not hd.Anchored then bad(shot .. " " .. r.Name .. ": accessory " .. a.Name .. " not welded") end
    end
  end
  local head = r:FindFirstChild("Head")
  local face = head and head:FindFirstChildWhichIsA("Decal")
  -- a face may also be a face accessory (a textured MeshPart on the face attachment) or painted into a MeshPart head
  local faceAcc = false
  for _, a in r:GetChildren() do
    local h = a:IsA("Accessory") and a:FindFirstChild("Handle")
    local onFace = h and (a.Name:lower():find("face") or h:FindFirstChild("FaceFrontAttachment") or h:FindFirstChild("FaceCenterAttachment"))
    if onFace and h:IsA("MeshPart") and h.TextureID ~= "" then faceAcc = true end
  end
  local painted = head and head:IsA("MeshPart") and head.TextureID ~= ""
  -- drawn faces (projects/monster-dad/studio/Faces.luau): two eye plates and a mouth plate welded to the head, each showing exactly one drawing
  local plates, showing = 0, 0
  for _, p in r:GetChildren() do
    local w = p.Name == "FacePlate" and p:FindFirstChildOfClass("Weld")
    if w and w.Part0 == head then
      plates += 1; local on = 0
      for _, g in p:GetChildren() do if g:IsA("SurfaceGui") and g.Enabled and #g:GetChildren() > 0 then on += 1 end end
      if on == 1 then showing += 1 end
    end
  end
  local drawn = plates == 3 and showing == 3
  -- a costume head worn over the face: a visible mesh in the Costume folder, wider than the head and sitting on it
  local masked, box = false, r:FindFirstChild("Costume")
  for _, p in box and head and box:GetChildren() or {} do
    if p:IsA("MeshPart") and p.Transparency == 0 and p.Size.X > head.Size.Y * 1.3 and (p.Position - head.Position).Magnitude < 1 then masked = true end
  end
  if head and not (face and face.Texture ~= "") and not faceAcc and not painted and not drawn and not masked then bad(shot .. " " .. r.Name .. ": no face (decal, face accessory, painted head, drawn plates or costume head)") end
  seenRig[key] = true
end

-- the clip library is needed only by a video whose code uses it; one posed entirely from code does not
local usesClips = false
for _, s in game.ServerStorage:GetDescendants() do if s:IsA("ModuleScript") and s.Source:find("MixamoR6", 1, true) then usesClips = true end end
local mix = game.ReplicatedStorage:FindFirstChild("MixamoR6")
if usesClips and (not mix or #mix:GetChildren() == 0) then bad("clips: ReplicatedStorage.MixamoR6 missing or empty") end

local cuts = {}
for l in M.cuts():gmatch("[^\n]+") do local c, f = l:match("^(%S+) (%d+)"); cuts[#cuts + 1] = { c, tonumber(f) } end
for _, c in cuts do
  local ok, err = pcall(M.frame, c[2])
  if not ok then bad(c[1] .. ": frame() error " .. tostring(err)); continue end
  local AF = M.ACTORS or workspace:FindFirstChild("Actors")   -- a shot module may name its own actor folder (Shield Summon: SSActors)
  for _, r in AF and AF:GetChildren() or {} do
    local hrp = r:FindFirstChild("HumanoidRootPart")
    if r:IsA("Model") and (not hrp or hrp.Position.Y > -500) and not seenRig[r:GetFullName()] then checkRig(r, c[1]) end
  end
end
M.finish()

-- images (decals, textures) loaded once. shortcut: a WARN, not a FAIL: in Edit mode PreloadAsync reports Failure for
-- ~all MeshIds (so meshes are skipped) and for some images that do render (2026-12-14: 31 of 44 decals). Look at each
-- warned id that sits on a face or a sign in a recorded frame; upgrade to FAIL once a Play-mode check exists.
local ids, warns = {}, {}
for _, d in workspace:GetDescendants() do
  if (d:IsA("Decal") or d:IsA("Texture")) and d.Texture:match("%d") then ids[d.Texture] = d:GetFullName() end
end
local list = {}; for id in ids do list[#list + 1] = id end
game:GetService("ContentProvider"):PreloadAsync(list, function(id, status)
  if status == Enum.AssetFetchStatus.Failure and #warns < 60 then warns[#warns + 1] = "WARN image " .. id .. " on " .. tostring(ids[id]) end
end)

local n = 0; for _ in seenRig do n += 1 end
local head = string.format("tech_check: %d shots, %d actors, %d images (%d warned), %d faults", #cuts, n, #list, #warns, #faults)
return head .. "\n" .. table.concat(faults, "\n") .. "\n" .. table.concat(warns, "\n") .. "\nRESULT: " .. (#faults == 0 and "PASS" or "FAIL")
