"""Raffle: writes what Studio needs from town.py and shots.py.
  town_build.luau   the sets as parts (one Model a group), the land and the river as terrain, the signs    -> run_luau.py
  shots_data.json   the 33 shots as player.lua reads them (build_all.py puts it inside RaffleShots.lua)
usage: export_luau.py"""
import json, os, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import town, shots


def v(x):                                                       # shots.py values as player.lua reads them
    if isinstance(x, list): return {"k": [[k, v(y)] for k, y in x]}
    if isinstance(x, tuple):
        if len(x) == 2 and (isinstance(x[0], (tuple, str)) or isinstance(x[1], (tuple, str))): return {"f": v(x[0]), "l": v(x[1])}
        return [v(y) for y in x]
    return round(float(x), 4) if isinstance(x, (int, float, np.floating)) and not isinstance(x, bool) else x
def pose(p):
    o = {}
    for k, x in p.items():
        if k == "gait": o[k] = [x[0], x[1]]
        elif k in ("RA", "LA"): o[k] = v(x)
        elif isinstance(x, tuple): o[k] = {"f": v(x[0]), "l": v(x[1])}
        else: o[k] = v(x)
    return o
def two(a, b): return {"f": list(map(float, a)), "l": list(map(float, b))}
def prop(q):
    o = {k: x for k, x in q.items() if k in ("name", "card", "cuff", "upright", "beam", "back", "tip", "turn", "thumb", "spin", "swing")}
    if q["on"]: o["on"] = list(q["on"])
    o["at"] = v([(k, tuple(p)[:3]) for k, p in q["a"]]) if isinstance(q["a"], list) else two(q["a"][:3], q["b"][:3]); o["rot"], o["rot2"] = list(q["rot"]), list(q["rot2"])
    if "leaf" in q: o["leaf"] = v(q["leaf"]) if isinstance(q["leaf"], list) else {"f": q["leaf"][0], "l": q["leaf"][1]}
    for k in ("size", "sink"):
        if k in q: o[k] = v(q[k])
    if "pose" in q: o["pose"] = v(q["pose"]) if isinstance(q["pose"], list) else list(q["pose"])
    return o
def data():
    t = shots.times(); out = []
    for s in shots.S:
        o = dict(n=s["n"], set=s["set"], t0=t[s["n"] - 1], cam={k: (list(map(float, x)) if isinstance(x, tuple) else x) for k, x in s["cam"].items()}, props=[prop(q) for q in s["props"]],
                 actors=[dict(who=a["who"], scale=a["scale"], at=v(a["keys"]) if a["keys"] else two(a["a"], a["b"]), pose=pose(a["pose"])) for a in s["actors"]])
        for k in ("flood", "older", "life"): o[k] = bool(s.get(k))
        for k in ("water", "outside", "table"):
            if s.get(k) and s[k][0] is not None: o[k] = list(s[k])
        out.append(o)
    return dict(shots=out, END=t[-1], GAIT=shots.GAIT, HAND={k: list(x) for k, x in shots.HAND.items()})


A = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float)          # plan -> Studio
def quat(m):                                                    # safe for half turns too (the biggest of the four is worked out first)
    t = m[0, 0] + m[1, 1] + m[2, 2]; d = [m[0, 0], m[1, 1], m[2, 2], t]; i = int(np.argmax(d)); q = [0.0] * 4
    if i == 3: q = [m[2, 1] - m[1, 2], m[0, 2] - m[2, 0], m[1, 0] - m[0, 1], 1 + t]
    else: j, k = (i + 1) % 3, (i + 2) % 3; q[i] = 1 + m[i, i] - m[j, j] - m[k, k]; q[j] = m[j, i] + m[i, j]; q[k] = m[k, i] + m[i, k]; q[3] = m[k, j] - m[j, k]
    return np.array(q) / np.linalg.norm(q)
def part(q):
    """Studio size, position and turn of one part. Its own axes: X = plan x, Y = plan z, Z = plan y turned (-y), so a wedge stands high at -Z... turned half round to Roblox's high +Z."""
    N = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)     # a Studio part's own axes, in the plan's: X = x, Y = z, Z = -y
    if q["shape"] == "wedge": N = N @ np.diag([-1, 1, -1])      # Roblox wedges are high at +Z, ours at +y
    if q["shape"] == "cyl": N = N @ np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float)   # Roblox cylinders lie along X
    m = A @ q["M"][:3, :3] @ N; s = q["size"]; size = (s[2], s[0], s[1]) if q["shape"] == "cyl" else (s[0], s[2], s[1])
    return size, A @ q["M"][:3, 3], m


LAND = r'''
-- the land: grass columns under the same height function as town.py, the river, and flood(true/false)
local T = workspace.Terrain
local function smooth(u) u = math.clamp(u, 0, 1); return u * u * (3 - 2 * u) end
local function ground(x, y)
  if y <= 22 and x <= 26 then return y < -15 and -7 * smooth((-15 - y) / 4) or 0 end
  if x > 26 and y < 22 then return -7 * smooth((x - 26) / 6) end
  local h = (14 + 14 * math.clamp((x + 70) / 70, 0, 1)) * smooth((y - 22) / 18)
  if x > 26 then h = h * (1 - 0.75 * smooth((x - 26) / 26)) end
  local d = math.sqrt(math.max(-98 - x, 0, x + 34) ^ 2 + math.max(60 - y, 0, y - 114) ^ 2); local k = smooth(1 - d / 9); h = h * (1 - k) + 16 * k
  d = math.sqrt(math.max(math.abs(x) - 12, 0) ^ 2 + math.max(math.abs(y - 60) - 11, 0) ^ 2); k = smooth(1 - d / 7)
  return h * (1 - k) + 28 * k
end
if LANDON then
  T:Clear()
  for x = -178, 118, 4 do
    for y = -118, 170, 4 do
      local h = ground(x, y) - 0.2; T:FillBlock(CFrame.new(-x, (h - 24) / 2, y), Vector3.new(4, h + 24, 4), (y < -13 and x < 30) and Enum.Material.Mud or Enum.Material.Grass)
    end
    if x % 40 == 2 then task.wait() end
  end
  T:SetMaterialColor(Enum.Material.Grass, Color3.fromRGB(82, 142, 62)); T:SetMaterialColor(Enum.Material.Mud, Color3.fromRGB(92, 84, 70))
  T:ReplaceMaterial(Region3.new(Vector3.new(-120, -12, -120), Vector3.new(180, 0, 172)):ExpandToGrid(4), 4, Enum.Material.Air, Enum.Material.Water)
end
'''
HEAD = '''-- Raffle: %s. Written by projects/raffle/studio/export_luau.py from town.py: change town.py, never this file.
-- Run: REC_STUDIO=<id> python scripts/roblox/run_luau.py <this file>   (safe to run again: it replaces its own groups)
local LANDON = %s
local root = workspace:FindFirstChild("RaffleTown") or Instance.new("Model"); root.Name = "RaffleTown"; root.Parent = workspace
local MATS, COLS, NAMES = %s, %s, %s
local FLIP = { box = nil, wedge = 1, cyl = 1, ball = 1 }
local function build(group, list)
  local old = root:FindFirstChild(group); if old then old:Destroy() end
  local m = Instance.new("Model"); m.Name = group; m.WorldPivot = CFrame.new()
  for i, q in list do
    local p = q[1] == 2 and Instance.new("WedgePart") or Instance.new("Part")
    if q[1] == 3 then p.Shape = Enum.PartType.Cylinder elseif q[1] == 4 then p.Shape = Enum.PartType.Ball end
    p.Anchored = true; p.Size = Vector3.new(q[2], q[3], q[4]); p.CFrame = CFrame.new(q[5], q[6], q[7], q[8], q[9], q[10], q[11])
    p.Color = Color3.fromRGB(table.unpack(COLS[q[12]])); p.Material = Enum.Material[MATS[q[13]]]; p.Name = NAMES[q[14]]
    if q[15] and q[15] > 0 then p.Transparency = q[15] end
    if p.Material == Enum.Material.Neon then p.CastShadow = false end
    if q[16] then
      local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 60; g.LightInfluence = 1; g.Parent = p
      local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(0.92, 0.8); t.AnchorPoint = Vector2.new(0.5, 0.5); t.Position = UDim2.fromScale(0.5, 0.5); t.BackgroundTransparency = 1
      t.Text = q[16]; t.TextScaled = true; t.Font = Enum.Font.GothamBlack; t.TextColor3 = Color3.fromRGB(q[17], q[18], q[19]); t.Parent = g
    end
    p.Parent = m; if i %% 400 == 0 then task.wait() end
  end
  m.Parent = root; return #list
end
'''


def write():
    P = town.build().parts; mats = sorted({q["mat"] for q in P}); cols = sorted({tuple(map(int, q["col"])) for q in P}); names = sorted({q["name"] for q in P}); sh = {"box": 1, "wedge": 2, "cyl": 3, "ball": 4}; f = lambda x: ("%.3f" % x).rstrip("0").rstrip(".").replace("-0", "-0") or "0"
    groups = {}
    for q in P:
        s, p, m = part(q); r = [str(sh[q["shape"]])] + [f(max(x, 0.05)) for x in s] + [f(x) for x in p] + ["%.5g" % x for x in quat(m)] + [str(cols.index(tuple(map(int, q["col"]))) + 1), str(mats.index(q["mat"]) + 1), str(names.index(q["name"]) + 1)]
        if q["tr"] or q["text"]: r.append(f(q["tr"]))
        if q["text"]: r += ['"%s"' % q["text"][0]] + [str(c) for c in q["text"][1]]
        groups.setdefault(q["group"], []).append("{" + ",".join(r) + "}")
    lua = lambda L: "{" + ",".join('"%s"' % x if isinstance(x, str) else "{%d,%d,%d}" % x for x in L) + "}"; size = {}
    for name, gs, land in (("town_street", ("street", "older", "rooflife"), True), ("town_hill", ("hill", "square", "stage", "bunting"), False), ("town_kitchen", ("kitchen", "table", "kitchenout"), False)):
        src = HEAD % ("the sets " + ", ".join(gs), "true" if land else "false", lua(mats), lua(cols), lua(names)) + "local n = 0\n" + "".join(f'n = n + build("{g}", {{\n' + ",\n".join(groups[g]) + "\n})\n" for g in gs) + (LAND if land else "") + 'return n .. " parts"\n'
        src = src.replace('local FLIP = { box = nil, wedge = 1, cyl = 1, ball = 1 }\n', ''); open(os.path.join(here, name + ".luau"), "w", encoding="utf-8", newline="\n").write(src); size[name] = len(src)
    d = data(); json.dump(d, open(os.path.join(here, "shots_data.json"), "w"), separators=(",", ":")); return len(P), size, os.path.getsize(os.path.join(here, "shots_data.json"))


if __name__ == "__main__": print(*write())
