"""How deep is one person inside another? Steps through every frame of a shot in Studio and measures it.   contact.py <tag> s24 s91 ...   -> table, and out/asleep-first/detail/contact_<tag>.json
scripts/roblox/overlap_check.py lets two heads overlap a little; this one gives studs. Depth = how far one would have to move to be clear of the other; a gap is how far apart they are.
  body: head, torso, arms and legs against the other person's, exact (heads by their real rounded shape)      mitten, hair, cape, animal: their surface points inside the other person's body
  own: cape, mitten or arm inside that person's own head      not measured: mitten against mitten, hair against hair, anything against the set      contact.py --self runs the self-check (no Studio)"""
import base64, itertools, json, re, struct, sys; from pathlib import Path
import numpy as np
V = Path(__file__).resolve().parents[3]; D = V / "projects/asleep-first/studio"; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
# a Roblox head turned on its axis: height, radius, as shares of (part depth x mesh scale), measured on a black outline of the real head
RING = np.array([(.474, .216), (.435, .357), (.395, .408), (.355, .435), (.317, .455), (.277, .464), (.2, .471), (0, .471)]); RING = np.vstack([RING, RING[::-1] * [-1, 1]])
i = np.arange(1200) + .5; DIRS = np.stack([np.cos(np.pi * (1 + 5 ** .5) * i) * np.sin(np.arccos(1 - 2 * i / 1200)), np.sin(np.pi * (1 + 5 ** .5) * i) * np.sin(np.arccos(1 - 2 * i / 1200)), 1 - 2 * i / 1200], 1)
class Part:                                                                    # c centre, R axes as columns, h half size, or s for a head
    def __init__(p, cf, size, s=None): p.c = np.array(cf[:3]); p.R = np.array(cf[3:]).reshape(3, 3); p.h = np.array(size) / 2; p.s = s
    def sup(p, d):                                                             # farthest reach along each direction
        q = d @ p.R
        if p.s: a = q[:, 1:2]; return d @ p.c + (RING[:, 0] * p.s * a + RING[:, 1] * p.s * np.sqrt(np.maximum(0, 1 - a * a))).max(1)
        return d @ p.c + np.abs(q) @ p.h
    def inside(p, x):                                                          # depth of points under this part's surface, negative = outside
        q = (x - p.c) @ p.R
        if not p.s: return (p.h - np.abs(q)).min(1)
        r, y = np.hypot(q[:, 0], q[:, 2]) / p.s, np.abs(q[:, 1]) / p.s; e = RING[7::-1]; best = .474 - y
        for (y0, r0), (y1, r1) in zip(e[:-1], e[1:]): n = np.array([y1 - y0, r0 - r1]); n = n / np.hypot(*n); best = np.minimum(best, -((r - r0) * n[0] + (y - y0) * n[1]))
        return best * p.s
def gap(A, B, rng=np.random.default_rng(1)):                                   # + apart, - one inside the other: the best direction to part them along
    if np.linalg.norm(A.c - B.c) > 5: return 9.
    f = lambda d: -A.sup(d) - B.sup(-d); X = [DIRS]
    if not A.s and not B.s: e = np.cross(A.R.T[:, None], B.R.T[None]).reshape(-1, 3); e = e[np.linalg.norm(e, axis=1) > 1e-3]; X += [e / np.linalg.norm(e, axis=1, keepdims=True)]
    e = np.vstack([A.R.T, B.R.T, *X[1:]]); X = np.vstack([DIRS, e, -e]); g = f(X)
    if g.max() > .8: return float(g.max())
    X, g = X[np.argsort(-g)[:8]], np.sort(g)[::-1][:8]
    for w in .06, .02, .007, .002, .0006:
        for _ in range(3): Y = np.vstack([X, np.repeat(X, 24, 0) + rng.normal(0, w, (24 * len(X), 3))]); Y /= np.linalg.norm(Y, axis=1, keepdims=True); g = f(Y); o = np.argsort(-g)[:8]; X, g = Y[o], g[o]
    return float(g[0])
def selftest():
    I = [1, 0, 0, 0, 1, 0, 0, 0, 1]; a = Part([0, 0, 0] + I, (2, 2, 1)); t = np.radians(45); r = [np.cos(t), 0, np.sin(t), 0, 1, 0, -np.sin(t), 0, np.cos(t)]
    ok = lambda x, y: (_ for _ in ()).throw(AssertionError((x, y))) if abs(x - y) > .004 else None
    ok(gap(a, Part([1.7, 0, 0] + I, (1, 2, 1))), .2); ok(gap(a, Part([1.2, 0, 0] + I, (1, 2, 1))), -.3); ok(gap(a, Part([1.6, 0, 0] + r, (1, 2, 1))), .6 - .5 ** .5)
    h = lambda x: Part([x, 0, 0] + I, (2, 1, 1), 1.); ok(gap(h(0), h(.992)), .05); ok(gap(h(0), h(.842)), -.1); ok(h(0).inside(np.array([[.371, 0, 0], [0, .574, 0]])).round(3).tolist()[0], .1); ok(h(0).inside(np.array([[0, .574, 0]]))[0], -.1); print("self-check ok")
def meshes(name):                                                              # surface points of a library model, in its part's own frame at size 1
    M = {}; J = json.load(open(V / f"library/props/{name}/{name}.json"))
    for ob, L in J.items():
        for q in L: b = np.frombuffer(base64.b64decode(q["b64"])[:q["vn"] * 12], np.uint8).reshape(-1, 12); v = b[:, :6].copy().view("<u2") * np.array(q["k"]) + q["lo"] - np.array(q["mid"]); M[f"{ob}_{q['mat']}"] = (v, np.array(q["mid"]), np.ptp(v, 0))
    return M
def thin(v, g): return v[np.unique(np.round(v / g).astype(int), axis=0, return_index=True)[1]]
SETUP = r'''_G.P={} for _,n in {%s} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1'''
HAIR = r'''local p=game:GetService("AssetService"):CreateMeshPartAsync(Content.fromUri("%s"),{CollisionFidelity=Enum.CollisionFidelity.PreciseConvexDecomposition}) p.Anchored=true p.CFrame=CFrame.new(3000,500,0) p.Parent=workspace
local P=RaycastParams.new() P.FilterType=Enum.RaycastFilterType.Include P.FilterDescendantsInstances={p} local S,o,N=p.Size,{},34 local X={Vector3.xAxis,Vector3.yAxis,Vector3.zAxis}
for a=1,3 do local u,v,w=X[a%%3+1],X[(a+1)%%3+1],X[a] for i=1,N do for j=1,N do for s=-1,1,2 do local q=(u*((i-.5)/N-.5)+v*((j-.5)/N-.5)+w*s)*S local h=workspace:Raycast(p.Position+q,-w*s*S*2,P) if h then local l=(h.Position-p.Position)/S o[#o+1]=string.format("%%.4f,%%.4f,%%.4f",l.X,l.Y,l.Z) end end end end end p:Destroy() return table.concat(o,";")'''
DUMP = r'''local o={} local function cf(c) local t={c:GetComponents()} for i=1,12 do t[i]=string.format("%%.4f",t[i]) end return table.concat(t,",") end local function v3(v) return string.format("%%.4f,%%.4f,%%.4f",v.X,v.Y,v.Z) end
for f=%d,%d do _G.P["%s"].pose("%s",f/30) o[#o+1]="F|"..f for _,r in workspace.Actors:GetChildren() do if r:FindFirstChild("Head") then
 for _,n in {"Head","Torso","Left Arm","Right Arm","Left Leg","Right Leg"} do local p=r[n] local m=p:FindFirstChildOfClass("SpecialMesh") o[#o+1]="P|"..r.Name.."|"..n.."|"..cf(p.CFrame).."|"..v3(p.Size).."|"..(n=="Head" and m.Scale.Z*p.Size.Z or 0) end
 for _,p in r:GetChildren() do if p.Name=="Mitten" then o[#o+1]="M|"..r.Name.."|"..v3(p:GetAttribute("Mid")).."|"..cf(p.CFrame).."|"..v3(p.Size) elseif p:IsA("Accessory") and p:FindFirstChild("Handle") and p.Handle:IsA("MeshPart") and p.Handle.Transparency<1 then o[#o+1]="H|"..r.Name.."|"..p.Handle.MeshId.."|"..cf(p.Handle.CFrame).."|"..v3(p.Handle.Size)
 elseif p.Name=="Cape" then local e=p.MeshContent.Object local t={} for _,i in e:GetVertices() do local q=e:GetPosition(i) if q.Magnitude<14 then t[#t+1]=v3(p.CFrame*q) end end o[#o+1]="C|"..r.Name.."|"..table.concat(t,",") end end end end
 for _,p in workspace.ShotProps:GetChildren() do if p:IsA("MeshPart") and p.Name:match("^(%%a+)_") and ({lion=1,shark=1,bird=1})[p.Name:match("^(%%a+)_")] then o[#o+1]="A|"..p.Name.."|"..cf(p.CFrame).."|"..v3(p.Size) end end end return table.concat(o,"\n")'''
def big(s, code):                                                              # Studio cuts a long answer off: keep it there, fetch it in pieces
    n = int(s.luau("_G.OUT=(function() " + code + " end)() return #_G.OUT")); return "".join(s.luau(f"return '<'.._G.OUT:sub({i + 1},{i + 60000})..'>'").strip()[1:-1] for i in range(0, n, 60000))
nums = lambda s: [float(x) for x in s.split(",")]
def cloud(cf, pts): return pts @ np.array(cf[3:]).reshape(3, 3).T + np.array(cf[:3])
def measure(text, lib):                                                        # one shot's dump -> {kind: [deepest, frame, what]} and the closest the two heads come
    W, near, F = {}, [9., 0], []
    for l in text.splitlines(): F.append((int(l[2:]), [])) if l[:2] == "F|" else F[-1][1].append(l.split("|"))
    def put(k, d, f, what):
        if d > W.get(k, (-9, 0, ""))[0]: W[k] = (round(float(d), 3), f, what)
    heads = {}
    for f, L in F:
        P, pts = {}, []
        for q in L:
            if q[0] == "P": P.setdefault(q[1], {})[q[2]] = Part(nums(q[3]), nums(q[4]), float(q[5]) or None)
            elif q[0] == "C": pts.append(("cape", q[1], np.array(nums(q[2])).reshape(-1, 3)))
            elif q[0] == "H": pts.append(("hair", q[1], cloud(nums(q[3]), lib["hair"][q[2]] * nums(q[4]))))
            elif q[0] == "M":
                mid = np.array(nums(q[2])); n = min(lib["mitten"], key=lambda n: np.abs(lib["mitten"][n][1] - mid).sum()); v, _, sz = lib["mitten"][n]; k = nums(q[4])[1] / sz[1]; pts.append(("mitten", q[1], cloud(nums(q[3]), v * k)))
            elif q[0] == "A": a = q[1].split("_")[0]; v, _, sz = lib[a][q[1]]; pts.append(("animal", q[1], cloud(nums(q[2]), v * nums(q[3])[1] / sz[1])))
        for a, b in itertools.combinations(P, 2):
            for m, n in itertools.product(P[a], P[b]):
                g = gap(P[a][m], P[b][n]); put("body", -g, f, f"{a} {m} / {b} {n}")
                if m == n == "Head": put("heads", -g, f, f"{a} / {b}"); heads.setdefault(f, g); near = [round(g, 3), f] if g < near[0] else near
        for k, a, x in pts:
            for b in P:
                for n, p in P[b].items():
                    if a == b and not (n == "Head" and k in ("cape", "mitten")): continue
                    put("own" if a == b else k, p.inside(x).max(), f, f"{a}'s {k} / {b} {n}")
        for a in P:
            for n in "Left Arm", "Right Arm": put("own", -gap(P[a][n], P[a]["Head"]), f, f"{a}'s {n} / own head")
    return dict(worst=W, near=near, heads=[round(heads[f], 3) for f in sorted(heads)])
def main():
    from push import find; from scenes import MODS, SCENES, LEN, src
    tag, shots = sys.argv[1], sys.argv[2:]; O = V / "out/asleep-first/detail"; s = find("asleep-first"); s.timeout = 300; R = {}
    for n in MODS: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{src(n)}]=====] m.Parent=S return 1')
    s.luau(SETUP % ",".join(f"'{n}'" for n in SCENES)); lib = {"hair": {}}
    for n in "mitten", "lion", "shark", "bird": lib[n] = {k: (thin(v, .03), m, z) for k, (v, m, z) in meshes(n).items()}
    try:
        for x in shots:
            T = "\n".join(big(s, DUMP % (a, min(a + 19, LEN[x] - 1), x, x)) for a in range(0, LEN[x], 20))
            for h in set(re.findall(r"^H\|[^|]*\|([^|]*)", T, re.M)) - set(lib["hair"]): lib["hair"][h] = np.array([nums(q) for q in big(s, HAIR % h).split(";")])
            r = R[x] = measure(T, lib); print(x, "heads", "%+.3f at %d" % tuple(r["near"]) if r["heads"] else "-", "|", " | ".join(f"{k} {v[0]:.2f} f{v[1]} {v[2]}" for k, v in sorted(r["worst"].items()) if (v[0] > .005 or k == "mitten") and k != "heads"), flush=True)
    finally: s.close()
    f = O / f"contact_{tag}.json"; R = {**(json.loads(f.read_text()) if f.exists() else {}), **R}; f.write_text(json.dumps(R))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["--self"] else main()
