# 2026-12-23. (1) A belt segment is 10.24 m and the slime repeated every 2 m (Tile .5), so the pattern broke at every joint: 5 repeats per segment now.
# (2) Five bump maps had green pointing up (OpenGL) without the flip, so dents were lit as bumps (uefn/normal_direction_check.py). Safe to run again.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; M = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary; out = []
for d in X.AssetRegistryHelpers.get_asset_registry().get_assets_by_path(R, True):
    if str(d.asset_name).startswith('MI_Belt_'):
        i = d.get_asset(); i.modify(); M.set_material_instance_scalar_parameter_value(i, 'Tile', 5 / 10.24); M.update_material_instance(i); EAL.save_loaded_asset(i, False); out.append((str(d.asset_name), round(M.get_material_instance_scalar_parameter_value(i, 'Tile'), 5)))
for t in ('Map/Textures/T_Slime_N', 'Map/Textures/T_Panel_N', 'Map/Textures/T_Floor_N', 'Map/Textures/T_Metal_N', 'Props/T_StunTurret_N'):
    x = X.load_asset(f'{R}/{t}'); x.modify(); x.set_editor_property('flip_green_channel', True); EAL.save_loaded_asset(x, False); out.append((t.split('/')[-1], x.get_editor_property('flip_green_channel')))
P(out)
