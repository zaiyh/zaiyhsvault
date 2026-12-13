"""Build the camera-kit and action test modules (prep chat 2026-12-13) on The Well's sets (a TEST BED only: its shots are
the example of what not to make). Reuses The Well's plumbing (rigs, sets, moods, props: Shots.lua up to the shot list),
inlines library/camera/OSCam.lua and library/actions/R6Actions.lua, then the test shots and a plain frame driver
(no clip-fix and no extra handheld: the kit itself keeps the lens clear and moving).
usage: python library/test/build_kit_test.py   ->  library/test/KitTest.lua, library/test/ActionTest.lua"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(ROOT, *p)
well = open(J("projects/well/studio/Shots.lua"), encoding="utf-8").read().split("\n")
end = next(i for i, l in enumerate(well) if l.startswith("---------------------------------------------------------------- shots"))
base = "\n".join(well[:end])
cam = open(J("library/camera/OSCam.lua"), encoding="utf-8-sig").read()
act = open(J("library/actions/R6Actions.lua"), encoding="utf-8-sig").read()
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
here = os.path.dirname(os.path.abspath(__file__))

DRIVER = r'''
---------------------------------------------------------------- frame driver (kit test)
-- foreground props for OSCam (outside ShotProps, so the lens checks and overlap_check see them), pivots at the bottom
local function ensureFG()
  local F = workspace:FindFirstChild("OSFG")
  if F and F:GetAttribute("V") == 1 then return F end
  if F then F:Destroy() end
  F = Instance.new("Folder"); F.Name = "OSFG"; F:SetAttribute("V", 1)
  for _, n in { { "Barrel", 0.7 }, { "Crate", 0.6 }, { "Bush", 0.55 } } do
    local src = workspace.WL_Village.Life:FindFirstChild(n[1])
    local m = src:Clone()
    if m:IsA("BasePart") then local w = Instance.new("Model"); m.Parent = w; m = w end
    m:ScaleTo(m:GetScale() * n[2])
    for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
    local cf, sz = m:GetBoundingBox(); m.WorldPivot = cf * CFrame.new(0, -sz.Y / 2, 0)
    m.Name = n[1]; m.Parent = F
  end
  F.Parent = workspace
  return F
end
M.END = 0; for _, s in S do M.END = math.max(M.END, s.t0 + s.d) end
function M.count() return math.floor(M.END * FPS + 0.5) end
M.total = M.count()
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
M.OSCam, M.Act = OSCam, Act
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. v end; table.sort(o); return table.concat(o, "\n") end
function M.shotAt(T) local k = 1; for i, s in S do if s.t0 <= T + 1e-6 then k = i end end; return k end
function M.frame(i)
  ensureActors(); ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = ensureFG(); OSCam.frame(); OSCam.prep = solve
  Act.setClip(function(r, n, t) R.clip(r, n, t) end)
  local T = i / FPS
  local s = S[M.shotAt(T)]
  local t = T - s.t0; local u = t / s.d
  CUR_Y0 = SETS[s.set].y0; CUR_FLOOR = SETS[s.set].floor
  useSet(s.set)
  table.clear(used)
  for _, r in A:GetChildren() do resetJoints(r); for _, h in { "QA_Walk", "QA_Talk", "QA_Air" } do r:SetAttribute(h, nil) end end
  CUR_EMO = {}; for r in talkers do faceLevel(r, 0) end; table.clear(talkers)
  CUR_EMO = s.emo or {}
  resetSet()
  CUR = s.name:match("^(%S+)")
  for _, r in A:GetChildren() do park(r) end   -- every shot poses only its own people (the kit's lens checks see this frame's cast)
  -- the kit solves each shot once, on the pose it first sees: always let that be the shot's first frame (a resumed render too)
  if not s.warm then s.warm = true; if t > 0 then s.fn(0, 0, s.d, s.t0); for _, r in A:GetChildren() do resetJoints(r); park(r) end; table.clear(used) end end
  local cf, vfov, focus = s.fn(t, u, s.d, T)
  for name in CUR_EMO do local r = A:FindFirstChild(name); if r and used[r] and not talkers[r] then faceLevel(r, 0); talkers[r] = true end end
  for _, r in A:GetChildren() do if not used[r] then park(r) else solve(r) end end
  if SETS[s.set].fill then used[P.Fill] = true end
  for _, p in P:GetChildren() do if not used[p] then park(p) end end
  frontFor(cf)
  if SETS[s.set].fill then P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * 2.5 + cf.UpVector * 3.2 + cf.RightVector * 4.0); P.Fill.PointLight.Brightness = SETS[s.set].fill * 0.8; used[P.Fill] = true end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, math.rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(vfov) / 2) * 9 / 16))
  for _, e in Lighting:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  M.view = { cf = cf, vfov = vfov }
  Lighting.ExposureCompensation = Moods.moods[SETS[s.set].mood].Exposure + (SETS[s.set].exp or 0) + (s.exp or 0) + 0.3
  return string.format("%d %s %.2f", i, s.name, t) .. (SETS[s.set].lift and (" lift=" .. SETS[s.set].lift) or "")
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(math.rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed; settings().Rendering.EditQualityLevel = Enum.QualityLevel.Automatic end
return M
'''

def build(shots_file, out):
    shots = open(os.path.join(here, shots_file), encoding="utf-8-sig").read()
    src = (base + "\n" + inline("OSCam", cam) + inline("Act", act) +
           "\n---------------------------------------------------------------- test shots\nlocal S = {}\n"
           "local function shot(t0, d, name, set, fn, emo) S[#S + 1] = { t0 = t0, d = d, name = name, set = set, fn = fn, emo = emo } end\n"
           + shots + DRIVER)
    assert "]=====]" not in src
    open(os.path.join(here, out), "w", encoding="utf-8").write(src)
    print(out, src.count("\n"), "lines", len(re.findall(r"^shot\(", shots, flags=re.M)), "shots")

build("kit_shots.lua", "KitTest.lua")
build("action_shots.lua", "ActionTest.lua")
