# 2026-12-21: ML2_L#_SignPanel / SignFrame were the backing board of the lab sign before playtest 3 moved the sign to the
# roof. Left at mid-lab, z 1565-1657, they poked through the floor-2 slab, now in view through the glass lab. Parked at
# z -5000 (not deleted; move them back to undo). Not referenced by Verse.
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
n = 0
for a in S.get_all_level_actors():
    lb = a.get_actor_label()
    if lb.startswith('ML2_L') and (lb.endswith('_SignPanel') or lb.endswith('_SignFrame')):
        l = a.get_actor_location(); a.set_actor_location(X.Vector(l.x, l.y, -5000.0), False, False); n += 1
P('parked', n)
