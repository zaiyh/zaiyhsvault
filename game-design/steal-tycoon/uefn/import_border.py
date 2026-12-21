# Imports blender/out/border/*.fbx (from blender/border_meshes.py) to StealTycoon/Map with MI_Lab_* slots. Run via MCP python.
X = unreal; at = X.AssetToolsHelpers.get_asset_tools()
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/border/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
SLOT = {n: X.load_asset(f'{D}/MI_Lab_{n}') for n in ('Shell', 'Trim', 'Accent', 'Glow')}
NAMES = ['SM_BorderPillar'] + [f'SM_BorderWall_{c}' for c in (920, 925, 1014, 1038, 1133)]
tasks = []
for name in NAMES:
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
    sm.set_editor_property('build_nanite', False)
    t = X.AssetImportTask(); t.filename = f'{B}{name}.fbx'; t.destination_path = D; t.destination_name = name
    t.automated = True; t.save = True; t.replace_existing = True; t.options = ui; tasks.append(t)
at.import_asset_tasks(tasks)
OUT = []
for name in NAMES:
    s = X.load_asset(f'{D}/{name}'); mats = s.static_materials
    for k, m in enumerate(mats):
        slot = str(m.material_slot_name).split('_')[0]
        if slot in SLOT: m.material_interface = SLOT[slot]
        mats[k] = m
    s.static_materials = mats
    bs = s.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    s.set_editor_property('body_setup', bs); X.EditorAssetLibrary.save_loaded_asset(s)
    b = s.get_bounding_box(); OUT.append((name, [round(v) for v in (b.min.x, b.max.x, b.min.y, b.max.y, b.min.z, b.max.z)], [str(m.material_slot_name) for m in mats]))
for o in OUT: P(o)
