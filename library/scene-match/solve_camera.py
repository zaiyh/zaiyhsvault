"""Works out where a reference shot's camera stood, from things in it whose real size is known.
  python solve_camera.py points.json      python solve_camera.py --test
points.json: {"size":[360,640], "fov":60, "points":[[x,y,z, px,py], ...]}   (4+ points not all on one plane, or 6+ on a plane)
World axes: x right, y up, z toward the viewer, in studs. px,py = pixels from the top left. A standard R6 body lying or standing
(torso 2x2x1, limbs 1x2x1, head about 1.25) is the usual ruler; a bed, crib or door frame works once one side is known.
Prints x,y,z,yaw,pitch,roll,fov (radians) and the error in pixels. In Roblox:
  origin * CFrame.new(x,y,z) * CFrame.Angles(0,-yaw,0) * CFrame.Angles(pitch,0,0) * CFrame.Angles(0,0,roll),  FieldOfView = math.deg(fov)
Trust it under about 1% of the frame height. With 3 points the error is 0 and means nothing. numpy only."""
import json, sys
import numpy as np

def basis(yaw, pitch, roll):
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    look = np.array([sy*cp, sp, -cy*cp]); r = np.array([cy, 0, sy]); u = np.cross(r, look); c, s = np.cos(roll), np.sin(roll)
    return r*c + u*s, u*c - r*s, look

def project(cam, P, size):
    w, h = size; r, u, l = basis(*cam[3:6]); d = np.asarray(P, float) - cam[:3]; z = np.maximum(d@l, 1e-2); f = .5/np.tan(cam[6]/2)
    return np.c_[w/2 + h*f*(d@r)/z, h/2 - h*f*(d@u)/z]

def least_squares(fun, s, f_scale, steps=120):
    """Levenberg-Marquardt that lets one badly read point be wrong."""
    def rob(r): z = (r/f_scale)**2; return f_scale**2*((1+z)**.5-1).sum()
    x = np.array(s, float); lam = 1e-2; r = fun(x); c = rob(r)
    for _ in range(steps):
        w = 1/(1+(r/f_scale)**2)**.25; J = np.empty((len(r), len(x)))
        for i in range(len(x)):
            h = 1e-5*max(1, abs(x[i])); y = x.copy(); y[i] += h; J[:, i] = (fun(y)-r)/h
        Jw = J*w[:, None]; A = Jw.T@Jw; g = Jw.T@(r*w); ok = False
        for _ in range(8):
            try: d = np.linalg.solve(A + lam*np.diag(np.diag(A)+1e-9), -g)
            except np.linalg.LinAlgError: lam *= 10; continue
            r2 = fun(x+d); c2 = rob(r2)
            if np.isfinite(c2) and c2 < c: ok = True; break
            lam *= 5
        if not ok: break
        done = c-c2 < 1e-7*c; x, r, c, lam = x+d, r2, c2, max(lam/5, 1e-9)
        if done: break
    return x, c

def solve(points, size, fov=60, start=None, tries=60, seed=1):
    a = np.array(points, float); P, Q = a[:, :3], a[:, 3:5]; mid = P.mean(0); span = max(np.ptp(P, axis=0).max(), 1); rng = np.random.default_rng(seed)
    f0 = np.radians(fov); best = None; scale = max(size[1]*.006, 1)
    fun = lambda c: np.r_[(project(c, P, size)-Q).ravel(), size[1]*.02*(c[6]-f0), size[1]*.004*c[5]]   # weak pull: sensible lens, little roll
    for i in range(tries):
        if start is not None and i == 0: s = np.array(start, float)
        else:
            yaw, el, dist = rng.uniform(-np.pi, np.pi), rng.uniform(.05, 1.2), span*rng.uniform(1, 3)
            s = np.r_[mid + dist*np.array([-np.sin(yaw)*np.cos(el), np.sin(el), np.cos(yaw)*np.cos(el)]), yaw, -el, 0, f0]
        x, c = least_squares(fun, s, scale)
        if ((P-x[:3])@basis(*x[3:6])[2]).min() < .1 or not .2 < x[6] < 2.2: continue
        if best is None or c < best[1]: best = (x, c)
    if best is None: raise SystemExit("no camera fits: check the points")
    x = best[0]; return x, float(np.sqrt(((project(x, P, size)-Q)**2).sum(1).mean()))

def _test():
    size = (360, 640); box = np.array([[x, y, z] for x in (-1, 1) for y in (0, 1) for z in (-2, 2)] + [[3, 0, -5], [-4, 2, -6]], float)
    for cam in ([-5, 4, 6, .7, -.45, .05, 1.0], [3, 2, 6, -.5, -.1, 0, 1.3]):
        px = project(np.array(cam), box, size) + np.random.default_rng(0).normal(0, .5, (len(box), 2))
        x, e = solve(np.c_[box, px], size); assert e < 1.5, e; assert np.abs(x[:3]-cam[:3]).max() < .35, x
    print("ok")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]: _test(); sys.exit()
    J = json.load(open(sys.argv[1], encoding="utf-8")); x, e = solve(J["points"], J["size"], J.get("fov", 60), J.get("start"))
    print("{" + ",".join(f"{v:.4f}" for v in x) + "}"); print(f"error {e:.1f} px of {J['size'][1]} ({100*e/J['size'][1]:.2f}%), fov {np.degrees(x[6]):.1f} deg")
    print("GOOD" if e < J["size"][1]*.01 and len(J["points"]) > 3 else "DO NOT TRUST: add points or re-read them")
