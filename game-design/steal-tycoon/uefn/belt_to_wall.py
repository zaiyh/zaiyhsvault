# zaiyh playtest 4 (4:44): the belt runs to the far wall and ends in SM_BeltEnd (blender/belt_end_mesh.py) instead of a plain
# block. One more real belt piece (ML2_BeltSeg13), BeltLength 13200 -> 14072 so monsters vanish behind the curtain
# (BeltSeconds stays 30: about 7 % faster; the 9 belt buttons are already just enough for 30 s). Safe to re-run.
import json
X = unreal; EAL = X.EditorAssetLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem)
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/beltend/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
sm.set_editor_property('build_nanite', False)
t = X.AssetImportTask(); t.filename = f'{B}SM_BeltEnd.fbx'; t.destination_path = D; t.destination_name = 'SM_BeltEnd'
t.automated = True; t.save = True; t.replace_existing = True; t.options = ui
X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
s = X.load_asset(f'{D}/SM_BeltEnd'); mats = s.static_materials
for k, m in enumerate(mats):
    m.material_interface = X.load_asset(f'{D}/MI_Lab_' + str(m.material_slot_name).split('_')[0].split('.')[0]); assert m.material_interface; mats[k] = m
s.static_materials = mats
bs = s.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
s.set_editor_property('body_setup', bs); EAL.save_loaded_asset(s)
A = {}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: continue
if 'ML2_BeltEnd' in A: S.destroy_actor(A['ML2_BeltEnd'])
e = S.spawn_actor_from_object(s, X.Vector(13230, 0, 1152), X.Rotator(0, 0, 0)); e.set_actor_label('ML2_BeltEnd')
cap = A['MLM_BeltEndCap']                                              # old block: parked under the map, not deleted
cap.modify(); [c.modify() for c in cap.get_components_by_class(X.SceneComponent)]; cap.set_actor_location(X.Vector(12860, 0, -5000), False, False)
seg = A.get('ML2_BeltSeg13')
if not seg:
    seg = S.duplicate_actor(A['ML2_BeltSeg12'], None, X.Vector(1024, 0, 0)); seg.set_actor_label('ML2_BeltSeg13'); A['ML2_BeltSeg13'] = seg
dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; dev.modify()
TB = 'EditorToolset.ObjectToolset.'
sp = json.loads(await call_tool(TB + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
await call_tool(TB + 'SetProperties', instance={'refPath': sp}, values=json.dumps({'BeltSegs': []}), bOverrideUnchangedValues=True)
await call_tool(TB + 'SetProperties', instance={'refPath': sp}, values=json.dumps({'BeltLength': 14072.0, 'BeltSegs': [{'refPath': A[f'ML2_BeltSeg{i}'].get_path_name()} for i in range(14)]}), bOverrideUnchangedValues=True)
v = json.loads(await call_tool(TB + 'GetProperties', instance={'refPath': sp}, properties=['BeltLength', 'BeltSegs']))
P('BeltLength', v['BeltLength'], 'segs', len(v['BeltSegs']), v['BeltSegs'][-1])
for a in (e, seg):
    o, b = a.get_actor_bounds(False); P(a.get_actor_label(), [round(q) for q in (o.x - b.x, o.x + b.x, o.y - b.y, o.y + b.y, o.z - b.z, o.z + b.z)])
P([str(m.material_slot_name) + '=' + m.material_interface.get_name() for m in s.static_materials])
