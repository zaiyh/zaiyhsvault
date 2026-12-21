# Star Side lane (zaiyh 2026-12-21): imports blender/out/starlane (star_lane_tex.py + star_lane_mesh.py), makes MI_StarCarpet
# (M_LabSurface, scrolling yellow stars), places ML2_StarLane at the pivot and the star gate at its back. Run via MCP python.
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); MEL = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/starlane/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
S = X.get_editor_subsystem(X.EditorActorSubsystem)
tasks = []
for tn in ('T_StarCarpet', 'T_StarCarpet_N'):
    t = X.AssetImportTask(); t.filename = f'{B}{tn}.png'; t.destination_path = D; t.destination_name = tn
    t.automated = True; t.save = True; t.replace_existing = True; tasks.append(t)
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
sm.set_editor_property('build_nanite', False)
t = X.AssetImportTask(); t.filename = f'{B}SM_StarLane.fbx'; t.destination_path = D; t.destination_name = 'SM_StarLane'
t.automated = True; t.save = True; t.replace_existing = True; t.options = ui; tasks.append(t)
at.import_asset_tasks(tasks)
tn = X.load_asset(f'{D}/T_StarCarpet_N'); tn.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP)
tn.set_editor_property('srgb', False); EAL.save_loaded_asset(tn)
par = X.load_asset(f'{D}/MI_Lab_Slime')
mi = X.load_asset(f'{D}/MI_StarCarpet') if EAL.does_asset_exist(f'{D}/MI_StarCarpet') else at.create_asset('MI_StarCarpet', D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
MEL.set_material_instance_parent(mi, par)
MEL.set_material_instance_texture_parameter_value(mi, 'Detail', X.load_asset(f'{D}/T_StarCarpet'))
MEL.set_material_instance_texture_parameter_value(mi, 'NormalMap', tn)
for k, v in (('Tile', 0.5), ('PanU', -0.5), ('PanV', 0.0), ('Emit', 0.25), ('Rough', 0.55), ('Metal', 0.0)):
    MEL.set_material_instance_scalar_parameter_value(mi, k, v)
MEL.set_material_instance_vector_parameter_value(mi, 'Color', X.LinearColor(1, 1, 1, 1)); EAL.save_loaded_asset(mi)
s = X.load_asset(f'{D}/SM_StarLane'); mats = s.static_materials
for k, m in enumerate(mats):
    m.material_interface = mi if str(m.material_slot_name).startswith('Carpet') else X.load_asset(f'{D}/MI_Lab_Trim'); mats[k] = m
s.static_materials = mats
bs = s.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
s.set_editor_property('body_setup', bs); EAL.save_loaded_asset(s)
for a in S.get_all_level_actors():
    l = a.get_actor_label()
    if l == 'ML2_StarLane': S.destroy_actor(a)
    elif l == 'ML2_StarGate': a.set_actor_location_and_rotation(X.Vector(-2520, 1750, 1152), X.Rotator(0, 0, 0), False, False)
    elif l == 'ML2_Decor_PathSide3': a.set_actor_location(X.Vector(-2600, 1536, -5000), False, False)   # under the lane; reversible
lane = S.spawn_actor_from_object(s, X.Vector(-2450, 1750, 1152), X.Rotator(0, 0, 0)); lane.set_actor_label('ML2_StarLane')
o, e = lane.get_actor_bounds(False); b = s.get_bounding_box()
P('mesh', [round(v) for v in (b.min.x, b.max.x, b.min.y, b.max.y, b.min.z, b.max.z)], 'world', [round(o.x - e.x), round(o.x + e.x), round(o.y - e.y), round(o.y + e.y), round(o.z + e.z)], [str(m.material_slot_name) for m in mats])
