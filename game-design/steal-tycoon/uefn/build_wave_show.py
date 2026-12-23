# The look and sound of a mutation wave and of an event starting (zaiyh 2026-12-22 "overwhelming"): the giant energy wave that sweeps
# down the map (SM_/PB_WaveWall, one MI_Wave_* colour each), belt colours and skies for the Frozen and Shadow waves, five sounds
# made in sfx/wave_sounds.py, and the wiring for verse/wave_show.verse. PART: 'assets' | 'devices' | 'wire'. Safe to run again.
import json
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
PART = globals().get('PART', 'assets'); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; save = lambda a: EAL.save_loaded_asset(a, False)
def imp(f, d, name, opts=None):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = d; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{d}/{name}')
LOOK = {  # deep, body, foam
    'Toxic': ((.02, .16, .01), (.18, .95, .05), (.85, 1, .45)), 'Frozen': ((.01, .10, .30), (.10, .55, 1), (.85, .97, 1)), 'Shadow': ((.012, .004, .03), (.16, .03, .42), (.62, .22, 1)),
    'Blood': ((.10, 0, .005), (.75, .02, .03), (1, .42, .32)), 'Demon': ((.10, .012, 0), (.85, .16, .01), (1, .72, .22)), 'Meteor': ((.03, .02, .16), (.95, .36, .06), (1, .88, .55)),
    'Storm': ((.01, .04, .20), (.10, .42, 1), (.88, .96, 1)), 'Meltdown': ((.16, 0, .12), (.95, .06, .62), (.80, 1, .30))}
if PART == 'assets':
    tx = imp(V + 'uefn/tex/T_WaveFlow.png', R + '/Props', 'T_WaveFlow'); tx.set_editor_property('srgb', False); tx.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_MASKS); save(tx)
    p = R + '/Materials/M_WaveWall'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_WaveWall', R + '/Materials', X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m)
    m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property('two_sided', True)
    def E(c, **k): e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]; return e
    C = lambda a, b, pin='', out='': ML.connect_material_expressions(a, out, b, pin)
    def op(kind, a, b, oa='', ob=''): e = E(kind); C(a, e, 'A', oa); C(b, e, 'B', ob); return e
    def mc(a, v, o=''): e = E('Multiply', const_b=v); C(a, e, 'A', o); return e
    def ac(a, v, o=''): e = E('Add', const_b=v); C(a, e, 'A', o); return e
    def sat(a): e = E('Saturate'); C(a, e); return e
    def flow(tu, tv, su, sv): u = E('TextureCoordinate', u_tiling=tu, v_tiling=tv); q = E('Panner', speed_x=su, speed_y=sv); C(u, q, 'Coordinate'); s = E('TextureSample', texture=tx, sampler_type=X.MaterialSamplerType.SAMPLERTYPE_MASKS); C(q, s, 'UVs'); return s
    def lerp(a, b, t): e = E('LinearInterpolate'); C(a, e, 'A'); C(b, e, 'B'); C(t, e, 'Alpha'); return e
    s1, s2, s3 = flow(.30, .55, .02, .42), flow(.55, .95, -.04, .65), flow(.10, .25, .01, .12)
    v = E('ComponentMask', r=False, g=True, b=False, a=False); C(E('TextureCoordinate'), v); inv = E('OneMinus'); C(v, inv); top, bot = E('Power', const_exponent=2.6), E('Power', const_exponent=4.0); C(inv, top, 'Base'); C(v, bot, 'Base'); cr = op('Add', mc(top, .95), mc(bot, .55))   # v = 0 is the crest in UE
    foam = sat(mc(ac(op('Add', mc(s2, 1.0, 'G'), mc(cr, 1.0)), -.72), 2.6))
    A, B, F = (E('VectorParameter', parameter_name=n, default_value=X.LinearColor(*LOOK['Toxic'][i], 1)) for i, n in enumerate(('Deep', 'Body', 'Foam')))
    body = lerp(A, B, sat(op('Add', mc(s3, .75, 'B'), mc(s1, .55, 'R')))); col = lerp(body, F, foam)
    gain = op('Add', ac(mc(s1, 1.7, 'R'), .85), mc(foam, 1.6)); em = op('Multiply', col, gain); gl = E('ScalarParameter', parameter_name='Glow', default_value=1.35)
    ML.connect_material_property(op('Multiply', em, gl), '', X.MaterialProperty.MP_EMISSIVE_COLOR)
    ragged = sat(ac(op('Add', mc(v, 9.0), mc(s2, 1.6, 'G')), -.75))   # the crest and the geyser tips tear into foam instead of ending in a hard edge
    ML.connect_material_property(op('Multiply', sat(op('Add', ac(mc(s1, .3, 'R'), .66), mc(foam, .4))), ragged), '', X.MaterialProperty.MP_OPACITY); ML.recompile_material(m); save(m)
    for n, cs in LOOK.items():
        q = f'{R}/Materials/MI_Wave_{n}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('MI_Wave_' + n, R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, m)
        for pn, c in zip(('Deep', 'Body', 'Foam'), cs): ML.set_material_instance_vector_parameter_value(i, pn, X.LinearColor(*c, 1))
        save(i)
    o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.generate_lightmap_u_vs = False; o.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
    for nm in ('WaveWall', 'Geyser'):
        sm = imp(f'{V}blender/out/SM_{nm}.fbx', R + '/Props', 'SM_' + nm, o); sm.set_material(0, X.load_asset(R + '/Materials/MI_Wave_Toxic')); save(sm)
        q = f'{R}/Props/PB_{nm}'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/PB_Meteor', q); X.BlueprintEditorLibrary.compile_blueprint(bp)
        cdo = X.get_default_object(X.load_object(None, f'{q}.PB_{nm}_C')); cdo.set_editor_property('static_mesh', sm); X.BlueprintEditorLibrary.compile_blueprint(bp); save(bp)
        b = sm.get_bounding_box(); P(nm, [round(z) for z in (b.min.x, b.max.x, b.max.y, b.min.z, b.max.z)], 'class mesh', cdo.get_editor_property('static_mesh').get_name())
    src = X.load_asset(R + '/Materials/MI_Belt_Toxic'); tc = ML.get_material_instance_vector_parameter_value(src, 'Color'); P('toxic belt', [round(z, 2) for z in (tc.r, tc.g, tc.b)], ML.get_material_instance_scalar_parameter_value(src, 'Emit'))
    for n, c in (('Frozen', (.16, .62, 1)), ('Shadow', (.36, .06, .85))):   # recoloured copies of the toxic belt, so they keep its slime picture
        q = f'{R}/Materials/MI_Belt_{n}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Materials/MI_Belt_Toxic', q)
        d = ML.get_material_instance_texture_parameter_value(src, 'Detail'); ML.set_material_instance_texture_parameter_value(i, 'Detail', d); ML.set_material_instance_parent(i, src.get_editor_property('parent'))
        for s in ('Tile', 'PanU', 'PanV', 'Emit', 'Rough', 'Metal'): ML.set_material_instance_scalar_parameter_value(i, s, ML.get_material_instance_scalar_parameter_value(src, s))
        ML.set_material_instance_vector_parameter_value(i, 'Color', X.LinearColor(*c, 1)); save(i)

if PART == 'devices':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; D = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; bad = []
    # sounds: copies of the rare-spawn alert (heard everywhere, muted by the player's own sound switch); hits are copies of the slap (heard near it)
    for n, src, f, vol, loop in (('WaveHit', 'ML2_AudioAlert', 'Wave_Hit', 1.0, 0), ('EventStart', 'ML2_AudioAlert', 'Event_Start', .85, 0), ('Rumble', 'ML2_AudioAlert', 'Rumble', .28, 1), ('Thunder', 'ML2_AudioAlert', 'Thunder', .7, 0), ('MeteorHit', 'ML2_AudioSlap', 'Meteor_Hit', .9, 0)):
        w = imp(f'{V}uefn/sfx/{f}.wav', R + '/Audio', f)
        if loop: w.set_editor_property('looping', True)
        save(w); l = 'ML2_Audio' + n
        if l in A: S.destroy_actor(A[l])
        a = S.duplicate_actor(A[src]); a.set_actor_label(l); a.modify(); a.set_editor_property('audio', w); d = {'refPath': a.get_path_name()}
        o = {q['displayName']: q for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; want = {'Volume': vol, 'Loop Audio': 'on' if loop else 'off', 'Auto Play - Create': 'off', 'Auto Play - Gameplay': 'off'}
        if loop: want['Fade in Duration'] = 2.0
        if n == 'MeteorHit': want.update({'Attenuation Min Distance': 20.0, 'Attenuation Falloff Distance': 90.0})
        for k, v in want.items():
            val = {str(x['label']).lower(): x['value'] for x in (o[k]['allowedValues'] or [])}.get(str(v), str(v))
            try: await call_tool(D + 'SetClassicDeviceOption', devicePath=d, optionName=o[k]['name'], value=val)
            except Exception as e: bad.append((n, k, str(e)[:80]))
        o = {q['displayName']: q['currentValue'] for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; P(l, {k: o[k] for k in ('Can be Heard By', 'Play Location', 'Volume', 'Loop Audio', 'Enable Volume Attenuation')}, a.get_editor_property('audio').get_name())
    P('bad', bad)
if PART == 'skies':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; D = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; bad = []; col = lambda c: f'(R={c[0]},G={c[1]},B={c[2]},A=1.0)'
    SK = {  # copied from the Toxic Storm sky: sun colour + strength, fill colour + strength, sky low / mid / high, fog, cloud light / shadow, stars
        0: ('ToxicWave', None), 1: ('FrozenWave', ((.80, .93, 1), 10.5, (.72, .88, 1), 3.2, (.72, .95, 1), (.16, .55, 1), (.03, .12, .55), (.55, .80, 1), (.92, .98, 1), (.30, .50, .90), 0)),
        2: ('ShadowWave', ((.78, .58, 1), 8.6, (.82, .74, 1), 5.5, (.78, .22, 1), (.26, .04, .60), (.04, 0, .16), (.35, .10, .60), (.80, .48, 1), (.18, .05, .40), 3))}
    for i, (nm, v) in SK.items():
        l = f'ML2_WaveSky{i}'
        if l in A: S.destroy_actor(A[l])
        a = S.duplicate_actor(A['ML2_EventSky1']); a.set_actor_label(l); d = {'refPath': a.get_path_name()}; want = {'Priority': 4000, 'Cloud Coverage': .04, 'Cloud Lighting Brightness': 1.5}
        if v: sc, ss, fc, fs, lo, mi, hi, fog, cl, cs, st = v; want.update({'Sunlight Color': col(sc), 'Sunlight Intensity': ss, 'Skylight Color': col(fc), 'Skylight Intensity': fs, 'Sky Gradient Low Color': col(lo), 'Sky Gradient Mid Color': col(mi), 'Sky Gradient High Color': col(hi), 'Fog Color': col(fog), 'Cloud Light Color': col(cl), 'Cloud Shadow Color': col(cs), 'Star Brightness': st})
        o = {q['displayName']: q for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}
        for k, x in want.items():
            try: await call_tool(D + 'SetClassicDeviceOption', devicePath=d, optionName=o[k]['name'], value=str(x))
            except Exception as e: bad.append((nm, k, str(e)[:80]))
        p = a.get_actor_location(); a.set_actor_location(X.Vector(p.x, p.y + 300 * (i + 1), p.z), False, False)
        o = {q['displayName']: q['currentValue'] for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; P(l, {k: o.get(k) for k in ('Priority', 'Sunlight Intensity', 'Sky Gradient Mid Color', 'Fog Color')})
    P('bad', bad)
POOL = [('PB_WaveWall', 'WaveWall', 1, 1), ('PB_Geyser', 'Geyser', 8, 1), ('PB_Meteor', 'ShowRock', 3, 4), ('PB_Bolt', 'ShowBolt', 2, 2)]   # asset, label, how many, size
if PART == 'place':   # they wait 26 m under the middle of the map; the game hides them at the start
    for a in S.get_all_level_actors():
        if any(a.get_actor_label().startswith('ML2_' + l) for _, l, _, _ in POOL): S.destroy_actor(a)
    k = 0
    for asset, l, n, s in POOL:
        for i in range(n):
            r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=f'{R}/Props/{asset}.{asset}', name=f'ML2_{l}{i}', xform={'translation': {'x': 3000 + 500 * k, 'y': 0, 'z': -6000 if l == 'ShowBolt' else -1450}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0}, 'scale3D': {'x': s, 'y': s, 'z': s}})); k += 1
    got = {a.get_actor_label(): (type(a).__name__, [round(v) for v in a.get_actor_location().to_tuple()]) for a in S.get_all_level_actors() if any(a.get_actor_label().startswith('ML2_' + l) for _, l, _, _ in POOL)}; P(len(got), got)
if PART == 'wire':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    await setp({'WaveSkies': [], 'Geysers': [], 'ShowRocks': [], 'ShowBolts': []}); pool = {q: [ref(f'ML2_{l}{i}') for i in range(n)] for q, (_, l, n, _) in zip(('WaveWall', 'Geysers', 'ShowRocks', 'ShowBolts'), POOL)}; pool['WaveWall'] = pool['WaveWall'][0]
    new = {**pool, 'WaveSkies': [ref(f'ML2_WaveSky{i}') for i in range(3)], 'WaveSound': ref('ML2_AudioWaveHit'), 'EventSound': ref('ML2_AudioEventStart'), 'RumbleSound': ref('ML2_AudioRumble'), 'ThunderSound': ref('ML2_AudioThunder'), 'MeteorSound': ref('ML2_AudioMeteorHit')}
    await setp(new); got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new))); P({k: (len(v) if isinstance(v, list) else str(v)[-46:]) for k, v in got.items()})
