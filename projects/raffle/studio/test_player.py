"""Raffle: runs player.lua (the file Studio will run) in the Lua engine that ships with OBS, on a pretend R6 rig, and compares
every body, prop and camera of all 32 shots with shots.py. Also reads the exported set scripts and checks every part.
usage: test_player.py   (needs C:/Program Files/obs-studio; no Studio)"""
import ctypes as C, json, os, re, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import shots, town, export_luau as X
export = X.write(); rd = lambda n: open(os.path.join(here, n), encoding="utf-8").read()
D = r"C:/Program Files/obs-studio/bin/64bit"; os.add_dll_directory(D); L = C.CDLL(D + "/lua51.dll"); P = C.c_void_p
for n, r, a in (("luaL_newstate", P, []), ("luaL_openlibs", None, [P]), ("luaL_loadbuffer", C.c_int, [P, C.c_char_p, C.c_size_t, C.c_char_p]), ("lua_pcall", C.c_int, [P, C.c_int, C.c_int, C.c_int]), ("lua_tolstring", C.c_char_p, [P, C.c_int, P])): f = getattr(L, n); f.restype, f.argtypes = r, a
st = L.luaL_newstate(); L.luaL_openlibs(st)
def run(src, name):
    b = src.encode(); e = L.luaL_loadbuffer(st, b, len(b), name.encode()) or L.lua_pcall(st, 0, 1, 0); r = L.lua_tolstring(st, -1, None)
    if e: sys.exit(f"LUA ERROR in {name}: {r.decode()}")
    return (r or b"").decode()
MOCK = r'''
local VM, CM = {}, {}
local function V(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, VM) end
VM.__add = function(a, b) return V(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end; VM.__sub = function(a, b) return V(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
VM.__mul = function(a, b) if type(b) == "number" then return V(a.X * b, a.Y * b, a.Z * b) end; return V(a * b.X, a * b.Y, a * b.Z) end
Vector3 = { new = V }; CFrame = {}
local function mk(p, r) return setmetatable({ Position = p, r = r }, CM) end
local function rot(r, v) return V(r[1] * v.X + r[2] * v.Y + r[3] * v.Z, r[4] * v.X + r[5] * v.Y + r[6] * v.Z, r[7] * v.X + r[8] * v.Y + r[9] * v.Z) end
local function mm(a, b) local o = {}; for i = 0, 2 do for j = 1, 3 do o[i * 3 + j] = a[i * 3 + 1] * b[j] + a[i * 3 + 2] * b[3 + j] + a[i * 3 + 3] * b[6 + j] end end; return o end
CM.__mul = function(a, b) if getmetatable(b) == VM then return rot(a.r, b) + a.Position end; return mk(rot(a.r, b.Position) + a.Position, mm(a.r, b.r)) end
CM.__sub = function(a, v) return mk(a.Position - v, a.r) end; CM.__add = function(a, v) return mk(a.Position + v, a.r) end
CM.__index = { Inverse = function(a) local r = a.r; local t = { r[1], r[4], r[7], r[2], r[5], r[8], r[3], r[6], r[9] }; return mk(rot(t, a.Position) * -1, t) end, VectorToWorldSpace = function(a, v) return rot(a.r, v) end }
function CFrame.new(x, y, z, qx, qy, qz, qw)
  if type(x) == "table" then return mk(x, { 1, 0, 0, 0, 1, 0, 0, 0, 1 }) end
  if qx then local n = math.sqrt(qx * qx + qy * qy + qz * qz + qw * qw); qx, qy, qz, qw = qx / n, qy / n, qz / n, qw / n
    return mk(V(x, y, z), { 1 - 2 * (qy * qy + qz * qz), 2 * (qx * qy - qz * qw), 2 * (qx * qz + qy * qw), 2 * (qx * qy + qz * qw), 1 - 2 * (qx * qx + qz * qz), 2 * (qy * qz - qx * qw), 2 * (qx * qz - qy * qw), 2 * (qy * qz + qx * qw), 1 - 2 * (qx * qx + qy * qy) }) end
  return mk(V(x, y, z), { 1, 0, 0, 0, 1, 0, 0, 0, 1 })
end
function CFrame.fromMatrix(p, a, b, c) return mk(p, { a.X, b.X, c.X, a.Y, b.Y, c.Y, a.Z, b.Z, c.Z }) end
function CFrame.Angles(a, b, c) local s, k = math.sin, math.cos
  return mk(V(), mm(mm({ 1, 0, 0, 0, k(a), -s(a), 0, s(a), k(a) }, { k(b), 0, s(b), 0, 1, 0, -s(b), 0, k(b) }), { k(c), -s(c), 0, s(c), k(c), 0, 0, 0, 1 })) end
local RR, RS, RL = { -1, 0, 0, 0, 0, 1, 0, 1, 0 }, { 0, 0, 1, 0, 1, 0, -1, 0, 0 }, { 0, 0, -1, 0, 1, 0, 1, 0, 0 }
function RIG(s)
  local j = {}; local function m(n, a, b, r) j[n] = { C0 = mk(V(a[1] * s, a[2] * s, 0), r), C1 = mk(V(b[1] * s, b[2] * s, 0), r), at = {}, GetAttribute = function(q, k) return q.at[k] end, SetAttribute = function(q, k, v) q.at[k] = v end } end
  m("RootJoint", { 0, 0 }, { 0, 0 }, RR); m("Neck", { 0, 1 }, { 0, -0.5 }, RR); m("Right Shoulder", { 1, 0.5 }, { -0.5, 0.5 }, RS); m("Left Shoulder", { -1, 0.5 }, { 0.5, 0.5 }, RL); m("Right Hip", { 1, -1 }, { 0.5, 1 }, RS); m("Left Hip", { -1, -1 }, { -0.5, 1 }, RL)
  local r = { PivotTo = function(q, c) q.root = c end }; r.Torso = { FindFirstChild = function(_, n) return n ~= "RootJoint" and j[n] or nil end }; r.HumanoidRootPart = { FindFirstChild = function(_, n) return j[n] end }
  function r.parts() local o = {}; o.torso = r.root * j.RootJoint.C0 * j.RootJoint.C1:Inverse(); for k, n in pairs({ head = "Neck", armR = "Right Shoulder", armL = "Left Shoulder", legR = "Right Hip", legL = "Left Hip" }) do o[k] = o.torso * j[n].C0 * j[n].C1:Inverse() end; return o end
  return r
end
function STR(c) local r, p = c.r, c.Position; return string.format(string.rep("%.5f ", 12), p.X, p.Y, p.Z, unpack(r)) end
'''
def lua(x):
    if isinstance(x, dict): return "{" + ",".join(f'["{k}"]={lua(v)}' for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple)): return "{" + ",".join(map(lua, x)) + "}"
    return {True: "true", False: "false", None: "nil"}[x] if x is None or isinstance(x, bool) else json.dumps(x)
run(MOCK, "mock"); run("PL = (function() " + rd("player.lua") + "\nend)()", "player.lua"); run("DATA = " + lua(X.data()), "data")
US = (0.0, 0.11, 0.37, 0.5, 0.68, 0.93, 1.0)
out = run(r'''local o = {}
for i, s in ipairs(DATA.shots) do local d = (DATA.shots[i + 1] and DATA.shots[i + 1].t0 or DATA.END) - s.t0
  for _, u in ipairs({ %s }) do local t = u * d; local B, sc = {}, {}
    for _, a in ipairs(s.actors) do local r = RIG(a.scale); PL.pose(r, PL.channels(a, u, t, DATA.GAIT), a.scale); B[a.who] = r.parts(); sc[a.who] = a.scale; for k, c in pairs(B[a.who]) do o[#o + 1] = s.n .. " " .. u .. " A " .. a.who .. "." .. k .. " " .. STR(c) end end
    local mv = PL.camera(s.cam); local k = PL.ease(u); local p, l = mv.p0 + (mv.p1 - mv.p0) * k, mv.l0 + (mv.l1 - mv.l0) * k; o[#o + 1] = s.n .. " " .. u .. " C cam " .. string.format("%%.5f %%.5f %%.5f %%.5f %%.5f %%.5f", p.X, p.Y, p.Z, l.X, l.Y, l.Z)
    local lens = { -p.X, p.Z, p.Y }
    for n, q in ipairs(s.props) do local d2 = PL.prop(q, u, t, lens, function(w, side) return PL.hand(B[w]["arm" .. side], sc[w]) end, function(w) return PL.plan(B[w].torso):VectorToWorldSpace(Vector3.new(0, 1, 0)) end, DATA.HAND)
      o[#o + 1] = s.n .. " " .. u .. " P " .. n .. "." .. q.name .. " " .. STR(PL.world(d2.M)); for k, v in pairs(d2.turns) do o[#o + 1] = s.n .. " " .. u .. " T " .. n .. "." .. k .. " " .. string.format("%%.5f", v) end
      if d2.card then o[#o + 1] = s.n .. " " .. u .. " K " .. n .. ".card " .. STR(PL.world(d2.card)) .. string.format("%%.5f", d2.size) end end
  end end
return table.concat(o, "\n")''' % ",".join(map(str, US)), "compare")
W = np.eye(4); W[:3, :3] = X.A; Ni = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]); wd = lambda M: W @ M @ Ni
want = {}; tt = shots.times()
for s in shots.S:
    i = s["n"]; d = round(tt[i], 3) - round(tt[i - 1], 3)
    for u in US:
        t = u * d; B = {}; key = f"{i} {u:g} "
        for a in s["actors"]:
            B[a["who"]] = b = shots.body(a, u, t)
            for k in ("torso", "head", "armR", "armL", "legR", "legL"):
                M = shots.unit(b[k])
                if k == "head": M = M @ town.T(0, 0, -0.1 * a["scale"])                    # the plan draws the head 0.6 up, the rig 0.5
                want[key + f"A {a['who']}.{k}"] = wd(M)
        c = s["cam"]; e = shots.ease(u); p0, l0 = np.array(c["lens"], float), np.array(c["aim"], float); p = p0 + (l0 - p0) * c["push"] * e + np.array(c["slide"], float) * e; want[key + "C cam"] = X.A @ p
        for n, q in enumerate(shots.props_at(s, u, t, B, p), 1):
            want[key + f"P {n}.{q['name']}"] = wd(shots.unit(q["M"])); [want.__setitem__(key + f"T {n}.{k}", v) for k, v in q["turns"].items()]
            if "card" in q: want[key + f"K {n}.card"] = wd(q["card"])
bad, worst, seen = [], 0, 0
for l in out.split("\n"):
    f = l.split(); key = " ".join((f[0], f"{float(f[1]):g}", f[2], f[3])); w = want.pop(key, None); g = np.array(list(map(float, f[4:]))); seen += 1
    if w is None: bad.append(key + " not in the plan"); continue
    if f[2] == "T": e = abs(g[0] - w)
    elif f[2] == "C": e = abs(g[:3] - w).max()
    else: e = max(abs(g[:3] - w[:3, 3]).max(), abs(g[3:12] - w[:3, :3].reshape(-1)).max())
    worst = max(worst, e if e < 0.02 else 0)
    if e >= 0.02: bad.append(f"{key} off by {e:.3f}")
print("compared", seen, "places; off:", len(bad), "missing:", len(want), "largest accepted difference", round(worst, 4)); print("\n".join(bad[:12] + list(want)[:5]))
# the exported set scripts: they parse, and every part lands where town.py says
PARTS = town.build().parts; tot = 0; fails = 0; order = {}
for q in PARTS: order.setdefault(q["group"], []).append(q)
for fn in ("town_street", "town_hill", "town_kitchen"):
    src = rd(fn + ".luau").replace("for i, q in list do", "for i, q in ipairs(list) do")
    e = L.luaL_loadbuffer(st, src.encode(), len(src.encode()), fn.encode())
    if e: print("SYNTAX", fn, L.lua_tolstring(st, -1, None).decode()); fails += 1
    for g, body in re.findall(r'build\("(\w+)", \{\n(.*?)\n\}\)', src, re.S):
        rows = run("local o = {}; for i, q in ipairs({" + body + "}) do local c = CFrame.new(q[5], q[6], q[7], q[8], q[9], q[10], q[11]); local s = Vector3.new(q[2], q[3], q[4]); local a, b = c * (s * 0.5), c * Vector3.new(0, s.Y / 2, s.Z / 2); o[i] = string.format('%.3f %.3f %.3f %.3f %.3f %.3f', a.X, a.Y, a.Z, b.X, b.Y, b.Z) end; return table.concat(o, '\\n')", g).split("\n")
        for r, q in zip(rows, order[g]):
            r = np.array(list(map(float, r.split()))); s = np.maximum(np.array(q["size"]), 0.05) / 2; tot += 1
            corner = {"box": (1, -1, 1), "wedge": (-1, 1, 1), "ball": (1, -1, 1), "cyl": None}[q["shape"]]
            if corner: e = abs(X.A @ (q["M"] @ np.append(s * corner, 1))[:3] - r[:3]).max()
            else: e = 0 if abs(np.linalg.norm(r[:3] - X.A @ q["M"][:3, 3]) - np.linalg.norm(s)) < 0.02 else 1
            if e > 0.03: fails += 1; print("part", g, q["name"], round(e, 3)) if fails < 6 else None
print("set parts checked", tot, "of", len(PARTS), "wrong", fails); print("RESULT", "PASS" if not bad and not want and not fails and tot == len(PARTS) else "FAIL")
