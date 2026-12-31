"""Moon version of the cape beat: hand-keyed on Moon Animator's own timeline (keys + easing), then read back frame by frame."""
import sys, math, json; from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; V = H.parents[1]; sys.path[:0] = [str(H), str(V / "library/mesh")]
from moon import Moon; from push import find
S = .8; r = math.radians
RX = lambda a: np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); RZ = lambda a: np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
# frame: lean forward, body drop, hands (out, up, ahead of his middle; None = let them hang), head nod (+ down), easing toward the next key
K = [(0, 3, 0, (.55, .75, 1.05), 8, "Sine InOut"), (9, -5, .05, (.62, 1.05, .85), -6, "Quad InOut"), (16, 5, -.02, (.66, 2.0, 1.12), -10, "Quad InOut"), (24, 11, .03, (.56, 1.52, 1.3), 2, "Sine InOut"),
     (31, 10, .03, (.13, 1.31, 1.17), 4, "Sine InOut"), (36, 13, .05, (.13, 1.31, 1.17), 4, "Quart Out"), (41, 2, .08, (.36, 1.32, .98), 6, "Sine InOut"), (47, 10, .04, (.13, 1.31, 1.16), 4, "Sine InOut"),
     (52, 14, .06, (.13, 1.31, 1.17), 4, "Quart Out"), (57, -3, .13, (.50, 1.34, .92), 4, "Sine InOut"), (64, 3, .05, (.40, 1.30, 1.0), 8, "Sine InOut"), (70, 5, .02, (.46, 1.05, 1.0), 2, "Quad InOut"),
     (78, -2, .02, (1.12, -.80, .30), -24, "Sine InOut"), (84, 2, 0, (1.02, -.86, .12), -17, "Sine InOut"), (89, 2, 0, (1.02, -.86, .14), -18, "Linear")]
def arm(side, hand, lean, drop):                                              # hand target -> Moon's x, z turn and the slide that is left over
    T = RX(-r(lean)); p = T.T @ (np.array([side * hand[0], hand[1] + drop, -hand[2]])); low = max(0, min(1, (hand[1] - .7) / .5)); base = np.array([side * .8, .4, 0]); piv = base + low * np.array([-side * .1, -.08, -.36])   # hands up by his face: slide the shoulder forward so the arm passes in front of the fringe
    tip = lambda x, z: piv + RZ(r(-x * side)) @ RX(r(z * side)) @ np.array([side * .4, -1.2, 0])
    q, st = (0., 90. * side), 30.
    c = [(x, z * side) for x in range(-60, 91, 15) for z in range(-30, 181, 15)]
    while st > .05: q = min(c, key=lambda k: np.linalg.norm(tip(*k) - p)); st /= 2; c = [(q[0] + i * st, q[1] + j * st) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    d = p - tip(*q); n = np.linalg.norm(d); d = (d if n < .14 else d / n * .14) + piv - base
    return q[0], q[1], (-d[2] * side, d[1], d[0] * side), n                      # the slide, in the joint's own frame
def keys():
    out, gap = [], []
    for i, (f, lean, drop, hand, nod, e) in enumerate(K):
        t, d = e.split() if " " in e else (e, "InOut"); ez = {"type": t, "direction": d}; add = lambda j, fr, rot, pos=(0, 0, 0): out.append({"item": "Brother", "joint": j, "frame": max(0, min(89, fr)), "rotation": [round(float(a), 2) for a in rot], "position": [round(float(a), 3) for a in pos], "ease": ez})
        phi = math.asin(max(-1, min(1, .5 * math.sin(r(lean))))); a = [r(math.degrees(phi) + 5 + 30 * drop), r(math.degrees(phi) - 6 - 30 * drop)]; down = 2.4 - max(.8 * math.cos(r(lean)) + 1.6 * math.cos(q) + .4 * abs(math.sin(q)) for q in a)   # the lower foot stays on the floor
        add("Torso", f, [lean, 0, 0], (0, 0, -down)); sw = math.degrees(phi) + lean
        add("Torso.Right Leg", f, [2, 0, sw + 5 + 30 * drop]); add("Torso.Left Leg", f, [2, 0, -(sw - 6 - 30 * drop)])
        add("Torso.Head", f - (3 if 0 < f < 89 else 0), [nod, 0, 0])          # the eyes lead
        for side, n in ((1, "Right Arm"), (-1, "Left Arm")):
            x, z, d, n0 = arm(side, hand, lean, down); lag = 0 if f in (0, 89) else (1 if side > 0 else 0); out.append(None); out.pop(); add("Torso." + n, f + lag, [x, 0, z], d); gap.append(round(max(0, n0 - .14), 2))
    return out, gap
if __name__ == "__main__":
    ks, gap = keys(); print("misses per key (right, left)", gap); print("hand misses by", max(gap), "studs at most;", len(ks), "keys")
    if "dry" in sys.argv: sys.exit()
    if "cam" in sys.argv:                                                       # the extra take: the camera keyed on the same timeline
        O = 4000; C = [(0, (-7.2, 5.0, 12.4), (.2, 3.0, 0), 42, "Sine InOut"), (31, (-6.0, 3.0, 9.6), (.25, 3.5, .3), 42, "Sine InOut"), (52, (-5.3, 3.2, 8.6), (.2, 3.6, .4), 42, "Quad InOut"), (58, (-5.75, 3.15, 9.2), (.45, 3.6, .4), 44, "Sine InOut"), (68, (-5.7, 3.1, 9.2), (.4, 3.6, .4), 44, "Sine InOut"), (89, (-6.9, 2.7, 10.6), (.4, 3.4, .4), 43, "Linear")]
        for f, a, b, fov, e in C:
            ez = dict(zip(("type", "direction"), e.split() if " " in e else (e, "InOut"))); w = lambda v: [v[0], v[1], v[2] + O]
            ks += [{"item": "camera", "property": "CFrame", "frame": f, "value": {"position": w(a), "look_at": w(b)}, "ease": ez}, {"item": "camera", "property": "FieldOfView", "frame": f, "value": fov, "ease": ez}]
    m = Moon(); print(json.dumps(m("moon_set_keyframes", {"keyframes": ks}))[:300]); print(json.dumps(m("moon_save"))[:200]); m.close()
