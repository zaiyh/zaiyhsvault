"""Build projects/star-gap/studio/Shots.lua: The Well's rig/camera plumbing (Shots.lua up to the shot list) with Star Gap's
cast, props, moods and sets swapped in, plus library/camera/OSCam.lua, library/actions/R6Actions.lua, the shot list
(v1_shots.lua) and the kit test's frame driver (library/test/build_kit_test.py DRIVER).
usage: python projects/star-gap/studio/build_shots.py   then   scripts/roblox/studio_rec.py projects/star-gap/studio/Shots.lua <dir> --tiles"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
J = lambda *p: os.path.join(ROOT, *p)
rd = lambda p: open(J(p), encoding="utf-8-sig").read()
well = rd("projects/well/studio/Shots.lua").split("\n")
end = next(i for i, l in enumerate(well) if l.startswith("---------------------------------------------------------------- shots"))
base = "\n".join(well[:end])

def sub(src, old, new):
    assert src.count(old) == 1, old[:60]
    return src.replace(old, new)

base = sub(base, "SS.WLMoods", "SS.SGMoods")
# the morning variant of HOME: its sun (a SpotLight in the set, off) on only in homeday
base = sub(base, "  Moods.apply(SETS[name].mood)\n", "  Moods.apply(SETS[name].mood)\n  local sun = workspace.SetHome:FindFirstChild(\"MorningSun\", true); if sun then sun.Enabled = SETS[name].morning == true end\n")
base = sub(base, 'if A and A:GetAttribute("WL") then return end\n  if A then A.Name = "NB_Actors"; A.Parent = SS end -- Name Bell\'s cast: kept in ServerStorage\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("WL", true)\n  for _, r in SS.WL_Cast:GetChildren()',
           'if A and A:GetAttribute("SG") then return end\n  if A then A:Destroy() end   -- another video\'s actors: rebuilt from its own cast folder when it needs them\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("SG", true)\n  for _, r in SS.SG_Cast:GetChildren()')
# props: Star Gap's own set (SG_Props) plus the comets, twinkles, blind eyes and the lens fill the driver needs
a = base.index("local function ensureProps()"); b = base.index("local function ensureActors()")
base = base[:a] + r'''local function ensureProps()
  P = workspace:FindFirstChild("ShotProps")
  local PROPS_V = 5 -- bump when the prop set changes: an older set is rebuilt
  if P and P:GetAttribute("SG") == PROPS_V then return end
  if P then P:Destroy() end
  P = Instance.new("Folder"); P.Name = "ShotProps"; P:SetAttribute("SG", PROPS_V)
  for _, n in { "Star", "Burst", "Net", "Broom", "Pony" } do SS.SG_Props[n]:Clone().Parent = P end
  local s2 = SS.SG_Props.Star:Clone(); s2.Name = "Star2"; s2.Parent = P
  local n2 = SS.SG_Props.Net:Clone(); n2.Name = "Net2"; n2.Parent = P
  for _, n in { "Comet", "Comet2", "Comet3", "Comet4", "Comet5", "Comet6" } do   -- a falling star: bright head, a long fading tail along its path
    local m = Instance.new("Model"); m.Name = n
    -- zaiyh 2026-12-14 ("coloured blocks"): the head was a 1.4 white neon ball that blobbed the lens (V2 A77); now a small
    -- gold core in a camera-facing soft glow, with thin gold tails
    local h = mk(m, "Head", V(0.7, 0.7, 0.7), CFrame.new(), Color3.fromRGB(255, 214, 120), Enum.Material.Neon, Enum.PartType.Ball); h.CastShadow = false
    local l = Instance.new("PointLight"); l.Color = Color3.fromRGB(255, 220, 150); l.Brightness = 4; l.Range = 30; l.Parent = h
    local g = Instance.new("BillboardGui"); g.Size = UDim2.new(4, 0, 4, 0); g.LightInfluence = 0; g.Brightness = 1.4; g.Parent = h
    local i = Instance.new("ImageLabel"); i.Image = "rbxasset://textures/particles/sparkles_main.dds"; i.BackgroundTransparency = 1
    i.ImageColor3 = Color3.fromRGB(255, 218, 140); i.Size = UDim2.fromScale(1, 1); i.Parent = g
    for k, w in { { 0.45, 0.35 }, { 0.3, 0.6 }, { 0.18, 0.8 } } do
      local t = mk(m, "Tail" .. k, V(w[1], w[1], 1), CFrame.new(), Color3.fromRGB(244, 196, 100), Enum.Material.Neon); t.Transparency = w[2]; t.CastShadow = false
    end
    m.PrimaryPart = h; m.Parent = P
  end
  local tw = Instance.new("Model"); tw.Name = "Twinkles"
  for k = 1, 18 do local t = mk(tw, "T", V(0.2, 0.2, 0.2), CFrame.new(), Color3.fromRGB(255, 230, 245), Enum.Material.Neon); t.CastShadow = false end
  tw.Parent = P
  local be = Instance.new("Model"); be.Name = "BlindEyes"
  for k = 1, 2 do local e = mk(be, "Eye", V(0.13, 0.11, 0.02), CFrame.new(), Color3.fromRGB(176, 182, 192)); e.CastShadow = false end
  be.Parent = P
  local du = Instance.new("Model"); du.Name = "Dust"   -- dust specks, smoke puffs, plaster bits (the shot sets size/colour)
  for k = 1, 24 do local t = mk(du, "D", V(0.12, 0.12, 0.12), CFrame.new(), Color3.fromRGB(196, 186, 168), Enum.Material.SmoothPlastic, Enum.PartType.Ball); t.CastShadow = false end
  du.Parent = P
  local tr = Instance.new("Model"); tr.Name = "Trash"   -- what the rich drop through the Gap
  mk(tr, "Peel", V(0.5, 0.12, 0.3), CFrame.new(), Color3.fromRGB(214, 186, 70), Enum.Material.SmoothPlastic)
  mk(tr, "Bottle", V(1.0, 0.36, 0.36), CFrame.new(), Color3.fromRGB(70, 120, 80), Enum.Material.Glass, Enum.PartType.Cylinder)
  mk(tr, "Toy", V(0.5, 0.5, 0.5), CFrame.new(), Color3.fromRGB(196, 56, 50), Enum.Material.SmoothPlastic)
  for k = 1, 9 do mk(tr, "Junk", V(0.3 + 0.1 * (k % 4), 0.15, 0.4 + 0.1 * (k % 3)), CFrame.new(), ({ Color3.fromRGB(170, 150, 80), Color3.fromRGB(124, 96, 66), Color3.fromRGB(220, 214, 204), Color3.fromRGB(190, 150, 70) })[k % 4 + 1], Enum.Material.SmoothPlastic) end
  for _, x in tr:GetChildren() do x.CastShadow = false end
  tr.Parent = P
  local la = Instance.new("Model"); la.Name = "Ladder"   -- Dad's lamp ladder: pivot at the foot, leaning on -Z
  for _, x in { -0.7, 0.7 } do mk(la, "Rail", V(0.22, 9, 0.22), CFrame.new(x, 4.4, -0.8) * CFrame.Angles(math.rad(-10), 0, 0), Color3.fromRGB(120, 88, 56), Enum.Material.Wood) end
  for k = 1, 8 do mk(la, "Rung", V(1.4, 0.16, 0.16), CFrame.new(0, k * 1.05, -0.8 + (k * 1.05 - 4.4) * math.tan(math.rad(10))), Color3.fromRGB(120, 88, 56), Enum.Material.Wood) end
  la.WorldPivot = CFrame.new(); la.Parent = P
  local bo = Instance.new("Model"); bo.Name = "Bolt"   -- a door bolt: plate on the wall (faces +X), bar slides along Z
  mk(bo, "Plate", V(0.12, 0.9, 2.6), CFrame.new(), Color3.fromRGB(60, 56, 52), Enum.Material.Metal)
  mk(bo, "Keeper", V(0.3, 0.5, 0.4), CFrame.new(0.15, 0, 0.9), Color3.fromRGB(60, 56, 52), Enum.Material.Metal)
  mk(bo, "Bar", V(0.24, 0.24, 1.6), CFrame.new(0.18, 0, -0.5), Color3.fromRGB(150, 150, 146), Enum.Material.Metal)
  bo.WorldPivot = CFrame.new(); bo.Parent = P
  local ba = Instance.new("Model"); ba.Name = "Baby"   -- a swaddled baby in a blanket
  mk(ba, "Blanket", V(1.0, 0.7, 1.5), CFrame.new(), Color3.fromRGB(200, 186, 150), Enum.Material.Fabric)
  mk(ba, "Face", V(0.5, 0.5, 0.5), CFrame.new(0, 0.2, -0.6), Color3.fromRGB(234, 196, 160), Enum.Material.SmoothPlastic, Enum.PartType.Ball)
  ba.WorldPivot = CFrame.new(); ba.Parent = P
  local fill = mk(P, "Fill", V(0.2, 0.2, 0.2), CFrame.new(), Color3.new(1, 1, 1)); fill.Transparency = 1; fill.CastShadow = false
  local fl = Instance.new("PointLight"); fl.Color = Color3.fromRGB(255, 228, 196); fl.Range = 16; fl.Shadows = false; fl.Parent = fill
  P.Parent = workspace
end

''' + base[b:]
# sets: mood = SGMoods name; floor = flat ground top (no ray); y0 = ray start (below the deck for Lower Town)
a = base.index("local SETS = {"); b = base.index("local VIL = workspace.WL_Village")
base = base[:a] + '''local SETS = {
  upper = { mood = "upper", floor = 31.3, fill = 0.5 },
  under = { mood = "under", y0 = 20, fill = 0.5 },
  reveal = { mood = "reveal", y0 = 20 },
  home = { mood = "home", y0 = 6, fill = 0.3 },
  homeday = { mood = "home", y0 = 6, fill = 0.3, morning = true },
  underday = { mood = "underday", y0 = 20, fill = 0.5 },
  mayor = { mood = "mayor", floor = 31.4, fill = 0.4 },
}
''' + base[b:]

kit = rd("library/test/build_kit_test.py")
DRIVER = re.search(r"DRIVER = r'''(.*?)'''", kit, re.S).group(1)
cam, act = rd("library/camera/OSCam.lua"), rd("library/actions/R6Actions.lua")
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
here = os.path.dirname(os.path.abspath(__file__))
shots = "".join(open(os.path.join(here, f), encoding="utf-8-sig").read() + "\n" for f in ("v1_shots.lua", "v2_shots.lua"))
src = (base.replace("The Well Is Never Wrong", "Stars Fall On The Rich (built from The Well)", 1) + "\n" + inline("OSCam", cam) + inline("Act", act) +
       "\n---------------------------------------------------------------- shots\nlocal S = {}\n"
       "local function shot(t0, d, name, set, fn, emo) S[#S + 1] = { t0 = t0, d = d, name = name, set = set, fn = fn, emo = emo } end\n"
       + shots + DRIVER)
# 2026-12-14 fix round (lab/star-gap-fix-research.md), zaiyh picked "STRONG ON CHARACTER" on the test sheet:
# shot starts on the frame grid, so the driver, M.cuts() and splices agree (53 of 96 cuts were one frame apart)
src = sub(src, "local function shot(t0, d, name, set, fn, emo) S[#S + 1]", "local function shot(t0, d, name, set, fn, emo) t0 = math.floor(t0 * 30 + 0.5) / 30; S[#S + 1]")
# sets keep their full ambient (the 0.55/0.7 cut made the subjects black)
src = sub(src, "L.Ambient = dim(L.Ambient, 0.55); L.OutdoorAmbient = dim(L.OutdoorAmbient, 0.7)", "L.Ambient = dim(L.Ambient, 1); L.OutdoorAmbient = dim(L.OutdoorAmbient, 1)")
# a strong light 5 studs in front of the subject with a 9-stud reach: lights the people, stops before the walls behind
src = sub(src, "P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * math.min(2.5, 0.4 * (focus or 6)) + cf.UpVector * 3.2 + cf.RightVector * 4.0); P.Fill.PointLight.Brightness = (s.fill or SETS[s.set].fill) * 0.8",
          "P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * math.max(0.5, (focus or 6) - 5) + cf.UpVector * 2.0 + cf.RightVector * 2.0); P.Fill.PointLight.Brightness = math.max(2.0, (s.fill or SETS[s.set].fill) * 4); P.Fill.PointLight.Range = 9")
# the recorder waits for a new mood to settle (underday's clouds took 3-4 renders): it needs the set in the frame info
src = sub(src, 'return string.format("%d %s %.2f", i, s.name, t) .. (SETS[s.set].lift', 'return string.format("%d %s %.2f set=%s", i, s.name, t, s.set) .. (SETS[s.set].lift')
# laugh: mouth swapped at 4.5 Hz read as flicker on a waist shot
src = sub(src, "math.sin((t + hash(r.Name)) * 2 * math.pi * 4.5)", "math.sin((t + hash(r.Name)) * 2 * math.pi * 2.0)")
assert "]=====]" not in src
open(os.path.join(here, "Shots.lua"), "w", encoding="utf-8").write(src)
print("Shots.lua", src.count("\n"), "lines", len(re.findall(r"^add\(", shots, flags=re.M)), "shots")
