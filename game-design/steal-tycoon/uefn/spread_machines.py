# zaiyh 2026-12-22: machines down the line on both sides, fronts and prompts to the belt, wheel inside its stand.
# Side +1 = y positive (faces the belt at yaw 180), -1 = y negative (yaw 0). modify() first or it isn't saved.
X = unreal
A = {}
for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors(): A[a.get_actor_label()] = a
Y = 1250.0
# machine: (x, side, button, sign, button distance in front of the machine's centre, sign distance, sign z)
M = {'ML2_WheelStand': (2900, 1, 'ML2_Spin0', 'ML2_SpinSign'),
     'ML2_LabStoreStall': (2900, -1, 'ML2_Shop0', 'ML2_ShopSign0'),
     'ML2_Hub_Fuse': (6100, 1, 'ML2_Hub_FuseBtn', 'ML2_Hub_FuseText'),
     'ML2_Hub_Gear': (6100, -1, 'ML2_Luck0', 'ML2_LuckSign'),
     'ML2_Hub_Wave': (9300, 1, 'ML2_Hub_WaveBtn', 'ML2_Hub_WaveText')}
def put(a, x, y, z, yaw=None):
    a.modify()
    for c in a.get_components_by_class(X.SceneComponent): c.modify()
    a.set_actor_location(X.Vector(x, y, z), False, False)
    if yaw is not None:
        r = a.get_actor_rotation(); a.set_actor_rotation(X.Rotator(roll=r.roll, pitch=r.pitch, yaw=yaw), False)
for m, (x, s, b, t) in M.items():
    a = A[m]; put(a, x, s * Y, a.get_actor_location().z, 180.0 if s > 0 else 0.0)
    o, e = a.get_actor_bounds(False); front = o.y - s * e.y          # the face nearest the belt
    B, T = A[b], A[t]
    put(B, x, front - s * 40.0, 1252.0, 180.0 if s > 0 else 0.0)
    r = T.get_actor_rotation().yaw; flip = (T.get_actor_location().y > 0) != (s > 0)
    put(T, x, front - s * 10.0, T.get_actor_location().z, r + 180.0 if flip else r)
    P(m, 'x', x, 'side', s, 'front y', round(front), 'button y', round(B.get_actor_location().y), 'sign yaw', round(T.get_actor_rotation().yaw), 'height', round(e.z * 2))
d = A['ML2_WheelDisc']; put(d, 2900 + 11.1, Y - 18.0, 1152.0 + 338.1, 180.0)
d.set_actor_scale3d(X.Vector(.6623, .6623, .6623))   # fits the ring's inner edge
o, e = d.get_actor_bounds(False); P('disc', [round(v, 1) for v in (o.x, o.y, o.z, e.x * 2, e.y * 2, e.z * 2)], d.get_actor_scale3d())
