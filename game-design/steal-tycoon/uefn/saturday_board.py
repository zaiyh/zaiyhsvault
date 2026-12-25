# The Saturday board (LAB MELTDOWN, 2026-12-24): picture uefn/make_saturday_board.py, model blender/saturday_board.py. Run inside UEFN after the
# Verse build, safe to run again. Stands beside the Lucky Wheel like the update board in zaiyh's reference; the live text is ML2_BoardSign0/1, one per side (BoardSigns).
import json
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/SaturdayBoard'; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary
V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'; at = X.AssetToolsHelpers.get_asset_tools()
S = X.get_editor_subsystem(X.EditorActorSubsystem); sml = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
AT = (3875, 1250, 1150); OUT, UP, SC = 30, -50, 1.6   # board spot; how far the text stands off the middle, its height (it draws 115 cm x scale above itself) and scale
def imp(f, name, ui=None):
    t = X.AssetImportTask(); t.filename = V + f; t.destination_path = D; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if ui: t.options = ui
    at.import_asset_tasks([t]); return X.load_asset(f'{D}/{name}')
tex = imp('uefn/tex/T_SaturdayBoard.png', 'T_SaturdayBoard'); tex.set_editor_property('srgb', True); EAL.save_loaded_asset(tex, False)
q = D + '/M_SaturdayBoard'; m = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('M_SaturdayBoard', D, X.Material, X.MaterialFactoryNew())
m.modify(); ML.delete_all_material_expressions(m); s = ML.create_material_expression(m, X.MaterialExpressionTextureSample); s.set_editor_property('texture', tex)
def times(k):
    e = ML.create_material_expression(m, X.MaterialExpressionMultiply); e.set_editor_property('const_b', k); assert ML.connect_material_expressions(s, 'RGB', e, 'A'); return e
ML.connect_material_property(times(.45), '', X.MaterialProperty.MP_BASE_COLOR); ML.connect_material_property(times(.45), '', X.MaterialProperty.MP_EMISSIVE_COLOR)
r = ML.create_material_expression(m, X.MaterialExpressionConstant); r.set_editor_property('r', .6); ML.connect_material_property(r, '', X.MaterialProperty.MP_ROUGHNESS)
ML.recompile_material(m); EAL.save_loaded_asset(m, False)
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False; ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
d = ui.static_mesh_import_data; d.combine_meshes = True; d.auto_generate_collision = False; d.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS); d.set_editor_property('build_nanite', False)
mesh = imp('blender/out/board/SM_SaturdayBoard.fbx', 'SM_SaturdayBoard', ui); ms = mesh.static_materials
for k, z in enumerate(ms): z.material_interface = X.load_asset({'Frame': R + '/Map/MI_Lab_Shell', 'Hazard': R + '/Map/MI_Lab_Hazard', 'Legs': R + '/Map/MI_Lab_Trim', 'Picture': q}[str(z.material_slot_name)]); ms[k] = z
mesh.modify(); mesh.static_materials = ms; b = mesh.get_editor_property('body_setup'); b.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); mesh.set_editor_property('body_setup', b)
n = sml.get_nanite_settings(mesh); n.set_editor_property('enabled', False); sml.set_nanite_settings(mesh, n, apply_changes=True); EAL.save_loaded_asset(mesh, False)

A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
for k in ('ML2_SaturdayBoard', 'ML2_BoardSign', 'ML2_BoardSign0', 'ML2_BoardSign1'):
    if k in A: S.destroy_actor(A[k])
a = S.spawn_actor_from_object(mesh, X.Vector(*AT), X.Rotator(0, 0, 0)); a.modify(); a.set_actor_label('ML2_SaturdayBoard'); a.set_folder_path('MonsterLab/Map/Hub')
DD = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; refs = []
for k, side in enumerate((-1, 1)):
    w = S.duplicate_actor(A['ML2_SpinSign']); w.modify(); w.set_actor_label(f'ML2_BoardSign{k}'); w.set_folder_path('MonsterLab/Map/Hub'); w.set_actor_scale3d(X.Vector(SC, SC, SC))
    w.set_actor_location_and_rotation(X.Vector(AT[0], AT[1] + side * OUT, AT[2] + UP), X.Rotator(0, 0, 0 if side < 0 else 180), False, False)
    ref = {'refPath': w.get_path_name()}; refs.append(ref); o = {z['displayName']: z for z in J(await call_tool(DD + 'ListClassicDeviceOptions', devicePath=ref))}
    for q, v in {'Text': 'STARTS IN  1d 19h', 'Text Color': '(R=1.0,G=0.85,B=0.2,A=1.0)'}.items(): await call_tool(DD + 'SetClassicDeviceOption', devicePath=ref, optionName=o[q]['name'], value=v)
OBJ = 'EditorToolset.ObjectToolset.'; dev = [z for z in A.values() if 'VerseDevice_C' in z.get_path_name() and 'monster_lab' in str(z.get_editor_property('Script'))][0]
sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
for v in ([], refs): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps({'BoardSigns': v}), bOverrideUnchangedValues=True)
P('wired', J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['BoardSigns'])), 'slots', [str(z.material_slot_name) + ':' + z.material_interface.get_name() for z in mesh.static_materials])
c, e = a.get_actor_bounds(False); P('board', [round(v) for v in (c.x - e.x, c.x + e.x, c.y - e.y, c.y + e.y, c.z - e.z, c.z + e.z)])
