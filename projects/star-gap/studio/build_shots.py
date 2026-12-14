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
base = sub(base, 'if A and A:GetAttribute("WL") then return end\n  if A then A.Name = "NB_Actors"; A.Parent = SS end -- Name Bell\'s cast: kept in ServerStorage\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("WL", true)\n  for _, r in SS.WL_Cast:GetChildren()',
           'if A and A:GetAttribute("SG") then return end\n  if A then A:Destroy() end   -- another video\'s actors: rebuilt from its own cast folder when it needs them\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("SG", true)\n  for _, r in SS.SG_Cast:GetChildren()')
# props: Star Gap's own set (SG_Props) plus the comets, twinkles, blind eyes and the lens fill the driver needs
a = base.index("local function ensureProps()"); b = base.index("local function ensureActors()")
base = base[:a] + r'''local function ensureProps()
  P = workspace:FindFirstChild("ShotProps")
  local PROPS_V = 2 -- bump when the prop set changes: an older set is rebuilt
  if P and P:GetAttribute("SG") == PROPS_V then return end
  if P then P:Destroy() end
  P = Instance.new("Folder"); P.Name = "ShotProps"; P:SetAttribute("SG", PROPS_V)
  for _, n in { "Star", "Burst", "Net", "Broom", "Pony" } do SS.SG_Props[n]:Clone().Parent = P end
  local s2 = SS.SG_Props.Star:Clone(); s2.Name = "Star2"; s2.Parent = P
  for _, n in { "Comet", "Comet2" } do   -- a falling star: bright head, a long fading tail along its path
    local m = Instance.new("Model"); m.Name = n
    local h = mk(m, "Head", V(1.4, 1.4, 1.4), CFrame.new(), Color3.fromRGB(255, 246, 210), Enum.Material.Neon, Enum.PartType.Ball); h.CastShadow = false
    local l = Instance.new("PointLight"); l.Color = Color3.fromRGB(255, 220, 150); l.Brightness = 4; l.Range = 30; l.Parent = h
    for k, w in { { 0.9, 0.15 }, { 0.6, 0.45 }, { 0.35, 0.7 } } do
      local t = mk(m, "Tail" .. k, V(w[1], w[1], 1), CFrame.new(), Color3.fromRGB(255, 226, 160), Enum.Material.Neon); t.Transparency = w[2]; t.CastShadow = false
    end
    m.PrimaryPart = h; m.Parent = P
  end
  local tw = Instance.new("Model"); tw.Name = "Twinkles"
  for k = 1, 18 do local t = mk(tw, "T", V(0.2, 0.2, 0.2), CFrame.new(), Color3.fromRGB(255, 230, 245), Enum.Material.Neon); t.CastShadow = false end
  tw.Parent = P
  local be = Instance.new("Model"); be.Name = "BlindEyes"
  for k = 1, 2 do local e = mk(be, "Eye", V(0.13, 0.11, 0.02), CFrame.new(), Color3.fromRGB(176, 182, 192)); e.CastShadow = false end
  be.Parent = P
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
}
''' + base[b:]

kit = rd("library/test/build_kit_test.py")
DRIVER = re.search(r"DRIVER = r'''(.*?)'''", kit, re.S).group(1)
cam, act = rd("library/camera/OSCam.lua"), rd("library/actions/R6Actions.lua")
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
here = os.path.dirname(os.path.abspath(__file__))
shots = open(os.path.join(here, "v1_shots.lua"), encoding="utf-8-sig").read()
src = (base.replace("The Well Is Never Wrong", "Stars Fall On The Rich (built from The Well)", 1) + "\n" + inline("OSCam", cam) + inline("Act", act) +
       "\n---------------------------------------------------------------- shots\nlocal S = {}\n"
       "local function shot(t0, d, name, set, fn, emo) S[#S + 1] = { t0 = t0, d = d, name = name, set = set, fn = fn, emo = emo } end\n"
       + shots + DRIVER)
assert "]=====]" not in src
open(os.path.join(here, "Shots.lua"), "w", encoding="utf-8").write(src)
print("Shots.lua", src.count("\n"), "lines", len(re.findall(r"^add\(", shots, flags=re.M)), "shots")
