# Optimising without losing a pixel (zaiyh 2026-12-23: "keep the quality ... exactly the same", the game must run on every platform).
# A 1080p screen shows 3.8 picture pixels per cm at 3 m (1440p: 5.1). Only pictures that still have 9 or more after halving are here: the full size was
# loaded and never drawn. Machines, monsters, grass and snow have 1-5 per cm at full size, so they stay. Measured from the models' own UVs.
# The 6 machines had their triangles twice (Nanite copy = normal copy, both about 50k): the Nanite copy goes, the shape is the same.
# Run again after import_hands.py, import_lab_textures.py, prop_detail.py.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; reg = X.AssetRegistryHelpers.get_asset_registry(); L = X.get_editor_subsystem(X.StaticMeshEditorSubsystem)
CAP = dict({'T_SlapPaw_N': 1024, 'T_SlapPaw_C': 1024, 'T_Floor': 1024, 'T_Floor_N': 1024, 'T_Metal': 1024}, **{f'T_Hand_{k}_C': 1024 for k in ('Void', 'Frozen', 'Spiral', 'Demon')}, **{f'T_HandBits_{k}_{c}': 256 for k in ('Void', 'Frozen', 'Spiral', 'Demon') for c in 'CE'})
MESH = ('SM_GearStall', 'SM_FuseMachine', 'SM_RebirthShop', 'SM_StarGate', 'SM_WavePortal', 'SM_WheelStand')
for a in reg.get_assets_by_path(R, True):
    n = str(a.asset_name); c = str(a.asset_class_path.asset_name)
    if c == 'Texture2D' and n in CAP: t = a.get_asset(); was = t.blueprint_get_size_x(); t.modify(); t.set_editor_property('max_texture_size', CAP[n]); X.EditorAssetLibrary.save_loaded_asset(t, False); P(n, was, '->', t.blueprint_get_size_x())
    elif c == 'StaticMesh' and n in MESH:
        m = a.get_asset(); ns = L.get_nanite_settings(m); was = m.get_num_triangles(0)
        if ns.enabled: m.modify(); ns.set_editor_property('enabled', False); L.set_nanite_settings(m, ns, True); X.EditorAssetLibrary.save_loaded_asset(m, False)
        P(n, 'triangles', was, '->', [m.get_num_triangles(i) for i in range(m.get_num_lods())])
