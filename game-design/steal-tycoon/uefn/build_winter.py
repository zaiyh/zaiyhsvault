# DEEP FREEZE, the winter event (zaiyh 2026-12-23 "start the winter event"). PART: 'measure' (writes where everything stands for blender/snow_cover.py),
# 'assets' (snow mesh, textures, materials, prop), 'place' (the prop and event sky 7), 'wire' (after the Verse compile). Safe to run again.
# If anything snow lies on is moved: measure, blender/snow_cover.py, assets.
import json
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
PART = globals().get('PART', 'assets'); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; save = lambda a: EAL.save_loaded_asset(a, False)
acts = lambda: {a.get_actor_label(): a for a in S.get_all_level_actors()}
if PART == 'measure':
    KEEP = {'SM_MutantTree', 'SM_MutantPlanter', 'SM_TheMachine', 'SM_WheelStand', 'SM_FuseMachine', 'SM_StarGate', 'SM_SkylineA', 'SM_SkylineB', 'SM_SkylineC', 'SM_BeltEnd', 'SM_BorderPillar', 'SM_LabPodGlass', 'SM_GearStall', 'SM_LabStoreStall', 'SM_RebirthShop', 'SM_Kiosk', 'SM_WavePortal'}; out = []
    for a in S.get_all_level_actors():
        for c in a.get_components_by_class(X.StaticMeshComponent):
            m = c.get_editor_property('static_mesh'); n = m.get_name() if m else ''
            if (n in KEEP or n.startswith('SM_BorderWall_')) and a.get_actor_bounds(False)[0].z > 1000: t = c.get_world_transform(); q = t.rotation; out.append(dict(mesh=n, label=a.get_actor_label(), loc=t.translation.to_tuple(), quat=[q.x, q.y, q.z, q.w], scale=t.scale3d.to_tuple()))
    json.dump(dict(actors=out), open(V + 'blender/out/snow/places.json', 'w')); P(len(out), 'things to snow on; missing:', KEEP - {o['mesh'] for o in out})
if PART == 'assets':
    def imp(f, d, n, opt=None):
        k = X.AssetImportTask(); k.filename = V + f; k.destination_path = R + '/' + d; k.destination_name = n; k.automated = True; k.replace_existing = True; k.save = False; k.options = opt; at.import_asset_tasks([k]); return X.load_asset(f'{R}/{d}/{n}')
    t, tn = imp('uefn/tex/T_Snow.png', 'Materials', 'T_Snow'), imp('uefn/tex/T_Snow_N.png', 'Materials', 'T_Snow_N'); tn.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); tn.set_editor_property('srgb', False); save(t); save(tn)
    p = R + '/Materials/M_Snow'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_Snow', R + '/Materials', X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m); bad = []
    def E(c, *ins, **k):
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, s in ins:
            n, o = s if isinstance(s, tuple) else (s, '')
            if not ML.connect_material_expressions(n, o, e, pin): bad.append((c, pin))
        return e
    out = lambda e, pin, prop: ML.connect_material_property(e, pin, getattr(X.MaterialProperty, 'MP_' + prop))
    col = E('Multiply', ('A', (E('TextureSample', texture=t), 'RGB')), ('B', E('VectorParameter', parameter_name='Tint', default_value=X.LinearColor(.74, .80, .90, 1)))); out(col, '', 'BASE_COLOR')   # under pure white, or the bright skies burn it out
    out(E('TextureSample', texture=tn, sampler_type=X.MaterialSamplerType.SAMPLERTYPE_NORMAL), 'RGB', 'NORMAL'); out(E('ScalarParameter', parameter_name='Rough', default_value=.82), '', 'ROUGHNESS'); out(E('ScalarParameter', parameter_name='Shine', default_value=.35), '', 'SPECULAR')
    ML.recompile_material(m); save(m); q = R + '/Materials/MI_Ice'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('MI_Ice', R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, m)
    ML.set_material_instance_vector_parameter_value(i, 'Tint', X.LinearColor(.42, .74, .95, 1)); ML.set_material_instance_scalar_parameter_value(i, 'Rough', .12); ML.set_material_instance_scalar_parameter_value(i, 'Shine', .9); ML.update_material_instance(i); save(i)
    o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; d = o.static_mesh_import_data; d.combine_meshes = True; d.generate_lightmap_u_vs = False; d.set_editor_property('auto_generate_collision', False); d.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    sm = imp('blender/out/snow/SM_SnowCover.fbx', 'Props', 'SM_SnowCover', o); sm.set_material(0, m); sm.set_material(1, i); sm.get_editor_property('body_setup').set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX); save(sm)
    q = R + '/Props/PB_SnowCover'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/PB_Universe', q); X.BlueprintEditorLibrary.compile_blueprint(bp); cdo = X.get_default_object(X.load_object(None, q + '.PB_SnowCover_C')); cdo.set_editor_property('static_mesh', sm); X.BlueprintEditorLibrary.compile_blueprint(bp); save(bp)
    ss = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); b = sm.get_bounding_box(); P('bad links', bad, 'tris', sm.get_num_triangles(0), 'shapes', ss.get_simple_collision_count(sm), 'nanite', sm.get_editor_property('nanite_settings').enabled, 'slots', [str(x.material_slot_name) for x in sm.static_materials], 'box', [round(v) for v in b.min.to_tuple() + b.max.to_tuple()])
if PART == 'place':
    A = acts(); a = A.get('ML2_SnowCover') or S.spawn_actor_from_object(X.load_asset(R + '/Props/PB_SnowCover'), X.Vector(0, 0, 0)); a.modify(); a.set_actor_label('ML2_SnowCover'); a.set_actor_location(X.Vector(0, 0, 0), False, True); a.set_actor_rotation(X.Rotator(0, 0, 0), True); a.set_actor_scale3d(X.Vector(1, 1, 1))
    c = a.get_component_by_class(X.StaticMeshComponent); b = a.get_actor_bounds(False); P('snow', c.static_mesh.get_name(), 'from', [round(v) for v in (b[0] - b[1]).to_tuple()], 'to', [round(v) for v in (b[0] + b[1]).to_tuple()], 'collision', c.get_collision_enabled())
if PART == 'sky':   # a clear winter sunrise: low pale-gold sun, pink at the horizon, icy blue above, blue in the shadows so the snow has shape
    T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; col = lambda *c: f'(R={c[0]},G={c[1]},B={c[2]},A=1.0)'; A = acts(); a = A.get('ML2_EventSky7') or S.duplicate_actor(A['ML2_EventSky4']); a.modify(); a.set_actor_label('ML2_EventSky7'); d = {'refPath': a.get_path_name()}; bad = []
    want = {'Day Night Cycle Mode': 'FIXED TIME', 'Day Night Cycle Time': '16.6', 'Override Sunlight': 'on', 'Sunlight Intensity': 6.5, 'Sunlight Color': col(1, .80, .62), 'Override Skylight': 'on', 'Skylight Intensity': 2.6, 'Skylight Color': col(.52, .70, 1),
            'Override Sky': 'on', 'Sky Gradient Blend': 1.0, 'Sky Gradient Low Color': col(1, .52, .46), 'Sky Gradient Mid Color': col(.20, .46, .90), 'Sky Gradient High Color': col(.03, .12, .42), 'Fog Color': col(.42, .55, .85), 'Fog Density': .004, 'Fog Max Opacity': .15,
            'Star Brightness': 0, 'Moon Size': .1, 'Override Clouds': 'on', 'Cloud Light Color': col(1, .80, .74), 'Cloud Shadow Color': col(.30, .42, .75), 'Cloud Coverage': .04, 'Cloud Lighting Brightness': 1.5}
    for only in ({k for k in want if 'Mode' in k or 'Override' in k}, None):
        ol = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}
        for k, v in want.items():
            if only and k not in only: continue
            o = ol[k]; val = {str(x['label']).lower(): x['value'] for x in (o['allowedValues'] or [])}.get(str(v).lower(), str(v))
            try: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=val)
            except Exception as e: bad.append((k, str(e)[:70]))
    P('sky 7 problems', bad)
if PART == 'wire':
    A = acts(); OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; dev.modify(); sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    await setp({'EventSkies': []}); await setp({'EventSkies': [ref(f'ML2_EventSky{i}') for i in range(8)], 'SnowCover': ref('ML2_SnowCover')})
    got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['EventSkies', 'SnowCover', 'Rain', 'UniverseDome', 'WaveSkies', 'JarProps', 'FirstEvent', 'EventSeconds', 'EventGap', 'MeltdownTestAt'])); P({k: ([str(q)[-18:-2] for q in v] if k == 'EventSkies' else len(v) if isinstance(v, list) else str(v)[-40:]) for k, v in got.items()})
