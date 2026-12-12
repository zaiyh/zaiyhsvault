-- QA auto-checks, sampled in Studio on every recorded frame (lab/MASTER-PROMPT.md "NO-HICCUP SYSTEM" a and c).
-- studio_vrec.py pushes this as ServerStorage.QA and calls QA.loaded() then QA.sample(i) right after each pose.
-- It only MEASURES; scripts/roblox/qa_check.py judges the samples across frames (walkers move, mouths change, spins).
-- Hints from Shots.lua, as attributes on a rig or prop (cleared by QA.reset() at the start of each frame):
--   QA_Walk = true   the rig is walking this frame (must change position and leg pose)
--   QA_Talk = true   the rig is speaking this frame (its face texture must change over the line)
--   QA_Air = true    off the ground on purpose (jump, lying, sitting, carried): skips the feet check
--   QA_Spin = true   (on a Model or part) it must visibly turn: its orientation is sampled
local CP = game:GetService("ContentProvider")
local M = {}
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude

local function r2(v) return math.floor(v * 100 + 0.5) / 100 end

-- c: wait (up to 6 s) until every image, mesh and decal asked for has loaded; returns the seconds waited
function M.loaded()
  local t = os.clock()
  while CP.RequestQueueSize > 0 and os.clock() - t < 6 do task.wait() end
  return r2(os.clock() - t), CP.RequestQueueSize
end

local HINTS = { "QA_Walk", "QA_Talk", "QA_Air", "QA_Spin" }
function M.reset(roots)
  for _, root in roots do
    for _, m in root:GetChildren() do for _, h in HINTS do if m:GetAttribute(h) ~= nil then m:SetAttribute(h, nil) end end end
  end
end

local function onScreen(cam, p)
  local v, inView = cam:WorldToViewportPoint(p)
  return inView and v.Z > 0
end

-- gap under one leg: + floating, - sunk into the ground (studs). Rays skip actors and hand props.
local function legGap(leg, skip)
  local bottom = leg.CFrame * Vector3.new(0, -leg.Size.Y / 2, 0)
  rp.FilterDescendantsInstances = skip
  local hit = workspace:Raycast(bottom + Vector3.new(0, 1.2, 0), Vector3.new(0, -30, 0), rp)
  if not hit then return 99 end
  return bottom.Y - hit.Position.Y
end

-- worst accessory seat error: the handle's attachment vs the body attachment of the same name (studs)
local function seatErr(r)
  local worst, who = 0, nil
  for _, acc in r:GetChildren() do
    if not acc:IsA("Accessory") then continue end
    local h = acc:FindFirstChild("Handle"); if not h then continue end
    local ha = h:FindFirstChildOfClass("Attachment")
    if not ha then continue end           -- legacy hats (no attachment) are left to the reviewer's side lineup
    local ba
    for _, p in r:GetChildren() do                -- body parts only (a recursive search finds the handle's own)
      if p:IsA("BasePart") then ba = p:FindFirstChild(ha.Name); if ba then break end end
    end
    if not (ba and ba:IsA("Attachment")) then continue end
    local e = (ha.WorldPosition - ba.WorldPosition).Magnitude
    if e > worst then worst, who = e, acc.Name end
  end
  return r2(worst), who
end

local function face(r)
  local h = r:FindFirstChild("Head"); if not h then return "" end
  local d = h:FindFirstChildOfClass("Decal")
  if d then return d.Texture:match("%d+") or d.Texture end
  for _, acc in r:GetChildren() do         -- faces painted into a head accessory (Sky Drill's King)
    local m = acc:IsA("Accessory") and acc:FindFirstChild("Handle") and acc.Handle:FindFirstChildOfClass("SpecialMesh")
    if m and m:GetAttribute("FaceTex") then return m.TextureId:match("%d+") or "" end
  end
  return ""
end

-- one frame: every rig that is on screen, every spinning thing
function M.sample(i, actors, props)
  local cam = workspace.CurrentCamera
  local out = { i = i, rigs = {}, spin = {} }
  local skip = { actors, props }
  for _, r in actors:GetChildren() do
    local head, root = r:FindFirstChild("Head"), r:FindFirstChild("HumanoidRootPart")
    if not (head and root) or root.Position.Y < -500 then continue end      -- parked off set
    if not onScreen(cam, head.Position) and not onScreen(cam, root.Position) then continue end
    local s = { n = r.Name, p = { r2(root.Position.X), r2(root.Position.Y), r2(root.Position.Z) } }
    local rl, ll = r:FindFirstChild("Right Leg"), r:FindFirstChild("Left Leg")
    -- feet are only judged when the camera can see them (hidden kids behind Big Bro failed in the first test)
    local function seen(leg)
      local p = leg.CFrame * Vector3.new(0, -leg.Size.Y / 2 + 0.1, 0)
      if not onScreen(cam, p) then return false end
      local vp = RaycastParams.new(); vp.FilterType = Enum.RaycastFilterType.Exclude; vp.FilterDescendantsInstances = { r }
      local hit = workspace:Raycast(cam.CFrame.Position, (p - cam.CFrame.Position) * 0.98, vp)
      return not hit or (hit.Instance:IsA("BasePart") and hit.Instance.Transparency > 0.6)
    end
    if rl and ll and not r:GetAttribute("QA_Air") and (seen(rl) or seen(ll)) then
      local g1, g2 = legGap(rl, skip), legGap(ll, skip)
      s.feet = r2(math.min(g1, g2))               -- the lower foot: + floating, - sunk
    end
    s.seat, s.seatWho = seatErr(r)
    s.face = face(r)
    if rl and r:FindFirstChild("Torso") then                                  -- leg swing angle, for "walkers step"
      local rel = r.Torso.CFrame:ToObjectSpace(rl.CFrame)
      local x = rel:ToEulerAnglesXYZ(); s.leg = r2(math.deg(x))
    end
    -- head size on screen (pixels of viewport height): the reviewer only judges faces that are big enough to read
    local a = cam:WorldToViewportPoint(head.Position + Vector3.new(0, head.Size.Y / 2, 0))
    local b = cam:WorldToViewportPoint(head.Position - Vector3.new(0, head.Size.Y / 2, 0))
    s.hpx = math.floor((Vector2.new(a.X, a.Y) - Vector2.new(b.X, b.Y)).Magnitude)
    s.walk = r:GetAttribute("QA_Walk") and 1 or nil
    s.talk = r:GetAttribute("QA_Talk") and 1 or nil
    out.rigs[#out.rigs + 1] = s
  end
  for _, root in { props, workspace } do
    for _, m in root:GetChildren() do
      if m:GetAttribute("QA_Spin") then
        local cf = m:IsA("Model") and m:GetPivot() or m.CFrame
        local x, y, z = cf:ToEulerAnglesXYZ()
        out.spin[#out.spin + 1] = { n = m.Name, a = { r2(x), r2(y), r2(z) } }
      end
    end
  end
  return out
end

-- b: version stamp. The same hash as qa_check.module_hash() in Python, over the module's Source bytes.
function M.hash(src)
  local h = 0
  for k = 1, #src do h = (h * 31 + string.byte(src, k)) % 1000003 end
  return h
end

return M
