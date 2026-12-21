# Look plan 5: MONSTER LAB sign on the main machine's mouth housing (roof z 2088), and the 8 lab spawns moved from 90 cm in
# front of their own wall to the door lane, turned to the belt and the sign. Hub spawns untouched. Safe to re-run.
import math
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem)
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/titlesign/'
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'; at = X.AssetToolsHelpers.get_asset_tools()
for n, c in (('MI_Sign_Green', (0.06, 0.62, 0.01)), ('MI_Sign_Pink', (0.75, 0.01, 0.28))):
    m = X.load_asset(f'{D}/{n}') or EAL.duplicate_asset(f'{D}/MI_Lab_Glow', f'{D}/{n}')
    ML.set_material_instance_vector_parameter_value(m, 'Color', X.LinearColor(*c, 1.0)); ML.set_material_instance_scalar_parameter_value(m, 'Emit', 0.6)
    ML.update_material_instance(m); EAL.save_loaded_asset(m)
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
sm.set_editor_property('build_nanite', False)
t = X.AssetImportTask(); t.filename = B + 'SM_TitleSign.fbx'; t.destination_path = D; t.destination_name = 'SM_TitleSign'
t.automated = True; t.save = True; t.replace_existing = True; t.options = ui; at.import_asset_tasks([t])
s = X.load_asset(f'{D}/SM_TitleSign'); mats = s.static_materials
MAP = {'Green': 'MI_Sign_Green', 'Pink': 'MI_Sign_Pink', 'Trim': 'MI_Lab_Trim', 'Glow': 'MI_Lab_Glow'}
for k, q in enumerate(mats): q.material_interface = X.load_asset(f"{D}/{MAP[str(q.material_slot_name).split('_')[0]]}"); mats[k] = q
s.modify(); s.static_materials = mats; EAL.save_loaded_asset(s, False)
A = {}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: continue
if 'ML2_TitleSign' in A: S.destroy_actor(A['ML2_TitleSign'])
g = S.spawn_actor_from_object(s, X.Vector(-60, 0, 2086), X.Rotator(0, 0, 0)); g.set_actor_label('ML2_TitleSign')
o, e = g.get_actor_bounds(False); P('sign', [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y, o.z - e.z, o.z + e.z)])
for L in range(8):
    a = A[f'ML2_L{L}_Spawn']; a.modify(); [c.modify() for c in a.get_components_by_class(X.SceneComponent)]
    x = A[f'MLM_L{L}_Pod'].get_actor_location().x; sg = -1 if L < 4 else 1; y = sg * 1900
    yaw = min(math.degrees(math.atan2(1900, -60 - x)), 142.0) * -sg
    a.set_actor_location_and_rotation(X.Vector(x, y, 1152), X.Rotator(roll=0, pitch=0, yaw=yaw), False, False)
    p = a.get_actor_location(); P(a.get_actor_label(), round(p.x), round(p.y), round(p.z), 'yaw', round(a.get_actor_rotation().yaw))
