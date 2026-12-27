"""Raffle: plays RaffleShots.lua (the finished file for Studio) on a pretend Roblox: builds the town from the exported scripts, the
props from their glb parts and stand-in rigs, then runs three frames of every shot and finish(). Catches wrong names, missing
props, faces, pivots and set groups before Studio is free. It says nothing about the look. usage: test_driver.py"""
import json, os, re, sys, glob
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()) as buf: import test_player as TP                        # also runs its own comparison first
print(buf.getvalue().strip().split("\n")[-1], "(player test)")
import build_all, faces
build_all.build(); run, rd = TP.run, TP.rd
def lua51(s):                                                                       # the few Luau spellings our files use, in Lua 5.1
    s = re.sub(r"([\w.\[\]]+) (\.\.|[+\-*/])= ", r"\1 = \1 \2 ", s); s = re.sub(r"for ([\w, ]+) in (?!i?pairs\()(.+?) do\b", r"for \1 in EACH(\2) do", s); return s.replace("table.unpack", "unpack").replace("table.clear(", "CLEAR(")
run(r'''
function EACH(t) if #t > 0 then return ipairs(t) end; return pairs(t) end
function CLEAR(t) for k in pairs(t) do t[k] = nil end end
function math.clamp(x, a, b) return math.max(a, math.min(b, x)) end; function math.sign(x) return x > 0 and 1 or x < 0 and -1 or 0 end; function math.round(x) return math.floor(x + 0.5) end
local cm = getmetatable(CFrame.new()); local vm = getmetatable(Vector3.new()); local ci = cm.__index
cm.__index = function(a, k) local r = a.r
  if k == "LookVector" then return Vector3.new(-r[3], -r[6], -r[9]) elseif k == "RightVector" then return Vector3.new(r[1], r[4], r[7]) elseif k == "UpVector" then return Vector3.new(r[2], r[5], r[8]) end
  if k == "ToObjectSpace" then return function(s, b) return s:Inverse() * b end end; if k == "Rotation" then return a - a.Position end
  local v = ci[k]; if v == nil then error("CFrame has no " .. tostring(k), 2) end; return v end
vm.__index = function(a, k) local m = math.sqrt(a.X * a.X + a.Y * a.Y + a.Z * a.Z); if k == "Magnitude" then return m elseif k == "Unit" then return a * (1 / m) elseif k == "Dot" then return function(s, b) return s.X * b.X + s.Y * b.Y + s.Z * b.Z end elseif k == "Cross" then return function(s, b) return Vector3.new(s.Y * b.Z - s.Z * b.Y, s.Z * b.X - s.X * b.Z, s.X * b.Y - s.Y * b.X) end end; error("Vector3 has no " .. tostring(k), 2) end
vm.__unm = function(a) return a * -1 end; vm.__div = function(a, b) return a * (1 / b) end; Vector3.zero = Vector3.new()
function CFrame.fromAxisAngle(v, a) local c, s = math.cos(a), math.sin(a); local x, y, z = v.X, v.Y, v.Z; local t = 1 - c; local q = CFrame.new(); q.r = { t * x * x + c, t * x * y - s * z, t * x * z + s * y, t * x * y + s * z, t * y * y + c, t * y * z - s * x, t * x * z - s * y, t * y * z + s * x, t * z * z + c }; return q end
function CFrame.lookAt(p, l) local b = (p - l).Unit; local r = Vector3.new(0, 1, 0):Cross(b).Unit; return CFrame.fromMatrix(p, r, b:Cross(r), b) end; CFrame.identity = CFrame.new()
Color3 = { fromRGB = function(r, g, b) assert(r and g and b, "colour"); return { r, g, b } end, new = function(r, g, b) return { r, g, b } end }; UDim2 = { fromScale = function() return {} end }; Vector2 = { new = function() return {} end }
Region3 = { new = function(a, b) return { a = a, b = b, ExpandToGrid = function(s) return s end } end }; RaycastParams = { new = function() return {} end }; OverlapParams = RaycastParams; task = { wait = function() end }; warn = print
Enum = setmetatable({}, { __index = function(e, k) local t = setmetatable({}, { __index = function(q, n) local v = { Name = n, Enum = k }; rawset(q, n, v); return v end }); rawset(e, k, t); return t end })
local ISA = { Part = { "BasePart" }, WedgePart = { "BasePart" }, MeshPart = { "BasePart" }, Weld = { "JointInstance" }, Motor6D = { "JointInstance" } }
local IM = {}; local I = {}
local PROPS = {}; for w in ([[Anchored CanCollide CanQuery CastShadow Shape Size Color Material Transparency Reflectance TextureID Texture Face SizingMode PixelsPerStud LightInfluence BackgroundTransparency Text TextScaled Font TextColor3 AnchorPoint Range Brightness Shadows Angle Enabled C0 C1 Part0 Part1 WorldPivot CameraType FieldOfView
 ClockTime GeographicLatitude Ambient OutdoorAmbient ExposureCompensation TintColor Contrast Saturation Intensity Threshold Haze Density Decay Cover WaterColor WaterWaveSize WaterWaveSpeed WaterTransparency WaterReflectance Transform]]):gmatch("%S+") do PROPS[w] = true end
function I:GetChildren() local o = {}; for i, c in ipairs(self.kids) do o[i] = c end; return o end
function I:GetDescendants() local o = {}; local function w(x) for _, c in ipairs(x.kids) do o[#o + 1] = c; w(c) end end; w(self); return o end
function I:FindFirstChild(n) for _, c in ipairs(self.kids) do if c.p.Name == n then return c end end end
function I:FindFirstChildOfClass(n) for _, c in ipairs(self.kids) do if c.ClassName == n then return c end end end
function I:IsA(c) if self.ClassName == c then return true end; for _, x in ipairs(ISA[self.ClassName] or {}) do if x == c then return true end end; return false end
function I:GetAttribute(k) return self.at[k] end; function I:SetAttribute(k, v) self.at[k] = v end
function I:Destroy() self.Parent = nil end; function I:ClearAllChildren() for _, c in ipairs(self:GetChildren()) do c:Destroy() end end
function I:Clone() local map = {}; local function cp(x) local n = Instance.new(x.ClassName); map[x] = n; for k, v in pairs(x.p) do n.p[k] = v end; for k, v in pairs(x.at) do n.at[k] = v end; for _, c in ipairs(x.kids) do cp(c).Parent = n end; return n end
  local r = cp(self); for _, n in pairs(map) do for _, k in ipairs({ "Part0", "Part1" }) do if n.p[k] and map[n.p[k]] then n.p[k] = map[n.p[k]] end end end; return r end
function I:ScaleTo(k) local s = k / (self.scale or 1); self.scale = k; for _, d in ipairs(self:GetDescendants()) do if d.p.Size then d.p.Size = d.p.Size * s end; for _, c in ipairs({ "C0", "C1" }) do local q = d.p[c]; if q then d.p[c] = CFrame.new(q.Position * s) * (q - q.Position) end end end end
function I:GetPivot() local h = self:FindFirstChild("HumanoidRootPart"); return h and h.CFrame or self.p.WorldPivot or CFrame.new() end
function I:PivotTo(c) assert(c, "PivotTo nil"); local d = c * self:GetPivot():Inverse(); for _, x in ipairs(self:GetDescendants()) do if x.p.CFrame then x.p.CFrame = d * x.p.CFrame end end; if self.p.WorldPivot then self.p.WorldPivot = c end; local h = self:FindFirstChild('HumanoidRootPart'); if h then h.p.CFrame = c end end
function I:PreloadAsync() end; function I:GetService(n) return SERVICES[n] or error("service " .. n) end; function I:Clear() end; function I:FillBlock() FILLS = (FILLS or 0) + 1 end; function I:SetMaterialColor() end; function I:ReplaceMaterial() end
local function vox(f) local m = { Size = { X = 75, Y = 7, Z = 73 } }; for x = 1, 75 do m[x] = {}; for y = 1, 7 do m[x][y] = {}; for z = 1, 73 do m[x][y][z] = f(x, y, z) end end end; return m end
function I:ReadVoxels(r) VM = VM or vox(function(x, y) return y < 3 and Enum.Material.Grass or Enum.Material.Air end); VO = VO or vox(function() return 0 end); READS = (READS or 0) + 1; return VM, VO end; function I:WriteVoxels(r, k, m, o) VM, VO = m, o end
IM.__index = function(s, k) if I[k] then return I[k] end; if k == "Position" and s.p.CFrame then return s.p.CFrame.Position end; local v = s.p[k]; if v ~= nil then return v end; if k == "Parent" or PROPS[k] or k:match("Template$") or k == "PrimaryPart" then return nil end; for _, c in ipairs(s.kids) do if c.p.Name == k then return c end end; error(tostring(s.p.Name) .. " (" .. s.ClassName .. ") has no " .. tostring(k), 2) end
IM.__newindex = function(s, k, v)
  if k == "Parent" then local o = s.p.Parent; if o then for i, c in ipairs(o.kids) do if c == s then table.remove(o.kids, i); break end end end; s.p.Parent = v; if v then v.kids[#v.kids + 1] = s end; return end
  if k == "CFrame" then local q = v.Position; assert(q.X == q.X and math.abs(q.X) < 5e3 and math.abs(q.Y) < 5e3, "bad place for " .. s.p.Name .. " " .. q.X .. " " .. q.Y .. " " .. q.Z) elseif not PROPS[k] and k ~= "Name" and not k:match("Template$") and k ~= "Position" then error("no property " .. k .. " on " .. s.ClassName, 2) end; s.p[k] = v end
Instance = { new = function(c, par) local o = setmetatable({}, IM); rawset(o, "p", { Name = c }); rawset(o, "kids", {}); rawset(o, "at", {}); rawset(o, "ClassName", c); if c == "Weld" or c == "Motor6D" then o.p.C0, o.p.C1 = CFrame.new(), CFrame.new() elseif c == "Model" then o.p.WorldPivot = CFrame.new() elseif ISA[c] and ISA[c][1] == "BasePart" then o.p.CFrame = CFrame.new(); o.p.Size = Vector3.new(1, 1, 1) end; if par then o.Parent = par end; return o end }
game = Instance.new("DataModel"); workspace = Instance.new("Workspace"); local tr = Instance.new("Terrain"); tr.Name = "Terrain"; tr.Parent = workspace; local c = Instance.new("Camera"); c.Name = "CurrentCamera"; c.Parent = workspace
SERVICES = { ServerStorage = Instance.new("ServerStorage"), Lighting = Instance.new("Lighting"), ContentProvider = Instance.new("ContentProvider") }
''', "pretend roblox")
for n in ("town_street", "town_hill", "town_kitchen"): print(n, run(lua51(rd(n + ".luau")), n))
run("local mt = getmetatable(workspace); local o = mt.__index; mt.__index = function(s, k) if k == 'GetScale' then return function(q) return rawget(q, 'scale') or 1 end elseif k == 'scale' then return rawget(s, 'scale') elseif k == 'AccessoryType' then return nil end; return o(s, k) end; local n = mt.__newindex; mt.__newindex = function(s, k, v) if k == 'scale' then rawset(s, k, v) else n(s, k, v) end end", "scale")
props = []
for d in sorted(glob.glob(os.path.join(root, "library/props/raffle_*"))):
    n = os.path.basename(d); j = json.load(open(os.path.join(d, n + "_parts.json"))); pv = {}
    for k, v in j.get("pivots", {}).items(): pv[k] = [v["at"], v["axis"]]
    props.append({"n": n, "parts": list(j["meshes"]), "pv": pv})
run("SPEC = " + TP.lua(props) + r'''
local f = Instance.new("Folder", SERVICES.ServerStorage); f.Name = "RF_Props"
for _, q in ipairs(SPEC) do local m = Instance.new("Model", f); m.Name = q.n; for _, n in ipairs(q.parts) do local p = Instance.new("MeshPart", m); p.Name = n end; for k, v in pairs(q.pv) do m:SetAttribute(k .. "_at", Vector3.new(v[1][1], v[1][3], -v[1][2])); m:SetAttribute(k .. "_axis", Vector3.new(v[2][1], v[2][3], -v[2][2])) end end
-- stand-in masters: a plain R6 body with a face shell, one for each approved master the cast script names
local ED = Instance.new("Folder", SERVICES.ServerStorage); ED.Name = "ED_Cast"
local function mk(n) local m = Instance.new("Model", ED); m.Name = n; m.scale = 1
  local src = RIG(1); local P = {}; for _, w in ipairs({ "HumanoidRootPart", "Torso", "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }) do P[w] = Instance.new("Part", m); P[w].Name = w end
  for j, q in pairs({ RootJoint = { "HumanoidRootPart", "Torso" }, Neck = { "Torso", "Head" }, ["Right Shoulder"] = { "Torso", "Right Arm" }, ["Left Shoulder"] = { "Torso", "Left Arm" }, ["Right Hip"] = { "Torso", "Right Leg" }, ["Left Hip"] = { "Torso", "Left Leg" } }) do
    local s = src.HumanoidRootPart:FindFirstChild(j); local w = Instance.new("Motor6D", P[q[1]]); w.Name = j; w.Part0, w.Part1, w.C0, w.C1 = P[q[1]], P[q[2]], s.C0, s.C1 end
  local a = Instance.new("Accessory", m); a.Name = "Accessory (Meshes/nladeAccessory)"; local h = Instance.new("MeshPart", a); h.Name = "Handle" end
for _, n in ipairs({ "Eli", "Mom", "Kemp", "S1", "S2", "S3", "S5", "S9", "S10", "A1", "A4", "Nate" }) do mk(n) end''', "stand-ins")
need = sorted(f"{w}_{e}" for w, e in faces.needed()); import clothes
fake = "local IDS, CLOTH = {" + ",".join(f'["{k}"]="x"' for k in need) + "}, {" + ",".join(f'["{k}_{s}"]="x"' for k in clothes.SETS for s in ("shirt", "pants")) + "}\n"
print("cast:", run(lua51(fake + rd("cast.luau")), "cast"))
src = lua51(rd("RaffleShots.lua")).replace("local IDS = {}", "local IDS = {" + ",".join(f'["{k}"]="{k}"' for k in need) + "}")
run("SHOTS = (function()\n" + src + "\nend)()", "RaffleShots")
res = run(r'''
local M = SHOTS; local o, n = { "frames " .. M.count() }, 0; local starts, ids = {}, {}; for a, b in M.cuts():gmatch("(s%d+) (%d+)") do starts[#starts + 1] = tonumber(b); ids[#ids + 1] = a end; starts[#starts + 1] = M.count()
for i = 1, #starts - 1 do local a, b = starts[i], starts[i + 1] - 1
  for _, f in ipairs({ a, math.floor((a + b) / 2), b }) do local ok, e = xpcall(function() return M.frame(f) end, debug.traceback); if not ok then return "FAIL frame " .. f .. " shot " .. ids[i] .. ": " .. e end; n = n + 1; assert(e:find(" " .. ids[i] .. " "), e .. " should be shot " .. ids[i])
    local seenp = 0; for _, m in ipairs(M.PROPS:GetChildren()) do if m:IsA("Model") then local p = m:GetDescendants()[1]; if p.CFrame.Position.Y > -900 then seenp = seenp + 1 end end end; o[#o + 1] = (f == a) and (ids[i] .. ":" .. seenp) or nil end end
o[#o + 1] = "ran " .. n .. " frames, faces missing: [" .. M.missing() .. "], rigs " .. #M.ACTORS:GetChildren(); M.finish(); return table.concat(o, " ")''', "play"); print(res); print("RESULT", "PASS" if "ran 96 frames, faces missing: []" in res else "FAIL")
