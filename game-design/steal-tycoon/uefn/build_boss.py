# The Spiral Man boss event (zaiyh 2026-12-23: option C, he climbs over the wall; new animations; universe sky; he drops mini universes).
# Run inside UEFN, safe to run again. PART: 'assets' (clips from blender/boss_anims.py, meshes from blender/boss_mesh_hd.py, props from blender/boss_props.py) | 'place' | 'wire'.
# Needs build_universe.py and boss_sky.py first. The fight itself: verse/boss_fight.verse.
import json
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem)
V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'; D = R + '/Spiralord_Meshy'; BP = X.BlueprintEditorLibrary; AL = X.AnimationLibrary
PART = globals().get('PART', 'assets'); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; save = lambda a: EAL.save_loaded_asset(a, False)
def imp(f, d, name, opts=None):
    t = X.AssetImportTask(); t.filename = V + f; t.destination_path = d; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{d}/{name}')
def find(pre): return {a.get_actor_label(): a for a in S.get_all_level_actors() if a.get_actor_label().startswith(pre)}
CLIPS = ('Enter', 'Fight', 'Fall'); ORBS = 10
if PART == 'assets':
    walk = X.load_asset(D + '/SK_SpiralordWalk_Anim'); idle = X.load_asset(D + '/SK_SpiralordMeshy')
    sds = X.get_engine_subsystem(X.SubobjectDataSubsystem); L = X.SubobjectDataBlueprintFunctionLibrary
    def monster(name, sk, anim, loop, dress=None):                                 # scale 1 = 2.3 m tall, like the model
        q = f'{R}/Props/{name}'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/Monsters/PB_Mon_Spiralord', q)   # deleting it would also delete the placed ones
        o = [o for o in (L.get_object(L.get_data(h)) for h in sds.k2_gather_subobject_data_for_blueprint(bp)) if o and o.get_name().startswith('Monster')][0]
        o.set_editor_property('skeletal_mesh_asset', sk); a = o.get_editor_property('animation_data'); a.set_editor_property('anim_to_play', anim); a.set_editor_property('saved_looping', loop); a.set_editor_property('saved_playing', True); o.set_editor_property('animation_data', a)
        k = idle.get_bounds().box_extent.z / sk.get_bounds().box_extent.z if 'Statue' in sk.get_name() else idle.get_bounds().box_extent.z / X.load_asset(D + '/SK_SpiralordWalk').get_bounds().box_extent.z; o.set_editor_property('relative_scale3d', X.Vector(k, k, k)); o.set_editor_property('bounds_scale', 1.6); o.set_collision_enabled(X.CollisionEnabled.NO_COLLISION)
        if dress: o.set_editor_property('override_materials', [dress])
        BP.compile_blueprint(bp); save(bp); return round(k, 3)
    # his skin for the fight: players stand at his feet, so sharp little stars (tiled) shine out of the dark galaxy parts, not the gold trim. No normal map: it was baked for the blocky mesh and brings its facets back
    q = D + '/M_BossSkin'; m = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('M_BossSkin', D, X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m); m.set_editor_property('used_with_skeletal_mesh', True)
    def E(c, *ins, **k):
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, n in ins: n, o = n if isinstance(n, tuple) else (n, ''); assert ML.connect_material_expressions(n, o, e, pin), (c, pin)
        return e
    COL, MSK = (getattr(X.MaterialSamplerType, 'SAMPLERTYPE_' + t) for t in ('COLOR', 'MASKS')); T = lambda t, kind, *i: E('TextureSample', *i, texture=X.load_asset(t), sampler_type=kind); mul = lambda a, b: E('Multiply', ('A', a), ('B', b)); num = lambda a, v: E('Multiply', ('A', a), const_b=v)
    hd = imp('uefn/tex/T_SpiralordHD.png', R + '/Spiralord_Boss', 'T_SpiralordHD'); save(hd); col = T(R + '/Spiralord_Boss/T_SpiralordHD', COL); st = lambda tile, sx, sy: T(R + '/Map/Sky/T_UniStars', MSK, ('UVs', E('Panner', ('Coordinate', E('TextureCoordinate', u_tiling=tile, v_tiling=tile)), speed_x=sx, speed_y=sy)))
    # playtest 5: gold trim (R), soft shadow (G) and galaxy brightness (B) are painted on the points of the model, so he stays sharp when the picture is blurry on Textures LOW
    vc = E('VertexColor'); C3 = lambda *c: E('Constant3Vector', constant=X.LinearColor(*c, 1)); mix = lambda a, b, k: E('LinearInterpolate', ('A', a), ('B', b), ('Alpha', k)); sat = lambda a: E('Saturate', ('', a))
    gold = sat(num(E('Subtract', ('A', (vc, 'R')), const_b=.38), 4.2)); dark = E('OneMinus', ('', gold)); ao = mix(E('Constant', r=.35), E('Constant', r=1.0), (vc, 'G'))
    s1, s2 = st(7.0, .004, .002), st(4.0, -.003, .003)
    stars = mul(mul(E('Add', ('A', num((s1, 'R'), 2.6)), ('B', num((s2, 'G'), 5.0))), dark), E('Constant3Vector', constant=X.LinearColor(.85, .80, 1.25, 1)))
    rim = mul(E('Fresnel', exponent=3.2, base_reflect_fraction=.0), E('Constant3Vector', constant=X.LinearColor(.26, .08, .75, 1)))
    space = mul(E('Power', ('Base', (col, 'RGB')), const_exponent=1.25), C3(1.0, .85, 1.35)); swirl = mul(E('Power', ('Base', (vc, 'B')), const_exponent=2.2), C3(.55, .20, 1.25))
    ML.connect_material_property(mul(mix(space, C3(1.0, .60, .17), gold), ao), '', X.MaterialProperty.MP_BASE_COLOR); ML.connect_material_property(num(gold, .55), '', X.MaterialProperty.MP_METALLIC); ML.connect_material_property(mix(E('Constant', r=.5), E('Constant', r=.27), gold), '', X.MaterialProperty.MP_ROUGHNESS)
    ML.connect_material_property(E('Add', ('A', E('Add', ('A', mul(mix(E('Add', ('A', num(swirl, .10)), ('B', num(space, .30))), C3(.16, .085, .02), gold), ao)), ('B', rim))), ('B', stars)), '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.recompile_material(m); save(m); skin = m; P('skin cost', ML.get_statistics(m).num_pixel_shader_instructions)
    ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = False; ui.import_mesh = True; ui.import_as_skeletal = True; ui.mesh_type_to_import = X.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeletal_mesh_import_data.vertex_color_import_option = X.VertexColorImportOption.REPLACE
    B = R + '/Spiralord_Boss'; own = B + '/SK_SpiralordBoss_Skeleton'                             # his own skeleton: UEFN drops the root bone 'Armature' from Blender files, so his mesh doesn't fit the walk's (Meshy's own file)
    if EAL.does_asset_exist(own): ui.skeleton = X.load_asset(own)
    mesh = imp('blender/out/boss/SK_SpiralordBoss.fbx', B, 'SK_SpiralordBoss', ui); ms = mesh.materials
    k = X.SkeletonModifier(); k.set_skeletal_mesh(mesh); bones = {str(b).lower() for b in k.get_all_bone_names()}; assert mesh.skeleton.get_name() == 'SK_SpiralordBoss_Skeleton', mesh.skeleton.get_name(); save(mesh.skeleton)
    for i in range(len(ms)): k = ms[i]; k.material_interface = skin; ms[i] = k
    mesh.modify(); mesh.materials = ms; save(mesh); P('boss mesh', [round(v) for v in mesh.get_bounds().box_extent.to_tuple()], mesh.skeleton.get_name())
    for c in CLIPS:
        ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = True; ui.import_mesh = False; ui.import_as_skeletal = True; ui.mesh_type_to_import = X.FBXImportType.FBXIT_ANIMATION; ui.skeleton = mesh.skeleton
        a = imp(f'blender/out/boss/A_Boss_{c}.fbx', B, 'A_Boss_' + c, ui); names = [str(n) for n in AL.get_animation_track_names(a)]; root = names[0]; n = AL.get_num_frames(a); assert {n_.lower() for n_ in names} == bones, (c, 'moves other bones than his mesh has', names)
        w, m = AL.get_bone_pose_for_frame(walk, root, 0, False), AL.get_bone_pose_for_frame(a, root, 0, False); fix = 'root ok'
        if abs(w.scale3d.x - m.scale3d.x) > .01:                       # an animation imported on its own loses the root bone's x100 (import_walks.py)
            ps = [AL.get_bone_pose_for_frame(a, root, i, False) for i in range(n + 1)]; a.modify(); a.controller.set_bone_track_keys(root, [p.translation for p in ps], [p.rotation for p in ps], [w.scale3d] * (n + 1)); fix = 'root scale fixed'
        save(a); P(c, n, 'frames', round(a.get_play_length(), 2), 's', root, len(names), 'tracks,', fix, 'prop', monster('PB_Boss_' + c, mesh, a, c == 'Fight'), 'root turn', [round(v) for v in w.rotation.rotator().to_tuple()], [round(v) for v in m.rotation.rotator().to_tuple()])
    ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = True; ui.import_mesh = True; ui.import_as_skeletal = True; ui.mesh_type_to_import = X.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeletal_mesh_import_data.vertex_color_import_option = X.VertexColorImportOption.REPLACE
    if EAL.does_asset_exist(B + '/SK_SpiralordStatue_Skeleton'): ui.skeleton = X.load_asset(B + '/SK_SpiralordStatue_Skeleton')
    st_ = imp('blender/out/boss/SK_SpiralordStatue.fbx', B, 'SK_SpiralordStatue', ui); an = X.load_asset(B + '/SK_SpiralordStatue_Anim'); [save(q) for q in (st_, st_.skeleton, an)]
    P('statue', [round(v) for v in st_.get_bounds().box_extent.to_tuple()], 'was', [round(v) for v in idle.get_bounds().box_extent.to_tuple()], round(an.get_play_length(), 2), 's')
    monster('PB_BossStatue', st_, an, True, skin)       # same skin, so nobody sees the statue turn into the boss
    for g in find('ML2_Design_Giant').values():                                    # the placed one keeps its own copy of the clip setting
        c = g.get_component_by_class(X.SkeletalMeshComponent); g.modify(); c.modify(); q = c.get_editor_property('animation_data'); q.set_editor_property('anim_to_play', an); q.set_editor_property('saved_looping', True); q.set_editor_property('saved_playing', True); c.set_editor_property('animation_data', q); P('placed statue', c.get_editor_property('skeletal_mesh_asset').get_name(), c.get_editor_property('animation_data').get_editor_property('anim_to_play').get_name())
    # the glass of a mini universe: almost clear in the middle, a bright violet rim that breathes
    p = R + '/Map/Sky/M_UniGlass'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_UniGlass', R + '/Map/Sky', X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m)
    m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('blend_mode', X.BlendMode.BLEND_ADDITIVE)
    def E(c, *ins, **k):
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, n in ins: assert ML.connect_material_expressions(n, '', e, pin), (c, pin)
        return e
    f = E('Fresnel', exponent=2.4, base_reflect_fraction=.03); beat = E('Add', ('A', E('Multiply', ('A', E('Sine', ('', E('Time')), period=1.6)), const_b=.25)), const_b=1.0)
    c = E('LinearInterpolate', ('A', E('Constant3Vector', constant=X.LinearColor(.35, .10, 1.6, 1))), ('B', E('Constant3Vector', constant=X.LinearColor(1.5, 1.2, 3.2, 1))), ('Alpha', E('Power', ('Base', f), const_exponent=3.0)))
    ML.connect_material_property(E('Multiply', ('A', E('Multiply', ('A', c), ('B', f))), ('B', beat)), '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.recompile_material(m); save(m)
    o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; i = o.static_mesh_import_data; i.combine_meshes = True; i.generate_lightmap_u_vs = False; i.auto_generate_collision = False
    MAT = {'Sky': '/Map/Sky/M_Universe', 'Galaxy': '/Map/Sky/M_UniGalaxy', 'Glass': '/Map/Sky/M_UniGlass', 'Wave': '/Materials/MI_Wave_Shadow'}
    for name in ('MiniUniverse', 'BossRing', 'Universe'):
        sm = X.load_asset(R + '/Map/Sky/SM_Universe') if name == 'Universe' else imp(f'blender/out/SM_{name}.fbx', R + '/Props', 'SM_' + name, o); sm.modify()
        for k, q in enumerate(sm.static_materials): sm.set_material(k, X.load_asset(R + MAT[str(q.material_slot_name)]))
        X.EditorStaticMeshLibrary.remove_collisions(sm); save(sm); q = f'{R}/Props/PB_{name}'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/PB_WaveWall', q); BP.compile_blueprint(bp)
        cdo = X.get_default_object(X.load_object(None, f'{q}.PB_{name}_C')); cdo.set_editor_property('static_mesh', sm); BP.compile_blueprint(bp); save(bp); b = sm.get_bounding_box(); P(name, [round(v) for v in b.max.to_tuple()], cdo.get_editor_property('static_mesh').get_name())
    ro = {'Boss_Roar': 'Boss_Roar', 'Mini_Grab': 'Mini_Grab'}
    for f in ro: save(imp(f'uefn/sfx/{f}.wav', R + '/Audio', f))
if PART == 'place':
    [S.destroy_actor(a) for n, a in {**find('ML2_Boss'), **find('ML2_Mini'), **find('ML2_Universe'), **find('ML2_Design_Giant')}.items()]
    async def put(asset, label, loc, yaw=0, k=1):                       # everything but the statue waits under the map; the game hides it at the start
        await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=f'{R}/Props/{asset}.{asset}', name=label, xform={'translation': dict(zip('xyz', loc)), 'rotation': {'pitch': 0, 'yaw': yaw, 'roll': 0}, 'scale3D': {'x': k, 'y': k, 'z': k}})
        a = find(label)[label]; a.modify(); a.set_editor_property('is_spatially_loaded', False); a.set_folder_path('MonsterLab/Boss'); c = a.get_component_by_class(X.MeshComponent); c.modify(); c.set_editor_property('cast_shadow', False); return a
    g = await put('PB_BossStatue', 'ML2_Design_Giant', (15300, -2300, 1000), 90, 22); P('statue', type(g).__name__, [round(v) for v in g.get_actor_scale3d().to_tuple()], [round(v) for v in g.get_actor_bounds(False)[1].to_tuple()])
    u = await put('PB_Universe', 'ML2_Universe', (5500, 0, 0)); u.set_is_temporarily_hidden_in_editor(True)
    await put('PB_BossRing', 'ML2_BossRing', (12000, 0, -1450))
    for i in range(ORBS): await put('PB_MiniUniverse', f'ML2_Mini{i}', (9000 + 200 * i, 0, -1450))
    DD = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
    for n, f, vol in (('BossRoar', 'Boss_Roar', 1.0), ('MiniGrab', 'Mini_Grab', .8)):
        [S.destroy_actor(a) for a in find('ML2_Audio' + n).values()]; a = S.duplicate_actor(find('ML2_AudioAlert' if n == 'BossRoar' else 'ML2_AudioMeteorHit')['ML2_AudioAlert' if n == 'BossRoar' else 'ML2_AudioMeteorHit']); a.set_actor_label('ML2_Audio' + n); a.modify(); a.set_editor_property('audio', X.load_asset(R + '/Audio/' + f)); d = {'refPath': a.get_path_name()}
        o = {q['displayName']: q for q in J(await call_tool(DD + 'ListClassicDeviceOptions', devicePath=d))}; await call_tool(DD + 'SetClassicDeviceOption', devicePath=d, optionName=o['Volume']['name'], value=str(vol)); P(n, a.get_editor_property('audio').get_name(), {k: v['currentValue'] for k, v in o.items() if k in ('Can be Heard By', 'Loop Audio', 'Enable Volume Attenuation')})
    P(sorted({**find('ML2_Boss'), **find('ML2_Mini'), **find('ML2_Uni')}))
if PART == 'wire':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}; cls = lambda n: {'refPath': f'{R}/Props/{n}.{n}_C'}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    await setp({'EventSkies': [], 'MiniUniverses': []})
    new = {'EventSkies': [ref(f'ML2_EventSky{i}') for i in range(8)], 'MiniUniverses': [ref(f'ML2_Mini{i}') for i in range(ORBS)], 'UniverseDome': ref('ML2_Universe'), 'BossRing': ref('ML2_BossRing'), 'BossStatue': ref('ML2_Design_Giant'),
           'BossEnter': cls('PB_Boss_Enter'), 'BossFight': cls('PB_Boss_Fight'), 'BossFall': cls('PB_Boss_Fall'), 'BossRoar': ref('ML2_AudioBossRoar'), 'MiniGrab': ref('ML2_AudioMiniGrab')}
    await setp(new); got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new))); P({k: (len(v) if isinstance(v, list) else str(v)[-40:]) for k, v in got.items()})
