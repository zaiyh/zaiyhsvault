"""Raffle: frames for the timed reel (V2 stage 3), plain blocks in the look page's colours. NOT the look.
blender -b -P projects/raffle/studio/reel.py -- <out folder> <first shot> <last shot> [fps]     then: scripts/reel.py raffle"""
import sys
from pathlib import Path
_b = sys.argv[sys.argv.index("--") + 1:]; _lo, _hi, FPS = int(_b[1]), int(_b[2]), float(_b[3]) if len(_b) > 3 else 10.0
sys.argv = sys.argv[:sys.argv.index("--") + 1] + [_b[0], "none"]; _g = Path(__file__).resolve().parent / "look_sketch.py"
exec(compile(_g.read_text(encoding="utf-8"), str(_g), "exec"), globals())
LIGHT.update({"square": ((.42, .46, .52), .66, 1.0), "street": ((.52, .48, .40), .75, 1.2), "flooded hill": ((.60, .70, .84), .85, 3.2), "roof": ((.70, .70, .72), .72, 1.0)})
sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.eevee.taa_render_samples = 8
_cam, TT, NOW = shots.camera, shots.times(), [0, 1]
def camera(c, u):
    p, l, r, f = _cam(c, u)
    if NOW[0] == 1: r = 11 * max(0, 1 - u * NOW[1] / .2)                          # frame 0 is tilted, level by 0.2 s
    return p, l, r, f
shots.camera = camera
hp = Vector((-8, 58, 30)); glow.location = (-40, 70, 48); glow.rotation_euler = (hp - glow.location).to_track_quat("-Z", "Y").to_euler(); glow.data.color = (1, .86, .55)
for n in range(_lo, _hi + 1):
    if n in shots.GONE: continue
    s0 = next(s for s in shots.S if s["n"] == n); d = TT[n] - TT[n - 1]; NOW[:] = [n, d]; glow.data.energy = 60000 if s0["set"] == "square" else 0; LINING = n == 33; cam.data.shift_y = -.13 if n == 33 else 0
    flood.data.materials.clear(); flood.data.materials.append(mat((92, 116, 136) if n == 28 else (112, 124, 130)))
    for a_, wet in (((150, 146, 138), (70, 76, 88)), ((142, 138, 130), (64, 70, 82))): tone(a_, wet if n == 28 else a_)
    if n == 1: next(a for a in s0["actors"] if a["who"] == "RaffleMan").update(a=(-49.7, 79.2, 18.85, 118), b=(-49.0, 80.2, 18.85, 130)); cardpop()
    if n == 28: c = s0["cam"]; c["lens"] = tuple(float(v) for v in np.array(c["lens"]) + (-1.6, -.75, -.5)); c["aim"] = tuple(float(v) for v in np.array(c["aim"]) + (0, 0, -1.0)); c["fov"] = 42; [a["pose"].update(RA=(58, 16), LA=(58, 16)) for a in s0["actors"]]
    if n == 33: GROUP["cover"] = [mesh("cover", [("box", T(0, 0, town.RIDGE) @ R("X", -math.degrees(math.atan2(7, 9))) @ T(0, 3.0, .75) @ np.diag([4.4, 4.0, .3, 1]))], (72, 80, 92))]; s0["life"] = False; s0["cam"] = shots.C((1.2, 11.8, 26.0), (-.1, .35, 19.9), .12, 47); next(a for a in s0["actors"] if a["who"] == "Mum")["pose"]["face"] = "calm"
    if n in (19, 20, 21, 22): KW.data.materials.clear(); KW.data.materials.append(mat((126, 168, 190)))        # the flood has to read as water
    if n in (29, 30): [a["pose"].update(face="polite") for a in s0["actors"] if a["who"] == "PikeHome"]          # a smile, not her scream's open mouth
    if n == 22: [q.update(beam=False) for q in s0["props"] if q.get("beam")]             # the drawn beam crossed the boy's mouth
    want = {n}; AT = [min(.999, k / FPS / d) for k in range(max(1, math.ceil(d * FPS)))]
    exec(compile("tt = shots.times()" + _src[1], str(_f), "exec"), globals())
