-- Copy of the place's ServerStorage.SetRigs ModuleScript (Sky Drill, 2026-12-11). Paste back into Studio to restore.
-- Sky Drill set rigs: every moving thing as a pure function of time (lab/roblox-studio-know-how.md "frame by frame").
-- Each call poses from the model's BasePivot attribute (stamped on first use), so any frame renders alone.
local KSP = game:GetService("KeyframeSequenceProvider")
local M = {}

local function base(m)
  local b = m:GetAttribute("BasePivot")
  if not b then b = m:GetPivot(); m:SetAttribute("BasePivot", b) end
  return b
end
M.base = base
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end

-- animation tracks, cached per humanoid
local animIds, tracks = {}, setmetatable({}, {__mode = "k"})
local function track(hum, name)
  tracks[hum] = tracks[hum] or {}
  local t = tracks[hum][name]
  if t then return t end
  if not animIds[name] then
    local ks = game.ReplicatedStorage.MixamoR6[name]
    local a = Instance.new("Animation"); a.AnimationId = KSP:RegisterKeyframeSequence(ks); animIds[name] = a
  end
  local animator = hum:FindFirstChildOfClass("Animator") or Instance.new("Animator", hum)
  t = animator:LoadAnimation(animIds[name]); t.Looped = true
  tracks[hum][name] = t
  return t
end
-- pose a rig with one looping clip at time t (seconds), all other tracks stopped
function M.clip(rig, name, t)
  local hum = rig:FindFirstChildOfClass("Humanoid")
  local want = track(hum, name)
  -- stop every other track on the animator, including ones loaded by an earlier copy of this module (they blend in otherwise)
  local an = hum:FindFirstChildOfClass("Animator")
  for _, tr in an:GetPlayingAnimationTracks() do if tr ~= want then tr:Stop(0) end end
  if not want.IsPlaying then want:Play(0); want:AdjustSpeed(0) end
  want.TimePosition = t % want.Length
  hum:FindFirstChildOfClass("Animator"):StepAnimations(0)
end

-- robot citizens: role decides the clip; walkers also move forward at 3.6 studs/s
local ROLE = { Walker = "walk_in_place", Shopper = "looking_around", Keeper = "talking_general", Guard = "breathing_idle",
  Talker = "talking_question_two_hands", Neighbor = "telling_a_secret" }
function M.robots(folder, t)
  for _, r in folder:GetChildren() do
    local role = r.Name:match("^Robot_(%a+)_") or "Guard"
    local ph = hash(r.Name) * 7
    local b = base(r)
    if role == "Walker" then
      -- zaiyh: walkers marched straight on forever (200+ studs by the late shots) through rocks and houses. Now each
      -- walks back and forth over the clear ground in front of and behind its spot (rays at chest and knee height,
      -- measured once and kept as the WalkSpan attribute), turning round at the ends.
      local span = r:GetAttribute("WalkSpan")
      if not span then
        -- a robot-sized box stepped out a stud at a time (rays slipped past a tower's trim)
        local p = OverlapParams.new(); p.FilterType = Enum.RaycastFilterType.Exclude
        p.FilterDescendantsInstances = { folder, workspace:FindFirstChild("Actors"), workspace:FindFirstChild("ShotProps"), workspace.CurrentCamera }
        local function free(dir)
          for k = 0, 24 do
            local c = CFrame.lookAt(b.Position + dir * k, b.Position + dir * (k + 1)) * CFrame.new(0, 0.3, 0)
            if #workspace:GetPartBoundsInBox(c, Vector3.new(2.4, 3.4, 1.6), p) > 0 then return math.max(0, k - 1.5) end
          end
          return 24
        end
        span = Vector2.new(-free(-b.LookVector), free(b.LookVector)); r:SetAttribute("WalkSpan", span)
      end
      local L = span.Y - span.X
      if L > 2 then
        local d = (3.6 * t + ph * 10) % (2 * L); local fwd = d < L
        local s = fwd and span.X + d or span.Y - (d - L)
        local at = b.Position + b.LookVector * s
        r:PivotTo(CFrame.lookAt(at, at + (fwd and b.LookVector or -b.LookVector)))
      else
        r:PivotTo(b); role = "Guard"   -- boxed in: stands instead of walking into something
      end
    end
    M.clip(r, ROLE[role] or "breathing_idle", t + ph)
  end
end

-- the buried robot head: s = {eyes 0..1, rise studs, shake studs, t}
local EYE_OFF, EYE_ON = Color3.fromRGB(40, 44, 52), Color3.fromRGB(255, 235, 120)
function M.metalFace(m, s)
  local b = base(m)
  local t = s.t or 0
  local sh = s.shake or 0
  local off = Vector3.new(math.noise(t * 9, 1) * sh, math.noise(t * 9, 2) * sh * 0.5, math.noise(t * 9, 3) * sh)
  m:PivotTo(b + Vector3.new(0, s.rise or 0, 0) + off)
  local e = math.clamp(s.eyes or 0, 0, 1)
  local flick = e > 0 and e < 1 and (math.noise(t * 25, 7) > 0.15 and 1 or 0.25) or 1   -- flicker while waking
  local g = m.eyeglow
  g.Material = e > 0.05 and Enum.Material.Neon or Enum.Material.SmoothPlastic
  g.Color = EYE_OFF:Lerp(EYE_ON, e * flick)
  local L = g:FindFirstChild("EyeLight"); if L then L.Enabled = e > 0.05; L.Brightness = 4 * e * flick end
end

-- airships drift along their heading and bob; speed studs/s
function M.airships(folder, t, speed)
  for _, a in folder:GetChildren() do
    local b = base(a); local ph = hash(a.Name) * 6.28
    a:PivotTo(b + b.RightVector * (speed or 6) * t + Vector3.new(0, 1.5 * math.sin(t * 0.6 + ph), 0))
  end
end

-- ending: s = {reveal 0..1 (0 = hidden above the clouds), fold 0..1 (clouds part), t}
function M.ending(set, s)
  local t = s.t or 0
  local sw = set:FindFirstChild("SkyWatcher")
  local centre = sw and base(sw).Position or Vector3.zero
  for _, c in set:GetChildren() do
    if c.Name == "Cloud" then
      local b = base(c)
      local away = Vector3.new(b.X - centre.X, 0, b.Z - centre.Z)
      away = away.Magnitude > 1 and away.Unit or Vector3.new(1, 0, 0)
      -- clouds drift the WRONG way (against the wind, -X) and fold open around the watcher
      c:PivotTo(b + Vector3.new(-4 * t, 0, 0) + away * 260 * (s.fold or 0) ^ 1.5)
    end
  end
  if sw then
    local b = base(sw)
    sw:PivotTo(b + Vector3.new(0, 320 * (1 - (s.reveal or 1)), 0) + Vector3.new(0, 3 * math.sin(t * 0.8), 0))
    -- spiral eyes (zaiyh: like the king's, but all white, spinning): each eye model sits at its Rel offset from the
    -- watcher's pivot, turned about its own axis by time, so any frame poses alone
    local se = sw:FindFirstChild("SpiralEyes")
    if se then for _, e in se:GetChildren() do
      local rel = e:GetAttribute("Rel"); if rel then e:PivotTo(sw:GetPivot() * rel * CFrame.Angles(0, 0, 25 * t)) end   -- like a drill (zaiyh): 4 turns a second, turned so the lines flow inward (r = a*theta: +angle pulls them toward the centre)
    end end
    local rim = sw:FindFirstChild("rim")
    if rim then rim.Color = Color3.new(1, 1, 1):Lerp(Color3.fromRGB(170, 225, 255), 0.5 + 0.5 * math.sin(t * 2)) end
  end
end

-- put everything back to its BasePivot (run after recording)
function M.reset(root)
  for _, d in root:GetDescendants() do
    local b = d:GetAttribute("BasePivot"); if b then d:PivotTo(b) end
  end
end
return M
