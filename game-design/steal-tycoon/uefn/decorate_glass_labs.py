# Glass-lab decorations (zaiyh 2026-12-21: "add a little bit more decorations"). Floor 2 of every lab was empty and is
# now seen through the glass, so it becomes a specimen room: tanks along the back wall, benches along the side walls,
# planters in the front corners, a small mutant tree. Plus two planters outside the front windows. Uses the 4K hub
# props. Positions are in lab_pod.py metres (x right, y into the lab), turned with each pod. Idempotent (MLD_ prefix).
import math
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
PR = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/'
F2 = 434.0                                   # floor-2 top 430 cm + look rug
# (mesh, x, y, z, yaw offset, scale)
KIT = [('SM_SpecTank', -7.6, 14.3, F2, 0, 0.95), ('SM_SpecTank', -4.9, 14.3, F2, 0, 0.95), ('SM_SpecTank', -2.2, 14.3, F2, 0, 0.95),
       ('SM_LabBench', 1.6, 14.9, F2, 0, 1.0), ('SM_LabBench', 4.2, 14.9, F2, 0, 1.0),
       ('SM_LabBench', -9.25, 5.0, F2, 90, 1.0), ('SM_LabBench', -9.25, 9.2, F2, 90, 1.0),
       ('SM_LabBench', 9.25, 3.4, F2, -90, 1.0), ('SM_LabBench', 9.25, 6.6, F2, -90, 1.0),
       ('SM_MutantPlanter', -8.7, 1.3, F2, 0, 1.1), ('SM_MutantPlanter', 8.7, 1.3, F2, 0, 1.1),
       ('SM_MutantTree', 0.0, 8.5, F2, 0, 0.36),
       ('SM_MutantPlanter', -6.0, -1.0, 0.0, 0, 1.25), ('SM_MutantPlanter', 6.0, -1.0, 0.0, 0, 1.25)]
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('MLD_'): S.destroy_actor(a)
pods = sorted([a for a in S.get_all_level_actors() if a.get_actor_label().startswith('MLM_L') and a.get_actor_label().endswith('_Pod')],
              key=lambda a: a.get_actor_label())
n = 0
for pod in pods:
    L = pod.get_actor_label()[5:-4]; o = pod.get_actor_location(); yaw = pod.get_actor_rotation().yaw; r = math.radians(yaw)
    for k, (mesh, x, y, z, dy, sc) in enumerate(KIT):
        lx, ly = x * 100.0, -y * 100.0           # Blender +Y (into the lab) is UE -Y on an unturned pod
        wx = o.x + lx * math.cos(r) - ly * math.sin(r); wy = o.y + lx * math.sin(r) + ly * math.cos(r)
        a = S.spawn_actor_from_object(X.load_asset(PR + mesh), X.Vector(wx, wy, o.z + z), X.Rotator(roll=0.0, pitch=0.0, yaw=yaw + dy))
        a.set_actor_label(f'MLD_L{L}_{mesh[3:]}{k}'); a.set_actor_scale3d(X.Vector(sc, sc, sc)); a.set_folder_path(f'MonsterLab/Labs/L{L}/Decor')
        n += 1
P('decor placed', n, 'labs', len(pods))
