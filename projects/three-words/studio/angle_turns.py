"""How far the lens turns between neighbouring shots of the plan. Rule: 30 degrees or more inside one place (workflow/stages/06-shots.md).
angle_turns.py <blender log with [dir] lines>"""
import math, re, sys
sets = dict(re.findall(r"^\| (s\d+) \|[^|]*\|[^|]*\|[^|]*\| *(\w+)", open("projects/three-words/shots.md", encoding="utf-8").read(), re.M))
D = [(m[0], int(m[1]), int(m[2]), float(m[3]) * int(m[4])) for m in re.findall(r"\[dir\] (s\d+) (\d+) (-?\d+) ([\d.]+) (\d+)", open(sys.argv[1], encoding="utf-8", errors="replace").read())]; D.sort(key=lambda d: int(d[0][1:])); bad = 0
for a, b in zip(D, D[1:]):
    v = lambda q: (math.sin(math.radians(q[1])) * math.cos(math.radians(q[2])), math.cos(math.radians(q[1])) * math.cos(math.radians(q[2])), math.sin(math.radians(q[2]))); t = round(math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(v(a), v(b))))))));  same = sets.get(a[0]) == sets.get(b[0]); low = same and t < 30; bad += low
    print(f"{a[0]}>{b[0]} {sets.get(b[0])} heading {a[1]}>{b[1]} turn {t} size x{a[3] / b[3]:.1f}{'  LOW' if low else ''}")
print(f"{len(D)} shots, {bad} neighbours in one place turn under 30")
