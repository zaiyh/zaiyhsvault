---------------------------------------------------------------- the house scenes' shared helpers (scenes 5-8, s34-s59)
-- build_house.py puts this below the shot-file head (OMSGateStills head, OSCam, Act, gait) and above each scene body.
-- Set-local coordinates, origin 50000: +X east, +Z north. ENTRY x -10..10, z 0..16, front door in the south wall (x 0),
-- kitchen arch in the north wall (x -3..3), hall mouth in the west wall (z 4.3..10.7). HALL x -42..-10, z 4..11, photos
-- on the north wall. STORAGE ROOM behind the bedroom door at the hall's west end (frame R, the set's RoomFrame).
local FPS = 30
local O = V(50000, 0, 0)
local SET = workspace.SetHouseOMS
local P = workspace:FindFirstChild("ShotPropsH") or Instance.new("Folder"); P.Name = "ShotPropsH"; P.Parent = workspace
local SSH = game:GetService("ServerStorage")
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function seg(t, a, b) return clamp((t - a) / (b - a)) end
local function bump(t, c, w) return math.exp(-((t - c) / w) ^ 2) end
local function W(x, y, z) return O + V(x, y, z) end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}
local function after(f) AFTER[#AFTER + 1] = f end
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end
local function home(i) local c = i:GetAttribute("Home0"); if not c then c = i:IsA("Model") and i:GetPivot() or i.CFrame; i:SetAttribute("Home0", c) end; return c end
local function move(i, cf) if i:IsA("Model") then i:PivotTo(cf) else i.CFrame = cf end end
local function dirLerp(a, b, k)   -- turn from facing a to facing b the short way round
  local x, y = math.atan2(a.X, a.Z), math.atan2(b.X, b.Z)
  local w = x + ((y - x + math.pi) % (2 * math.pi) - math.pi) * k
  return V(math.sin(w), 0, math.cos(w))
end
local function path(pts, dist)   -- a point `dist` studs along a polyline of set-local Vector3s, and the direction there
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]; local l = (b - a).Magnitude
    if dist <= l or i == #pts - 1 then return a + (b - a).Unit * math.min(dist, l), (b - a).Unit end
    dist -= l
  end
end
local function stand(who, p, f, T, cl, key)   -- on the floor at set-local p, facing direction f
  local r = actor(who, key); put(r, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20); if cl then clip(r, cl, T) end; return r
end
local function handR(e) return (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function handL(e) return (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function said(T, a, b) return T >= a and T < b and math.floor((T - a) / 0.09) % 4 < 2 end   -- mouth open on the syllables of a quote
local PIECES = {}
local function piece(n) local p = PIECES[n]; if p == nil then p = SET:FindFirstChild(n, true) or false; PIECES[n] = p end; return p or nil end

---------------------------------------------------------------- props (ShotPropsH). Bump H_V when they change.
local H_V = 5
local BAG_S, DEV_S = 0.7, 0.65
local function part(parent, name, size, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; if shape then p.Shape = shape end; p.Size = size; p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Parent = parent; return p
end
local function ensureH()
  if P:GetAttribute("H_V") == H_V then return end
  P:ClearAllChildren()
  local bag = SSH.OMS_Kit.MiaBag:Clone(); bag.Name = "Bag"; bag:ScaleTo(BAG_S)
  for _, p in bag:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  bag.Parent = P; bag.Loop:SetAttribute("Rel0", bag:GetPivot():ToObjectSpace(bag.Loop:GetPivot()))
  local tw = Instance.new("Model"); tw.Name = "Towel"   -- Mom's tea towel: pivot = the top of her shoulder, one half down her front, one down her back
  local TC = Color3.fromRGB(214, 90, 70)
  part(tw, "Top", V(0.7, 0.1, 1.2), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, 0.05, 0)
  part(tw, "Front", V(0.7, 1.1, 0.1), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, -0.5, -0.6)
  part(tw, "Back", V(0.7, 0.8, 0.1), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, -0.35, 0.6)
  part(tw, "Stripe", V(0.72, 0.12, 0.12), Color3.fromRGB(250, 240, 220), Enum.Material.Fabric).CFrame = CFrame.new(0, -0.85, -0.6)
  tw.WorldPivot = CFrame.new(); tw.Parent = P
  for k = 1, 9 do   -- maple leaves the open door lets in
    local l = part(P, "Leaf" .. k, V(0.5, 0.03, 0.42), ({ Color3.fromRGB(214, 92, 40), Color3.fromRGB(232, 150, 44), Color3.fromRGB(196, 60, 44) })[k % 3 + 1], Enum.Material.Grass); l.CastShadow = false
  end
  -- the device (scenes 7-8), its light, the white light on the boy in the window
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S)
  local pv = dev:GetPivot(); for _, c in dev:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
  for _, p in dev:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  dev.Parent = P
  local host = part(P, "FX", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); host.Transparency = 1
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(190, 220, 255); pl.Brightness = 0; pl.Range = 9; pl.Shadows = false; pl.Parent = host
  local bb = Instance.new("BillboardGui"); bb.Name = "Ring"; bb.Enabled = false; bb.Parent = host
  local sp = Instance.new("BillboardGui"); sp.Name = "Spikes"; sp.Enabled = false; sp.Parent = host
  local gh = part(P, "Ghost", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); gh.Transparency = 1
  local gl = Instance.new("PointLight"); gl.Name = "Light"; gl.Color = Color3.fromRGB(236, 242, 255); gl.Brightness = 0; gl.Range = 9; gl.Shadows = false; gl.Parent = gh
  -- the picture on the device: a small lit card that stands on its top edge (SurfaceGui on both faces)
  local card = part(P, "Card", V(0.84, 0.6, 0.16), Color3.fromRGB(16, 20, 30)); card.CastShadow = false
  for _, fc in { Enum.NormalId.Front, Enum.NormalId.Back } do
    local sg = Instance.new("SurfaceGui"); sg.Name = fc.Name; sg.Face = fc; sg.LightInfluence = 0; sg.Brightness = 1.6; sg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; sg.PixelsPerStud = 200; sg.Parent = card
    local im = Instance.new("ImageLabel"); im.Name = "Pic"; im.Size = UDim2.fromScale(1, 1); im.BackgroundColor3 = Color3.fromRGB(12, 16, 26); im.BorderSizePixel = 0; im.ScaleType = Enum.ScaleType.Crop; im.Parent = sg
    local no = Instance.new("ImageLabel"); no.Name = "Static"; no.Size = UDim2.fromScale(1, 1); no.BackgroundTransparency = 1; no.Image = "rbxasset://textures/particles/sparkles_main.dds"; no.ScaleType = Enum.ScaleType.Tile; no.TileSize = UDim2.fromOffset(40, 40); no.ImageColor3 = Color3.fromRGB(220, 232, 255); no.Visible = false; no.Parent = sg
  end
  for k = 1, 3 do   -- the three pictures the device throws on the man (s57)
    local c = part(P, "Pic" .. k, V(0.62, 0.9, 0.02), Color3.new(0, 0, 0)); c.Transparency = 1; c.CastShadow = false
    local sg = Instance.new("SurfaceGui"); sg.Name = "Gui"; sg.Face = Enum.NormalId.Front; sg.LightInfluence = 0; sg.Brightness = 1.3; sg.Parent = c
    local im = Instance.new("ImageLabel"); im.Name = "Pic"; im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.ScaleType = Enum.ScaleType.Crop; im.Parent = sg
  end
  P:SetAttribute("H_V", H_V)
end
-- the device in a fist: its up along the arm's front, its face back toward his eyes; sq = plunger, spin = rings (degrees), flip = turned over
local function devIn(armPart, s, sq, spin, flip, tilt)
  local dev = P.Device; used[dev] = true
  local cf = armPart.CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
  if flip and flip ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(0, rad(180) * flip, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  if tilt and tilt ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(rad(tilt), 0, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  dev:PivotTo(cf)
  for _, c in dev:GetChildren() do
    local rel = c:GetAttribute("Rel")
    if rel then
      if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * (sq or 0)))
      elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(spin or 0) * (c.Name == "ring2" and -1 or 1)))
      else c:PivotTo(cf * rel) end
    end
  end
  return cf
end
-- the picture: pic = a key of FACES (Screen_...), static = snow instead of a picture
local SCREEN_UP = 2.25   -- studs (before DEV_S) from the device's pivot to the card's centre, along the device's up
local function screen(cf, pic, static)
  local c = P.Card; used[c] = true
  c.CFrame = cf * CFrame.new(0, SCREEN_UP * DEV_S, 0)
  for _, sg in c:GetChildren() do if sg:IsA("SurfaceGui") then sg.Pic.Image = FACES[pic] or ""; sg.Static.Visible = static == true; sg.Static.Position = UDim2.fromOffset(-math.random(0, 30), -math.random(0, 30)) end end
end
-- her bag on her back; H() = the hand that holds the loop (the loop points at it)
local function bagCF(m, sw)
  local s = m:GetScale()
  return m.Torso.CFrame * CFrame.new(0, -0.2 * s, 0.5 * s + 0.44 * BAG_S) * CFrame.new(0, 1.2 * BAG_S, 0) * CFrame.Angles(-(sw or 0), 0, 0) * CFrame.new(0, -1.2 * BAG_S, 0)
end
local function bag(m, sw, H)
  local b = P.Bag; used[b] = true
  after(function()
    local cf = bagCF(m, sw); b:PivotTo(cf)
    local lp = b.Loop; lp:PivotTo(cf * lp:GetAttribute("Rel0"))
    if H then
      local p = lp:GetPivot().Position; local up = (H() - p).Unit
      local right = cf.RightVector; local back = right:Cross(up).Unit; right = up:Cross(back).Unit
      lp:PivotTo(CFrame.fromMatrix(p, right, up, back))
    end
  end)
end
local function towel(mo, swing)   -- over Mom's left shoulder
  local t = P.Towel; used[t] = true
  after(function() local s = mo:GetScale(); t:PivotTo(mo.Torso.CFrame * CFrame.new(-0.62 * s, 1.0 * s, 0) * CFrame.Angles(rad(swing or 0), 0, 0)) end)
end

---------------------------------------------------------------- the house's own life: fan, pendulum, TV glow, coats, the front door, leaves
local function hinge(p, at, cf) p.CFrame = CFrame.new(at) * cf * CFrame.new(-at) * home(p) end
local function world(T, gust)   -- gust 0..1 = the draught from the open door (coats swing)
  local b = piece("Blades"); if b then b:PivotTo(home(b) * CFrame.Angles(0, T * 5, 0)) end
  local pd = piece("Pendulum"); if pd then pd:PivotTo(home(pd) * CFrame.Angles(rad(9) * math.sin(T * math.pi), 0, 0)) end
  local tv = piece("TVGlow"); local l = tv and tv:FindFirstChildWhichIsA("Light"); if l then l.Brightness = 1.1 + 0.6 * math.noise(T * 5, 3.3) end
  local coats = piece("Coats")
  if coats then for i, c in coats:GetChildren() do local h = c:GetAttribute("Hook"); if h then hinge(c, h, CFrame.Angles(rad(13) * (gust or 0) * math.sin(T * 8 + i * 1.3), 0, 0)) end end end
end
local function frontDoor(a) local d = piece("FrontDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, -rad(a), 0)) end end
local function leaves(T, k)   -- k 0..1: blown in over the mat, then lying there
  for i = 1, 9 do
    local l = P["Leaf" .. i]; used[l] = true
    local a = i * 2.4; local r = 0.6 + (i % 4) * 0.75
    local land = V(math.sin(a) * 1.6 - 0.2, 0.16, 0.6 + r * 1.3)
    local from = V(math.sin(a) * 1.2, 1.4 + (i % 3) * 0.5, -3 - i * 0.3)
    local kk = ease(clamp(k * 1.3 - i * 0.03)); local p = from:Lerp(land, kk); p += V(0, math.sin(kk * math.pi) * 0.8, 0)
    l.CFrame = CFrame.new(O + p) * CFrame.Angles((1 - kk) * (T * 9 + i), a, (1 - kk) * (T * 7))
  end
end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local function ots(a, b, dist, off, lift)   -- a lens behind a's head looking at b: `dist` behind, `off` to the side, `lift` up
  local d = V(b.X - a.X, 0, b.Z - a.Z).Unit
  return a - d * dist + V(-d.Z, 0, d.X) * off + V(0, lift or 0.3, 0)
end
