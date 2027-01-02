"""Flicker between meshes (flicker.py sees only block parts): the same view from three lenses .008 studs apart. Same-place faces swap at random, everything else stays. mesh_flicker.py <SET> <view> ...  PASS under .15% of pixels. First a control: two plates of different turn in one plane must FAIL, or the test is worth nothing."""
import io, sys, time, numpy as np; from pathlib import Path; V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find; from PIL import Image
src = (D / "place_views.luau").read_text(encoding="utf8"); N = sys.argv[1]; s = find("f-class"); s.timeout = 15; bad = 0
for v in ([sys.argv[2] + "!"] + sys.argv[2:]):
    ctl = v[-1] == "!"; s.luau(src.replace("@SET@", N).replace("@VIEW@", v.strip("!"))); ctl and s.luau('local c=workspace.CurrentCamera.CFrame for i=1,2 do local p=Instance.new("Part") p.Name="FLCTL" p.Anchored=true p.Size=Vector3.new(6,6,.2) p.Color=i==1 and Color3.new(1,1,1) or Color3.new(0,0,0) p.CFrame=c*CFrame.new(0,0,-9)*CFrame.Angles(.3,.5,0)*CFrame.new(i==2 and .37 or 0,i==2 and .21 or 0,0)*CFrame.Angles(0,0,i==2 and .4 or 0) p.Parent=workspace end return 1'); time.sleep(2.5); F = []
    for k in range(3): k and s.luau("local c=workspace.CurrentCamera c.CFrame*=CFrame.new(.008,.006,0) return 1"); time.sleep(.5); F.append(np.asarray(Image.open(io.BytesIO(s.capture("fl"))).convert("L"), np.int16))
    lo = lambda a: np.min([np.roll(a, q, (0, 1)) for q in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))], 0); hi = lambda a: -lo(-a); d = np.maximum(lo(F[1]) - hi(F[0]), lo(F[0]) - hi(F[1])); e = np.maximum(lo(F[2]) - hi(F[1]), lo(F[1]) - hi(F[2])); m = np.maximum(d, e) > 22; p = m.mean() * 100; ctl and s.luau('for _,x in workspace:GetChildren() do if x.Name=="FLCTL" then x:Destroy() end end return 1')
    if ctl: print("control", f"{p:.3f}%", "caught" if p > .15 else "NOT CAUGHT: test is blind", flush=True); blind = p <= .15; continue
    bad += p > .15 or blind
    Image.fromarray((m * 255).astype("u1")).save(V / f"out/f-class/places/{N}_{v}_flick.png"); print(N, v, f"{p:.3f}%", "FAIL" if p > .15 else "PASS", flush=True)
s.close(); print("RESULT:", "FAIL" if bad else "PASS")
