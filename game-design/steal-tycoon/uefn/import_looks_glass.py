# Re-imports the 4 lab look kits rebuilt for the glass lab (blender/lab_looks.py --glass -> blender/out/looks_glass)
# over the existing SM_Look_<Theme> assets, keeping each slot's material by name and the kit's collision setting.
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); EAL = X.EditorAssetLibrary
reg = X.AssetRegistryHelpers.get_asset_registry()
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/looks_glass/'
slot = lambda s: str(s.material_slot_name).split('_')[0]
found = {str(a.asset_name): str(a.package_path) for a in reg.get_assets_by_path('/501b7e32-197f-4918-85fb-e556f28c8ee5', True)
         if str(a.asset_name).startswith('SM_Look_') and str(a.asset_class_path.asset_name) == 'StaticMesh'}
for name, path in sorted(found.items()):
    old = X.load_asset(f'{path}/{name}')
    keep = {slot(s): s.material_interface for s in old.static_materials}
    bs0 = old.get_editor_property('body_setup'); flag = bs0.get_editor_property('collision_trace_flag') if bs0 else None
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False
    sm.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS); sm.set_editor_property('build_nanite', False)
    t = X.AssetImportTask(); t.filename = f'{B}{name}.fbx'; t.destination_path = path; t.destination_name = name
    t.automated = True; t.save = False; t.replace_existing = True; t.options = ui
    at.import_asset_tasks([t])
    m = X.load_asset(f'{path}/{name}'); mats = m.static_materials
    for k, s in enumerate(mats): s.material_interface = keep.get(slot(s)); mats[k] = s
    m.static_materials = mats
    if flag is not None:
        bs = m.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', flag); m.set_editor_property('body_setup', bs)
    EAL.save_asset(f'{path}/{name}', only_if_is_dirty=False)
    P(name, path, 'slots', [(slot(s), s.material_interface.get_name() if s.material_interface else None) for s in mats])
