# zaiyh 2026-12-21 (playtest 4, plan approved): the luck (star) gate stands beside the main machine (MLM_TheMachine, front
# x 68), facing down the belt, and its lane curves into the main belt. Re-imports SM_StarLane v2 (blender/star_lane_mesh.py,
# GX = -300, rounded corner), puts the real SM_StarGate back on the gate (it was showing the SM_Aura placeholder in game).
# Verse walks Start = gate -> Corner (StarMergeAt) -> belt, so moving the gate moves the path. modify() first so it saves.
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); EAL = X.EditorAssetLibrary
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/starlane/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
S = X.get_editor_subsystem(X.EditorActorSubsystem)
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
sm.set_editor_property('build_nanite', False)
t = X.AssetImportTask(); t.filename = f'{B}SM_StarLane.fbx'; t.destination_path = D; t.destination_name = 'SM_StarLane'
t.automated = True; t.save = True; t.replace_existing = True; t.options = ui
at.import_asset_tasks([t])
s = X.load_asset(f'{D}/SM_StarLane'); mats = s.static_materials
for k, m in enumerate(mats):
    m.material_interface = X.load_asset(f'{D}/MI_StarCarpet') if str(m.material_slot_name).startswith('Carpet') else X.load_asset(f'{D}/MI_Lab_Trim'); mats[k] = m
s.static_materials = mats
bs = s.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
s.set_editor_property('body_setup', bs); EAL.save_loaded_asset(s)
gm = X.load_asset('/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/SM_StarGate')
for a in S.get_all_level_actors():
    l = a.get_actor_label()
    if l == 'ML2_StarLane': S.destroy_actor(a)
    elif l == 'ML2_StarGate':
        a.modify(); c = a.get_components_by_class(X.StaticMeshComponent)[0]; c.modify()
        c.set_static_mesh(gm); a.set_actor_location(X.Vector(-300, 1750, 1152), False, False)
        o, e = a.get_actor_bounds(False); P('gate', c.static_mesh.get_name(), a.get_actor_rotation().yaw, [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y, o.z + e.z)])
lane = S.spawn_actor_from_object(s, X.Vector(-2450, 1750, 1152), X.Rotator(0, 0, 0)); lane.set_actor_label('ML2_StarLane')
o, e = lane.get_actor_bounds(False); P('lane', [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y, o.z + e.z)], [str(m.material_slot_name) for m in mats])
