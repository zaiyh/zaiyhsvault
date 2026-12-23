# The four shop hands (blender/hands.py) into StealTycoon/Props: SM_Hand_<Name>, 2048 colour + 1024 glow, the slime paw's bump map,
# on M_Hand (colour + bump + a glow that breathes slowly). Run via MCP python; safe to run again. Then compile the Verse.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools()
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Props'; M = R + '/Materials'
G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/hands/'
if not EAL.does_asset_exist(M + '/M_Hand'):
    m = at.create_asset('M_Hand', M, X.Material, X.MaterialFactoryNew()); E = lambda c, x, y: ML.create_material_expression(m, c, x, y); P_ = X.MaterialProperty
    c = E(X.MaterialExpressionTextureSampleParameter2D, -800, -300); c.set_editor_property('parameter_name', 'Color'); c.texture = X.load_asset(D + '/T_SlapPaw_C')
    n = E(X.MaterialExpressionTextureSampleParameter2D, -800, 300); n.set_editor_property('parameter_name', 'Normal'); n.texture = X.load_asset(D + '/T_SlapPaw_N'); n.set_editor_property('sampler_type', X.MaterialSamplerType.SAMPLERTYPE_NORMAL)
    g = E(X.MaterialExpressionTextureSampleParameter2D, -800, 0); g.set_editor_property('parameter_name', 'Glow'); g.texture = X.load_asset(D + '/T_SlapPaw_C')
    r = E(X.MaterialExpressionScalarParameter, -400, 200); r.set_editor_property('parameter_name', 'Roughness'); r.set_editor_property('default_value', .3)
    w = E(X.MaterialExpressionScalarParameter, -700, 180); w.set_editor_property('parameter_name', 'GlowPower'); w.set_editor_property('default_value', 1.6)
    t = E(X.MaterialExpressionTime, -1000, 420); s = E(X.MaterialExpressionSine, -850, 420); s.set_editor_property('period', 2.4); q = E(X.MaterialExpressionMultiply, -700, 420); q.set_editor_property('const_b', .22)
    ML.connect_material_expressions(t, '', s, ''); ML.connect_material_expressions(s, '', q, 'A'); a = E(X.MaterialExpressionAdd, -560, 420); a.set_editor_property('const_b', .85); ML.connect_material_expressions(q, '', a, 'A')
    k = E(X.MaterialExpressionMultiply, -500, 60); ML.connect_material_expressions(g, 'RGB', k, 'A'); ML.connect_material_expressions(w, '', k, 'B')
    k2 = E(X.MaterialExpressionMultiply, -300, 60); ML.connect_material_expressions(k, '', k2, 'A'); ML.connect_material_expressions(a, '', k2, 'B')
    ML.connect_material_property(c, 'RGB', P_.MP_BASE_COLOR); ML.connect_material_property(n, 'RGB', P_.MP_NORMAL); ML.connect_material_property(r, '', P_.MP_ROUGHNESS); ML.connect_material_property(k2, '', P_.MP_EMISSIVE_COLOR)
    ML.recompile_material(m); EAL.save_loaded_asset(m, False)
def imp(f, name, mesh=False):
    t = X.AssetImportTask(); t.filename = G + f; t.destination_path = D; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if mesh:
        o = X.FbxImportUI(); o.import_mesh = True; o.import_as_skeletal = False; o.import_materials = False; o.import_textures = False
        o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.set_editor_property('auto_generate_collision', False); o.static_mesh_import_data.generate_lightmap_u_vs = False; t.options = o
    at.import_asset_tasks([t]); return X.load_asset(f'{D}/{name}')
flat = '/Engine/EngineMaterials/FlatNormal'
for nm in ('Frozen', 'Void', 'Demon', 'Spiral'):
    ms = imp(f'SM_Hand_{nm}.fbx', f'SM_Hand_{nm}', True); ms.modify()
    for slot, pre, size in (('Skin', 'T_Hand_', 2048), ('Bits', 'T_HandBits_', 512)):
        cc = imp(f'{pre}{nm}_C.png', f'{pre}{nm}_C'); ee = imp(f'{pre}{nm}_E.png', f'{pre}{nm}_E'); ee.set_editor_property('max_texture_size', min(size, 1024))
        nme = f'MI_Hand_{nm}' + ('' if slot == 'Skin' else 'Bits'); p = f'{D}/{nme}'
        if not EAL.does_asset_exist(p): at.create_asset(nme, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
        mi = X.load_asset(p); mi.modify(); ML.set_material_instance_parent(mi, X.load_asset(M + '/M_Hand'))
        for k, v in (('Color', cc), ('Glow', ee), ('Normal', X.load_asset(D + '/T_SlapPaw_N') if slot == 'Skin' else X.load_asset(flat))): ML.set_material_instance_texture_parameter_value(mi, k, v)
        ML.set_material_instance_scalar_parameter_value(mi, 'Roughness', {'Frozen': .16, 'Void': .3, 'Demon': .42, 'Spiral': .24}[nm]); ML.set_material_instance_scalar_parameter_value(mi, 'GlowPower', {'Frozen': .5, 'Void': 2.2, 'Demon': 2.6, 'Spiral': .7}[nm])
        ML.update_material_instance(mi); ms.set_material(ms.get_material_index(slot), mi)
        for x in (cc, ee, mi): EAL.save_loaded_asset(x, False)
    ms.get_editor_property('body_setup').set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX); X.EditorStaticMeshLibrary.remove_collisions(ms); EAL.save_loaded_asset(ms, False)
    b = ms.get_bounding_box(); P(nm, [round(getattr(b.max, k) - getattr(b.min, k)) for k in 'xyz'], ms.get_num_triangles(0), [str(s.material_slot_name) + ':' + s.material_interface.get_name() for s in ms.static_materials])
b = X.load_asset(D + '/SM_SlapPaw').get_bounding_box(); P('slime', [round(getattr(b.max, k) - getattr(b.min, k)) for k in 'xyz'])
S = X.get_editor_subsystem(X.EditorActorSubsystem)
for i, nm in enumerate(('SM_SlapPaw', 'SM_Hand_Frozen', 'SM_Hand_Void', 'SM_Hand_Demon', 'SM_Hand_Spiral')):
    for j, yaw in enumerate((0, 180)):
        a = S.spawn_actor_from_object(X.load_asset(f'{D}/{nm}'), X.Vector(20000 + i * 95, 0, 9000 - j * 80), X.Rotator(roll=0, pitch=0, yaw=yaw)); a.set_actor_label(f'THUMB_{nm}{j}')
