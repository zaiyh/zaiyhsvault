# Labs moved 10.4 m out to the walls (move_labs_to_wall.py), but each lab's first lane tile (MLM_L#_Lane0, |y| 412-612) stayed
# by the belt, leaving a 1040 cm gap. Fill it with 5 copies of Lane0, each 208 cm (scale x1.04), labelled MLM_L#_LaneFill#.
# Lane pivots sit on a tile edge, not the centre, hence y = 612 + 208k.
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); A = {}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: pass
for l in [k for k in A if k.startswith('MLM_L') and '_LaneFill' in k]: S.destroy_actor(A.pop(l))
n = 0
for i in range(8):
    src = A[f'MLM_L{i}_Lane0']; c = src.get_actor_location(); sg = 1 if c.y > 0 else -1
    for k in range(5):
        d = S.duplicate_actor(src); d.set_actor_label(f'MLM_L{i}_LaneFill{k}')
        sc = src.get_actor_scale3d(); r = src.get_actor_rotation()
        yaxis_local = abs(round(r.yaw)) % 180 == 0   # yaw 0/180: world Y is local Y
        d.set_actor_scale3d(X.Vector(sc.x, sc.y * 1.04, sc.z) if yaxis_local else X.Vector(sc.x * 1.04, sc.y, sc.z))
        d.set_actor_location(X.Vector(c.x, sg * (612 + 208 * k), c.z), False, False); n += 1
o, e = A['MLM_L0_Lane0'].get_actor_bounds(False)
chk = [a for a in S.get_all_level_actors() if a.get_actor_label().startswith('MLM_L0_LaneFill')]
P('placed', n, sorted((round(a.get_actor_bounds(False)[0].y - a.get_actor_bounds(False)[1].y), round(a.get_actor_bounds(False)[0].y + a.get_actor_bounds(False)[1].y)) for a in chk))
