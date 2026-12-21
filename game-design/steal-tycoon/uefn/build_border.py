# Border wall around the play area (just behind the labs' back walls) in the lab style, then one grass floor that ends
# at the wall instead of the 16 huge grid plates. Rebuildable: deletes its own ML2_Border* first.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); OUT
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
M = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map/'
SHELL, TRIM, ACC, GLOW = (X.load_asset(M + n) for n in ('MI_Lab_Shell', 'MI_Lab_Trim', 'MI_Lab_Accent', 'MI_Lab_Glow'))
CUBE = X.load_asset('/Engine/BasicShapes/Cube')
X0, X1, YB = -4600.0, 13900.0, 4150.0          # floor rectangle: hub end, belt end, labs' back walls at |y| 3750
XH, YH, XL = -3700.0, 2300.0, -300.0           # hub notch: wall 3 m behind the spawns, |y| 2300 beside the machine, steps out just before the labs
PATH = [(XH, -YH), (XH, YH), (XL, YH), (XL, YB), (X1, YB), (X1, -YB), (XL, -YB), (XL, -YH)]
Z = 1152.0; H = 1500.0; T = 60.0; SEG = 1000.0
OUT = []
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_Border') and 'Floor' not in a.get_actor_label(): S.destroy_actor(a)   # keeps both floors

n = [0]
MAPD = M.rstrip('/')
def put(mesh, cx, cy, yaw):
    a = S.spawn_actor_from_object(X.load_asset(f'{MAPD}/{mesh}'), X.Vector(cx, cy, Z), X.Rotator(0, 0, yaw))
    a.set_actor_label(f'ML2_Border{n[0]}'); a.set_folder_path('ML2_Border'); n[0] += 1

# Real-size meshes from blender/border_meshes.py (UVs in metres): no stretched textures (zaiyh 2026-12-21). One mesh per
# segment length; sizes there must match H/T here.
def side(ax, ay, bx, by):
    L = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5; k = max(1, round(L / SEG)); along_x = abs(bx - ax) > 1
    for i in range(k):
        cx, cy = ax + (bx - ax) * (i + .5) / k, ay + (by - ay) * (i + .5) / k
        put(f'SM_BorderWall_{round(L / k)}', cx, cy, 0 if along_x else 90)
    for i in range(k):                                       # pillars at every joint (the next side places this side's end corner: no doubled corners)
        put('SM_BorderPillar', ax + (bx - ax) * i / k, ay + (by - ay) * i / k, 0)

for i in range(len(PATH)): side(*PATH[i], *PATH[(i + 1) % len(PATH)])
OUT.append(('border pieces', n[0]))

# one grass floor to the wall (+3 m under it), replacing the 16 grid plates
grids = [a for a in S.get_all_level_actors() if a.get_actor_label().startswith('BuilderGridPlane')]
if grids:
    f = S.duplicate_actor(grids[0])
    pad = 300.0
    f.set_actor_label('ML2_BorderFloor'); f.set_folder_path('ML2_Border')
    f.set_actor_location(X.Vector(X1 + pad, -YB - pad, Z), False, False)    # plate extends -X/+Y from its origin
    f.set_actor_scale3d(X.Vector((X1 - X0 + 2 * pad) / 512, (2 * YB + 2 * pad) / 512, 10))
    for g in grids: S.destroy_actor(g)
    OUT.append(('grid plates removed', len(grids)))
# Then (by hand, 2026-12-19): ML2_BorderFloor rescaled to x -600..14200, plus ML2_BorderFloorHub (x -4000..-500, |y| 2600) for the hub notch.
gone = 0
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_Grass'):
        p = a.get_actor_location()
        inside = (XH + 150 < p.x and abs(p.y) < YH - 150) or (XL + 150 < p.x < X1 - 150 and abs(p.y) < YB - 150)
        if not inside: S.destroy_actor(a); gone += 1
OUT.append(('grass patches outside removed', gone))

# bigger dispenser (zaiyh 2026-12-19): 1.5 -> 2.4, still clear of labs 0/4 (machine |y| <= 1200, x <= +70)
m = [a for a in S.get_all_level_actors() if a.get_actor_label() == 'MLM_TheMachine'][0]
m.set_actor_scale3d(X.Vector(2.4, 2.4, 2.4))
o, e = m.get_actor_bounds(False)
OUT.append(('machine bounds', [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y, o.z + e.z)]))
