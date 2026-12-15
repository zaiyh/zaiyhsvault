"""Build projects/back-row/studio/Shots.lua the way Star Gap's is built: The Well's rig/camera plumbing (Shots.lua up to
the shot list) with Back Row's cast (ServerStorage.BR_Cast + seated extras), props, moods (BRMoods) and sets, plus
library/camera/OSCam.lua, library/actions/R6Actions.lua, the shot list and the kit test's frame driver, with the
2026-12-14 Star Gap fix round built in (lab/lighting-reference.md: STRONG ON CHARACTER fill, full ambient, frame grid).
usage: python projects/back-row/studio/build_shots.py [shots files...]   (default gate_shots.lua: the look-gate stills)
       then scripts/roblox/studio_rec.py projects/back-row/studio/Shots.lua <dir> --frames 0,1,2,..."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
J = lambda *p: os.path.join(ROOT, *p)
rd = lambda p: open(J(p), encoding="utf-8-sig").read()
here = os.path.dirname(os.path.abspath(__file__))
well = rd("projects/well/studio/Shots.lua").split("\n")
end = next(i for i, l in enumerate(well) if l.startswith("---------------------------------------------------------------- shots"))
base = "\n".join(well[:end])


def sub(src, old, new, done_ok=False):
    if done_ok and old not in src and new in src:   # already built into the kit driver
        return src
    assert src.count(old) == 1, old[:60]
    return src.replace(old, new)


base = sub(base, "SS.WLMoods", "SS.BRMoods")
# actors: the BR cast plus extras (classmates) cloned from the student masters, so the room is full (30+ students)
base = sub(base, 'if A and A:GetAttribute("WL") then return end\n  if A then A.Name = "NB_Actors"; A.Parent = SS end -- Name Bell\'s cast: kept in ServerStorage\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("WL", true)\n  for _, r in SS.WL_Cast:GetChildren()',
           'if A and A:GetAttribute("BR") == 1 then return end\n  if A then A:Destroy() end   -- another video\'s actors: rebuilt from its own cast folder when it needs them\n  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("BR", 1)\n'
           '  local MASTERS = { "S1", "S2", "S3", "S4", "S5", "S6", "G1", "G2", "G3", "G4", "G5" }\n'
           '  for k = 1, 24 do local x = SS.BR_Cast[MASTERS[(k * 7) % #MASTERS + 1]]:Clone(); x.Name = "X" .. k; x.Parent = A end\n'
           '  for _, r in SS.BR_Cast:GetChildren()')
# emotion faces (zaiyh 2026-12-14: "focus on the facial emotions ... don't just have still faces"): shot(..., emo) names
# a face per character; MC swaps his head texture, everyone else the face accessory's (scripts/roblox/cast_emotions.py,
# light_faces.py, uploads in assets/roblox/talkfaces/light + backrow)
BRFACE = r'''local BRFACE = {
  MC = { sad = "rbxassetid://87921117710959", happy = "rbxassetid://121264171641227", worried = "rbxassetid://106675218285257", shocked = "rbxassetid://139645673561003" },   -- v2: eye-led (heavy lids / small irises), zaiyh "emotion ... expressed on their face"
  Hana = { sad = "rbxassetid://130071040290433", happy = "rbxassetid://124212583552936", worried = "rbxassetid://125979547237860", shocked = "rbxassetid://115831801520917" },
  Ryo = { sad = "rbxassetid://108604988441056", happy = "rbxassetid://100947397069561", worried = "rbxassetid://99399154057792", shocked = "rbxassetid://126864842164663" },
  RyoA = { sad = "rbxassetid://107025807654339", happy = "rbxassetid://138345375287177", worried = "rbxassetid://135467362769371", shocked = "rbxassetid://135196913976886" },
  RyoB = { sad = "rbxassetid://85138090704801", happy = "rbxassetid://124405805040827", worried = "rbxassetid://129782824189550", shocked = "rbxassetid://94142053224395" },
  Teacher = { sad = "rbxassetid://106166678852614", happy = "rbxassetid://134379236416148", worried = "rbxassetid://119844894436299", shocked = "rbxassetid://97405086954325" },
}
local function brFacePart(r)
  if r.Name == "MC" then return r.Head:IsA("MeshPart") and r.Head or nil end
  for _, a in r:GetChildren() do
    if a:IsA("Accessory") and a:FindFirstChild("Handle") and a.Handle:IsA("MeshPart") and a.Name:lower():find("face") then return a.Handle end
  end
end
-- true when this rig's face is one of Back Row's emotion faces (handled here, not by the decal path)
local function brFace(r)
  local bf = BRFACE[r.Name]; if not bf then return false end
  local part = brFacePart(r); if not part then return false end
  local base = part:GetAttribute("Tex0"); if not base then base = part.TextureID; part:SetAttribute("Tex0", base) end
  local e = CUR_EMO[r.Name]
  part.TextureID = (e and bf[e]) or base
  return true
end
do local ids = {}; for _, f in BRFACE do for _, x in f do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end
  pcall(function() game:GetService("ContentProvider"):PreloadAsync(ids) end) end
'''
base = sub(base, "local function faceLevel(r, lv)\n", BRFACE + "local function faceLevel(r, lv)\n  if brFace(r) then return end\n")
a = base.index("local function ensureProps()"); b = base.index("local function ensureActors()")
base = base[:a] + r'''local function ensureProps()
  P = workspace:FindFirstChild("ShotProps")
  local PROPS_V = 1 -- bump when the prop set changes: an older set is rebuilt
  if P and P:GetAttribute("BR") == PROPS_V then return end
  if P then P:Destroy() end
  P = Instance.new("Folder"); P.Name = "ShotProps"; P:SetAttribute("BR", PROPS_V)
  local fill = mk(P, "Fill", V(0.2, 0.2, 0.2), CFrame.new(), Color3.new(1, 1, 1)); fill.Transparency = 1; fill.CastShadow = false
  local fl = Instance.new("PointLight"); fl.Color = Color3.fromRGB(255, 228, 196); fl.Range = 16; fl.Shadows = false; fl.Parent = fill
  P.Parent = workspace
end

''' + base[b:]
a = base.index("local SETS = {"); b = base.index("local VIL = workspace.WL_Village")
base = base[:a] + '''local SETS = {
  class = { mood = "class", floor = 0, fill = 0.5 },
  classcold = { mood = "classcold", floor = 0, fill = 0.5 },
  genkan = { mood = "genkan", y0 = -2, fill = 0.5 },
  stairs = { mood = "stairs", y0 = -1.5, fill = 0.5 },
  stairsset = { mood = "stairsset", y0 = -1.5, fill = 0.5 },
  classfb = { mood = "classfb", floor = 0, fill = 0.5 },
  stairsfb = { mood = "stairsfb", y0 = -1.5, fill = 0.5 },
  yard = { mood = "yard", floor = -12, fill = 0.5 },
  yarddusk = { mood = "yarddusk", floor = -12, fill = 0.6 },
}
''' + base[b:]
# Back Row places: classroom 2-A at x 16000 (library/sets/classroom/build.luau). Desk grid + seat helper.
PLACES = r'''
---------------------------------------------------------------- Back Row places
local CL = workspace.SetClass
local function cl(x, z) return Vector2.new(16000 + x, z) end
local COLS, ROWS = { -11, -6.6, -2.2, 2.2, 6.6, 11 }, { -9, -5, -1, 3, 7, 11 }
-- sit a rig on the chair of desk (col, row): seat top 2.0, facing the board (-Z); legs forward under the desk
local function seatAt(r, c, rw, t, turn)
  local s = r:GetScale(); local x, z = COLS[c], ROWS[rw] + 1.95
  put(r, 16000 + x, z, 16000 + x + (turn or 0), z - 10, { y = 2.0, dy = -1.5 * s })
  clip(r, "breathing_idle", t); hips(r, 90); r:SetAttribute("QA_Air", true)
end
-- fill the class: every desk but the ones in `skip` ("c,r" keys) gets an extra, each with its own breathing phase
local function classFull(t, skip)
  local k = 0
  for rw = 1, 6 do for c = 1, 6 do
    if not (skip and skip[c .. "," .. rw]) then
      k += 1; local r = rig("X" .. k); if r then seatAt(r, c, rw, t) end
    end
  end end
end
-- focus: distance to the nearest person (the face fill sits 5 studs short of it, lighting the people, not the ceiling)
local function still(cfP, cfL, vfov, focus) return function() return CFrame.lookAt(cfP, cfL), vfov or 44, focus or math.min(8, (cfL - cfP).Magnitude) end end
'''
kit = rd("library/test/build_kit_test.py")
DRIVER = re.search(r"DRIVER = r'''(.*?)'''", kit, re.S).group(1)
cam, act = rd("library/camera/OSCam.lua"), rd("library/actions/R6Actions.lua")
inline = lambda name, src: f"local {name} = (function()\n{src}\nend)()\n"
files = sys.argv[1:] or ["gate_shots.lua"]
shots = "".join(open(os.path.join(here, f), encoding="utf-8-sig").read() + "\n" for f in files)
src = (base.replace("The Well Is Never Wrong", "Never Sit By The Window (built from The Well)", 1) + "\n" + inline("OSCam", cam) + inline("Act", act) +
       PLACES + "\n---------------------------------------------------------------- shots\nlocal S = {}\n"
       "local function shot(t0, d, name, set, fn, emo) S[#S + 1] = { t0 = t0, d = d, name = name, set = set, fn = fn, emo = emo } end\n"
       + shots + DRIVER)
# the Star Gap fix round (lab/lighting-reference.md), built in from the start
src = sub(src, "local function shot(t0, d, name, set, fn, emo) S[#S + 1]", "local function shot(t0, d, name, set, fn, emo) t0 = math.floor(t0 * 30 + 0.5) / 30; S[#S + 1]", True)
src = sub(src, "L.Ambient = dim(L.Ambient, 0.55); L.OutdoorAmbient = dim(L.OutdoorAmbient, 0.7)", "L.Ambient = dim(L.Ambient, 1); L.OutdoorAmbient = dim(L.OutdoorAmbient, 1)", True)
src = sub(src, "P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * math.min(2.5, 0.4 * (focus or 6)) + cf.UpVector * 3.2 + cf.RightVector * 4.0); P.Fill.PointLight.Brightness = (s.fill or SETS[s.set].fill) * 0.8",
          "P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * math.max(0.5, (focus or 6) - 5) + cf.UpVector * 2.0 + cf.RightVector * 2.0); P.Fill.PointLight.Brightness = math.max(2.0, (s.fill or SETS[s.set].fill) * 4); P.Fill.PointLight.Range = 9", True)
src = sub(src, 'return string.format("%d %s %.2f", i, s.name, t) .. (SETS[s.set].lift', 'return string.format("%d %s %.2f set=%s", i, s.name, t, s.set) .. (SETS[s.set].lift', True)
src = sub(src, "math.sin((t + hash(r.Name)) * 2 * math.pi * 4.5)", "math.sin((t + hash(r.Name)) * 2 * math.pi * 2.0)", True)
assert "]=====]" not in src
open(os.path.join(here, "Shots.lua"), "w", encoding="utf-8").write(src)
print("Shots.lua", src.count("\n"), "lines", len(re.findall(r"^\s*shot\(", shots, flags=re.M)), "shots")
