"""Self-check for WallsFor (game.verse.in): with both ends within 34 m of LocalAt, the 44 m local wall list gives the same
hits as the full list. Same HitBox maths as the Verse code, on the real merged cover of the indoor maps."""
import json, random, math, re
src = open("../../Content/bt_stops.verse", encoding="utf-8").read()
def hitbox(a, b, box, grow):
    df, dl = b[0] - a[0], b[1] - a[1]
    i_f = 100.0 if abs(df) < .01 else 1 / df; i_l = 100.0 if abs(dl) < .01 else 1 / dl
    f1, f2 = (box[0] - box[2] - grow - a[0]) * i_f, (box[0] + box[2] + grow - a[0]) * i_f
    l1, l2 = (box[1] - box[3] - grow - a[1]) * i_l, (box[1] + box[3] + grow - a[1]) * i_l
    e, l = max(min(f1, f2), min(l1, l2)), min(max(f1, f2), max(l1, l2))
    return e <= l and l > 0 and e < 1
rng = random.Random(1); bad = tests = 0
for name, cov in re.findall(r'Name := "([^"]+)".*?Cover := array\{(.*?)\}\n', src, re.S):
    boxes = [tuple(map(float, t.split(","))) for t in re.findall(r"\(([^()]*)\)", cov)]
    for _ in range(300):
        at = rng.choice(boxes)[:2]; at = (at[0] + rng.uniform(-500, 500), at[1] + rng.uniform(-500, 500))
        local = [b for b in boxes if abs(b[0] - at[0]) < 4400 + b[2] and abs(b[1] - at[1]) < 4400 + b[3]]
        for _ in range(20):
            pts = []
            for _ in range(2):
                r, a = 3399 * math.sqrt(rng.random()), rng.uniform(0, 2 * math.pi); pts.append((at[0] + r * math.cos(a), at[1] + r * math.sin(a)))
            for grow in (0, 60, 150):
                tests += 1; bad += any(hitbox(*pts, b, grow) for b in boxes) != any(hitbox(*pts, b, grow) for b in local)
    print(f"{name:16s} walls {len(boxes):5d}  local ~{len(local)}")
print("tests", tests, "mismatches", bad); assert bad == 0
