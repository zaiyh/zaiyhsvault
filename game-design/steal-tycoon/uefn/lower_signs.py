# Machine signs sit just over their machine (they floated about 3 m above). The text draws well above the device itself, so the
# device goes 80 cm under the machine's top.
X = unreal
A = {a.get_actor_label(): a for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors()}
for m, s in (('ML2_WheelStand', 'ML2_SpinSign'), ('ML2_LabStoreStall', 'ML2_ShopSign0'), ('ML2_Hub_Fuse', 'ML2_Hub_FuseText'), ('ML2_Hub_Gear', 'ML2_LuckSign'), ('ML2_Hub_Wave', 'ML2_Hub_WaveText'), ('ML2_ItemStall', 'ML2_ItemSign')):
    o, e = A[m].get_actor_bounds(False); t = A[s]; t.modify()
    for c in t.get_components_by_class(X.SceneComponent): c.modify()
    p = t.get_actor_location(); t.set_actor_location(X.Vector(p.x, p.y, o.z + e.z - 80), False, False); P(s, round(p.z), '->', round(t.get_actor_location().z))
