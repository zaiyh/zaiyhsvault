# Look plan 2: border walls from light grey to deep violet panels (mesh slot, no actor edits) + ML2_Sky_* skyline pieces outside
# the walls. Nothing enters the play area. MODE='old' = grey walls, no skyline. Safe to re-run.
MODE = 'new'
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem); at = X.AssetToolsHelpers.get_asset_tools()
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/skyline/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
def inst(n, src, col, emit, rough):
    m = X.load_asset(f'{D}/{n}') or EAL.duplicate_asset(f'{D}/{src}', f'{D}/{n}')
    ML.set_material_instance_vector_parameter_value(m, 'Color', X.LinearColor(*col, 1.0))
    for k, v in (('Emit', emit), ('Rough', rough)): ML.set_material_instance_scalar_parameter_value(m, k, v)
    ML.update_material_instance(m); EAL.save_loaded_asset(m); return m
WALL = inst('MI_Wall_Panel', 'MI_Lab_Shell', (0.085, 0.060, 0.150), 0.0, 0.8)
MAT = {'Tower': inst('MI_Sky_Tower', 'MI_Lab_Shell', (0.060, 0.055, 0.125), 0.0, 0.9), 'Trim': X.load_asset(f'{D}/MI_Lab_Trim'),
       'Window': inst('MI_Sky_Window', 'MI_Lab_Glow', (0.75, 0.42, 0.10), 0.5, 0.6), 'Slime': inst('MI_Sky_Slime', 'MI_Lab_Slime', (0.03, 0.27, 0.05), 0.2, 0.7),
       'Beacon': inst('MI_Sky_Beacon', 'MI_Lab_Glow', (0.9, 0.03, 0.30), 0.8, 0.6)}
for c in (920, 925, 1014, 1038, 1133):
    s = X.load_asset(f'{D}/SM_BorderWall_{c}'); mats = s.static_materials
    for k, q in enumerate(mats):
        if str(q.material_slot_name).startswith('Shell'): q.material_interface = WALL if MODE == 'new' else X.load_asset(f'{D}/MI_Lab_Shell'); mats[k] = q
    s.modify(); s.static_materials = mats; EAL.save_loaded_asset(s, False)
for a in S.get_all_level_actors():
    try: l = a.get_actor_label()
    except Exception: continue
    if l.startswith('ML2_Sky_'): S.destroy_actor(a)
if MODE == 'new':
    mesh = {}
    for n in 'ABC':
        ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
        ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
        sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True; sm.set_editor_property('build_nanite', False)
        t = X.AssetImportTask(); t.filename = f'{B}SM_Skyline{n}.fbx'; t.destination_path = D; t.destination_name = f'SM_Skyline{n}'
        t.automated = True; t.save = True; t.replace_existing = True; t.options = ui; at.import_asset_tasks([t])
        s = X.load_asset(f'{D}/SM_Skyline{n}'); mats = s.static_materials
        for k, q in enumerate(mats): q.material_interface = MAT[str(q.material_slot_name).split('_')[0]]; mats[k] = q
        s.modify(); s.static_materials = mats; EAL.save_loaded_asset(s, False); mesh[n] = s
    # (piece, x, y, yaw), 10-14 m outside the wall. Blender -Y arrives as UE +Y, so +180 turns the lit fronts to the map
    P_ = [('A', 1700, 5400, 0), ('C', 5500, 5500, 0), ('B', 9300, 5400, 0), ('A', 13000, 5500, 0),
          ('B', 1700, -5400, 180), ('A', 5500, -5500, 180), ('C', 9300, -5400, 180), ('B', 13000, -5500, 180),
          ('C', 15300, 2100, -90), ('B', 15300, -2100, -90), ('A', -5000, 1900, 90), ('C', -5000, -1900, 90),
          ('B', -2300, 3700, 0), ('A', -2300, -3700, 180)]
    for i, (n, x, y, w) in enumerate(P_):
        a = S.spawn_actor_from_object(mesh[n], X.Vector(x, y, 1152), X.Rotator(roll=0, pitch=0, yaw=w + 180)); a.set_actor_label(f'ML2_Sky_{i}'); a.set_folder_path('ML2_Border')
        c = a.get_component_by_class(X.StaticMeshComponent); c.set_collision_enabled(X.CollisionEnabled.NO_COLLISION); c.set_cast_shadow(False)
    P('skyline pieces', len(P_), [(round(b.max.x - b.min.x), round(b.max.z)) for b in (m.get_bounding_box() for m in mesh.values())])
