-- Story props that take a picture (ID is filled by put_props.py): Junie's drawing on its board, the register on the desk, and the open register Miss Hale holds.
local V, C, CF = Vector3.new, Color3.fromRGB, CFrame.new
local function pic(p, face, id) for _, d in p:GetChildren() do if d:IsA("SurfaceGui") or d:IsA("Decal") then d:Destroy() end end; local d = Instance.new("Decal"); d.Name = "Page"; d.Face = face; d.Texture = id; d.Parent = p; return d end
local j = workspace.SET_CLASSROOM:FindFirstChild("JunieDesk", true); pic(j.Drawing, Enum.NormalId.Front, ID.drawing1); j.Drawing:SetAttribute("Stage1", ID.drawing1); j.Drawing:SetAttribute("Stage2", ID.drawing2)
local SS = game.ServerStorage; local f = SS:FindFirstChild("CP_Props") or Instance.new("Folder"); f.Name = "CP_Props"; f.Parent = SS
local old = f:FindFirstChild("RegisterOpen"); if old then old:Destroy() end
local m = Instance.new("Model"); m.Name = "RegisterOpen"; m.Parent = f
local function P(n, s, cf, col, mat) local p = Instance.new("Part"); p.Name = n; p.Anchored = true; p.CanCollide = false; p.Size = s; p.CFrame = cf; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic; p.Parent = m; return p end
P("Cover", V(1.76, 0.05, 1.28), CF(0, 0, 0), C(56, 86, 74)); P("Spine", V(0.12, 0.08, 1.3), CF(0, -0.02, 0), C(40, 62, 54)); for _, s in { -1, 1 } do P("Page block", V(0.82, 0.07, 1.18), CF(s * 0.42, 0.05, 0), C(232, 222, 196)); for _, z in { -1, 1 } do P("Corner", V(0.16, 0.06, 0.16), CF(s * 0.81, 0.002, z * 0.57), C(206, 160, 72), Enum.Material.Metal) end end
local pg = P("Pages", V(1.64, 0.02, 1.17), CF(0, 0.095, 0) * CFrame.Angles(0, math.pi, 0), C(248, 240, 218)); local d = pic(pg, Enum.NormalId.Top, ID.register)
P("Ribbon", V(0.07, 0.012, 1.3), CF(0.03, 0.112, 0.12), C(222, 164, 50)); m.PrimaryPart = m.Cover
-- close-still stand, in the classroom's own light; put_props.py clear takes it away
local st = workspace:FindFirstChild("CP_PropStand"); if st then st:Destroy() end
if STAND then st = Instance.new("Model"); st.Name = "CP_PropStand"; st.Parent = workspace; local r = m:Clone(); r:PivotTo(CF(12, 3.6, -11) * CFrame.Angles(math.rad(66), 0, 0)); r.Parent = st end
return "props placed"
