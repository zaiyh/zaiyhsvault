# The Mystery Jar (zaiyh 2026-12-23): mesh and clips from blender/mystery_jar.py, sounds from sfx/jar_sounds.py. Run inside UEFN, safe to run again.
# PART: 'assets' | 'place' (two sound devices) | 'wire' (after the Verse build). The rules: verse/jar_roll.verse, JarLoop/OpenJar in verse/monster_lab_game.verse.
import json
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem); BP = X.BlueprintEditorLibrary; AL = X.AnimationLibrary
V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'; D = R + '/MysteryJar'; Q = R + '/Props/MysteryJar'
PART = globals().get('PART', 'assets'); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; save = lambda a: EAL.save_loaded_asset(a, False)
TIER = {'Rare': (.03, .22, 1), 'Epic': (.42, .06, 1), 'Legendary': (1, .45, .015), 'Mythic': (1, .025, .045), 'Secret': (.035, .035, .055), 'Extraordinary': (1, .15, 0)}; CLIPS = ('Idle', 'Walk', 'Open')   # order = JarProps
def imp(f, d, name, opts=None):
    t = X.AssetImportTask(); t.filename = V + f; t.destination_path = d; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{d}/{name}')
def find(pre): return {a.get_actor_label(): a for a in S.get_all_level_actors() if a.get_actor_label().startswith(pre)}
if PART == 'assets':
    for n in ('Color', 'Mask'):
        t = imp(f'blender/out/jar/T_Jar_{n}.png', D, 'T_Jar_' + n); t.set_editor_property('srgb', n == 'Color')
        if n == 'Mask': t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_MASKS)
        save(t)
    q = D + '/M_MysteryJar'; m = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('M_MysteryJar', D, X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m); m.set_editor_property('used_with_skeletal_mesh', True)
    def E(c, *ins, **k):
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, n in ins: n, o = n if isinstance(n, tuple) else (n, ''); assert ML.connect_material_expressions(n, o, e, pin), (c, pin)
        return e
    ST = X.MaterialSamplerType; col = E('TextureSample', texture=X.load_asset(D + '/T_Jar_Color'), sampler_type=ST.SAMPLERTYPE_COLOR); msk = E('TextureSample', texture=X.load_asset(D + '/T_Jar_Mask'), sampler_type=ST.SAMPLERTYPE_MASKS)
    tint = E('VectorParameter', parameter_name='Tint', default_value=X.LinearColor(.42, .06, 1, 1)); mul = lambda a, b: E('Multiply', ('A', a), ('B', b))
    base = E('LinearInterpolate', ('A', (col, 'RGB')), ('B', mul((col, 'RGB'), tint)), ('Alpha', (msk, 'R'))); glow = mul(mul(base, (msk, 'G')), E('ScalarParameter', parameter_name='Glow', default_value=.4))
    ML.connect_material_property(base, '', X.MaterialProperty.MP_BASE_COLOR); ML.connect_material_property(glow, '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.connect_material_property(E('Constant', r=.28), '', X.MaterialProperty.MP_ROUGHNESS); ML.recompile_material(m); save(m)
    MI = {}
    for k, c in TIER.items():
        q = f'{D}/MI_Jar_{k}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('MI_Jar_' + k, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); i.modify(); ML.set_material_instance_parent(i, m); ML.set_material_instance_vector_parameter_value(i, 'Tint', X.LinearColor(*c, 1)); save(i); MI[k] = i
    ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = False; ui.import_mesh = True; ui.import_as_skeletal = True; ui.mesh_type_to_import = X.FBXImportType.FBXIT_SKELETAL_MESH; own = D + '/SK_MysteryJar_Skeleton'
    if EAL.does_asset_exist(own): ui.skeleton = X.load_asset(own)
    mesh = imp('blender/out/jar/SK_MysteryJar.fbx', D, 'SK_MysteryJar', ui); ms = mesh.materials; assert len(ms) == 1, len(ms); k = ms[0]; k.material_interface = MI['Epic']; ms[0] = k; mesh.modify(); mesh.materials = ms; save(mesh.skeleton); save(mesh)
    k = X.SkeletonModifier(); k.set_skeletal_mesh(mesh); bones = [str(b) for b in k.get_all_bone_names()]; rest = k.get_bone_transform(bones[0], False); b = mesh.get_bounds(); P('mesh', mesh.skeleton.get_name(), len(bones), 'bones', bones[:3], 'size', [round(2 * v) for v in b.box_extent.to_tuple()], 'middle', [round(v) for v in b.origin.to_tuple()], 'root scale', round(rest.scale3d.x, 3))
    an = {}
    for c in CLIPS:
        ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = True; ui.import_mesh = False; ui.import_as_skeletal = True; ui.mesh_type_to_import = X.FBXImportType.FBXIT_ANIMATION; ui.skeleton = mesh.skeleton
        a = an[c] = imp(f'blender/out/jar/A_Jar_{c}.fbx', D, 'A_Jar_' + c, ui); names = [str(n) for n in AL.get_animation_track_names(a)]; assert {n.lower() for n in names} == {n.lower() for n in bones}, (c, names); p = AL.get_bone_pose_for_frame(a, bones[0], 0, False); assert abs(p.scale3d.x - rest.scale3d.x) < .01, (c, p.scale3d.x); save(a); P(c, round(a.get_play_length(), 2), 's')
    sds = X.get_engine_subsystem(X.SubobjectDataSubsystem); L = X.SubobjectDataBlueprintFunctionLibrary
    for t in TIER:
        for c in CLIPS:
            q = f'{Q}/PB_Jar_{t}_{c}'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/Monsters/PB_Mon_Spiralord', q)
            o = [o for o in (L.get_object(L.get_data(h)) for h in sds.k2_gather_subobject_data_for_blueprint(bp)) if o and o.get_name().startswith('Monster')][0]; was = (o.get_editor_property('relative_location').to_tuple(), o.get_editor_property('relative_rotation').to_tuple())
            o.set_editor_property('skeletal_mesh_asset', mesh); a = o.get_editor_property('animation_data'); a.set_editor_property('anim_to_play', an[c]); a.set_editor_property('saved_looping', c != 'Open'); a.set_editor_property('saved_playing', True); o.set_editor_property('animation_data', a); o.set_editor_property('override_materials', [MI[t]])
            o.set_editor_property('relative_location', X.Vector(0, 0, 0)); o.set_editor_property('relative_scale3d', X.Vector(1, 1, 1)); o.set_editor_property('bounds_scale', 6.0 if c == 'Open' else 1.6); o.set_collision_enabled(X.CollisionEnabled.NO_COLLISION); BP.compile_blueprint(bp); save(bp)
    P('18 props, Spiralord part sat at', was); [save(imp(f'uefn/sfx/{f}.wav', R + '/Audio', f)) for f in ('Jar_Rattle', 'Jar_Burst')]
if PART == 'place':
    DD = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
    for n, f, vol in (('JarRattle', 'Jar_Rattle', .7), ('JarBurst', 'Jar_Burst', .9)):
        [S.destroy_actor(a) for a in find('ML2_Audio' + n).values()]; a = S.duplicate_actor(find('ML2_AudioMeteorHit')['ML2_AudioMeteorHit']); a.set_actor_label('ML2_Audio' + n); a.modify(); a.set_editor_property('audio', X.load_asset(R + '/Audio/' + f)); d = {'refPath': a.get_path_name()}
        o = {q['displayName']: q for q in J(await call_tool(DD + 'ListClassicDeviceOptions', devicePath=d))}; await call_tool(DD + 'SetClassicDeviceOption', devicePath=d, optionName=o['Volume']['name'], value=str(vol)); P(n, a.get_editor_property('audio').get_name(), {k: v['currentValue'] for k, v in o.items() if any(w in k for w in ('Heard', 'Loop', 'Attenuation', 'Distance', 'Range'))})
if PART == 'wire':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    new = {'JarProps': [{'refPath': f'{Q}/PB_Jar_{t}_{c}.PB_Jar_{t}_{c}_C'} for t in TIER for c in CLIPS], 'JarRattle': ref('ML2_AudioJarRattle'), 'JarBurst': ref('ML2_AudioJarBurst')}
    for v in ({'JarProps': []}, new): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new) + ['JarChance', 'JarSecs'])); P({k: ([str(x)[-32:-3] for x in v] if isinstance(v, list) else str(v)[-40:]) for k, v in got.items()})
