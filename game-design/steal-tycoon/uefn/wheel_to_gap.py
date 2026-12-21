# zaiyh 2026-12-21 (playtest 4, plan approved): the WHOLE Lucky Wheel (stand + disc + spin button + sign) moves from x 3800
# (in front of lab 1) into the gap between lab 0 and lab 1 at x 2900, beside the Lab Store, like STB's Luck Shop + wheel.
# The hub Rebirth Shop takes the wheel's old spot until zaiyh picks its spot inside the labs. modify() first so it saves.
X = unreal
A = {}
for a in X.EditorLevelLibrary.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: pass
MOVES = {'ML2_WheelStand': -900, 'ML2_WheelDisc': -900, 'ML2_Spin0': -900, 'ML2_SpinSign': -900,
         'ML2_RebirthShop': 900, 'ML2_StandShopHubBtn': 900, 'ML2_StandShopHubText': 900, 'ML2_ScreenShopHub': 900}
for l, dx in MOVES.items():
    a = A[l]; a.modify()
    for c in a.get_components_by_class(X.SceneComponent): c.modify()
    p = a.get_actor_location(); a.set_actor_location(X.Vector(p.x + dx, p.y, p.z), False, False)
for l in MOVES:
    o, e = A[l].get_actor_bounds(False); P(l, [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y)])
