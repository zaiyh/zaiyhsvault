# 2026-12-22: lab back wall: labels face the door (they stood sideways) and sit just above the pictures; padlock picture over the lock.
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
src = A['ML2_ScreenCollect0'].get_components_by_class(X.StaticMeshComponent)[0].get_material(0); D = src.get_path_name().rsplit('/', 1)[0]
t = X.AssetImportTask(); t.destination_path = D; t.destination_name = 'T_Screen_Lock'; t.automated = True; t.save = True; t.replace_existing = True
t.filename = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/stands/T_Screen_Lock.png'
X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); T = X.load_asset(D + '/T_Screen_Lock')
p = D + '/MI_Screen_Lock'
if not EAL.does_asset_exist(p): EAL.duplicate_asset(src.get_path_name().split('.')[0], p)
mi = X.load_asset(p); mi.modify()
for n in ML.get_texture_parameter_names(mi):
    v = ML.get_material_instance_texture_parameter_value(mi, n)
    if v and 'Collect' in v.get_name(): ML.set_material_instance_texture_parameter_value(mi, n, T); P('texture', n)
ML.update_material_instance(mi); EAL.save_loaded_asset(mi, False)
for L in range(8):
    pod = A[f'MLM_L{L}_Pod'].get_actor_location(); m = 1 if L < 4 else -1; base = 0.0 if L < 4 else 180.0
    for up, dz in (('', 0), ('Up', 400)):
        l = f'ML2_ScreenLock{L}{up}'
        if l in A: S.destroy_actor(A[l])
        a = S.duplicate_actor(A[f'ML2_ScreenCollect{L}']); a.set_actor_label(l)
        a.set_actor_location(X.Vector(pod.x, pod.y - m * 1520, 1330 + dz), False, False)
        c = a.get_components_by_class(X.StaticMeshComponent)[0]; c.set_material(0, mi)
    for n in (f'ML2_L{L}_RebirthShopText', f'ML2_StandRebirth{L}Text', f'ML2_StandCollect{L}Text', f'ML2_StandSettings{L}Text', f'ML2_L{L}_LockLabel', f'ML2_L{L}_LockLabelUp'):
        a = A[n]; a.modify(); [c.modify() for c in a.get_components_by_class(X.SceneComponent)]
        q = a.get_actor_location(); a.set_actor_rotation(X.Rotator(0, 0, base), False)
        a.set_actor_location(X.Vector(q.x, pod.y - m * 1505, 1300 + (400 if n.endswith('Up') else 0)), False, False)
        if L == 1: P(n, a.get_actor_scale3d().x)
