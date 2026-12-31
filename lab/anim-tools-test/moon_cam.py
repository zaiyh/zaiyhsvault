"""moon_cam.py few|copy <new Moon file name>: the three camera moves on one Moon timeline (270 frames, cuts at 90 and 180), read back frame by frame.
few  = the same framings at a few frames, Moon's easing between them -> ServerStorage.CapeClips.cam3 (shots m1-m3)
copy = the code camera keyed on every frame: does Moon give the same picture back?"""
import sys, json; from pathlib import Path; V = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(V / "out/tools"), str(V / "library/mesh")]; from moon import Moon; from push import find
E = lambda t, d="InOut": {"type": t, "direction": d}; LIN = {"type": "Linear"}
FEW = {1: [(0, LIN), (30, LIN), (60, LIN), (89, LIN)], 2: [(0, LIN), (89, LIN)], 3: [(0, LIN), (51, E("Quad", "Out")), (55, E("Quad", "Out")), (64, E("Quad", "In")), (89, LIN)]}
s = find("scaredy-cat"); s.timeout = 40
code = json.loads(s.luau('local D={} for i=1,3 do for f=0,89 do local cf,v=_G.CT.CAM["k"..i](f/30) local x,y,z=cf:ToEulerAnglesXYZ() table.insert(D,{v,cf.X,cf.Y,cf.Z,math.deg(x),math.deg(y),math.deg(z)}) end end return game.HttpService:JSONEncode(D)')); s.close()
P = [(f + 90 * (i - 1), e) for i, L in FEW.items() for f, e in L] if sys.argv[1] == "few" else [(f, LIN) for f in range(270)]; ks = []
for f, e in P: v = code[f]; ks += [{"item": "camera", "property": "CFrame", "frame": f, "value": {"position": v[1:4], "rotation": v[4:]}, "ease": e}, {"item": "camera", "property": "FieldOfView", "frame": f, "value": v[0], "ease": e}]
m = Moon(); m("moon_open_file", {"name": sys.argv[2], "create": True, "discard_changes": True}); m("moon_settings", {"fps": 30, "length": 270}); print(str(m("moon_add_items", {"items": [{"path": "camera"}]}))[:120])
for i in range(0, len(ks), 60): r = m("moon_set_keyframes", {"keyframes": ks[i:i + 60]})
print(len(P), "camera keys;", str(r)[:120]); m("moon_save"); m.close()
s = find("scaredy-cat"); s.timeout = 60; n = "cam3" if sys.argv[1] == "few" else "camcopy"
print(s.luau('''local LS=_G.MoonGlobal.Windows.MoonAnimator.g_e.LayerSystem local c=workspace.CurrentCamera local K={} for i=0,269 do LS:SetSliderFrame(i) K[i+1]={c.FieldOfView,c.CFrame:GetComponents()} end LS:SetSliderFrame(0)
local SS=game.ServerStorage local f=SS:FindFirstChild("CapeClips") or Instance.new("Folder") f.Name="CapeClips" f.Parent=SS local x=f:FindFirstChild("%s") or Instance.new("StringValue") x.Name="%s" x.Value=game.HttpService:JSONEncode(K) x.Parent=f
local out={} for i=1,3 do local dp,da,df,vs=0,0,0,{} local pv for f=0,89 do local k=K[(i-1)*90+f+1] local cf=CFrame.new(table.unpack(k,2)) local a,v=_G.CT.CAM["k"..i](f/30) dp=math.max(dp,(cf.Position-a.Position).Magnitude) local _,g=cf:ToObjectSpace(a):ToAxisAngle() da=math.max(da,math.deg(math.abs(g))) df=math.max(df,math.abs(k[1]-v)) end
local function rough(at) local w,l=0,nil for f=1,88 do local q=(at(f+1)-2*at(f)+at(f-1)).Magnitude w=math.max(w,q) end return w end
out[i]=string.format("move %%d: furthest from the code camera %%.3f studs, %%.3f deg, lens %%.3f | sharpest change of speed: Moon %%.3f, code %%.3f",i,dp,da,df,rough(function(f) return Vector3.new(table.unpack(K[(i-1)*90+f+1],2,4)) end),rough(function(f) return _G.CT.CAM["k"..i](f/30).Position end)) end return table.concat(out,"\\n")''' % (n, n))); s.close()
