# Rain for every event and mutation wave (zaiyh 2026-12-22 "say it's a blood moon event, so it's raining blood"). One mesh, one draw call: the material
# M_Rain wraps 7,000 drops + 600 splashes around each player's own camera and leaves the insides of the labs dry. One colour set per look, in the
# order of the game's looks (1 blood ... 8 shadow). PART: 'assets' | 'place' | 'devices' | 'wire' (after the Verse compile). Safe to run again.
import json
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
PART = globals().get('PART', 'assets'); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; save = lambda a: EAL.save_loaded_asset(a, False)
LOOKS = [  # name, two colours the drops vary between, fall (cm/s along x, y, z), numbers
    ('Blood', (.50, 0, .004), (.95, .03, .02), (70, 30, -1250), dict(Wid=3.8, Len=75, Opac=1, Glow=1.15, Amount=1, Splash=1)),
    ('Toxic', (.20, 1, .04), (.60, 1, .18), (90, -40, -1150), dict(Wid=2.8, Len=58, Opac=.85, Glow=1.5, Amount=.8, Splash=1)),
    ('Demon', (1, .16, .01), (1, .55, .08), (120, 60, -430), dict(Wid=6.5, Len=36, Opac=1, Glow=5, Amount=.4, Splash=.5, Sway=30, Flick=.6)),
    ('Meteor', (1, .42, .08), (1, .85, .5), (760, 260, -1050), dict(Wid=4, Len=95, Opac=1, Glow=6, Amount=.25, Splash=.4, Flick=.4)),
    ('Storm', (.55, .75, 1), (.88, .96, 1), (520, 160, -2100), dict(Wid=2.2, Len=135, Opac=.62, Glow=1.1, Amount=1, Splash=1)),
    ('Meltdown', (.55, 1, .10), (1, .08, .65), (40, 10, -760), dict(Wid=5.5, Len=46, Opac=1, Glow=1.25, Amount=.6, Splash=1)),
    ('Frozen', (1, 1, 1), (.75, .92, 1), (90, 45, -190), dict(Wid=6.5, Len=6.5, Round=1, Opac=.95, Glow=1.3, Amount=1, Splash=0, Sway=45)),
    ('Shadow', (.03, 0, .08), (.62, .12, 1), (-70, 50, -240), dict(Wid=8, Len=8, Round=1, Opac=.95, Glow=1.8, Amount=.75, Splash=0, Sway=55, Flick=.3))]
if PART == 'assets':
    p = R + '/Materials/M_Rain'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_Rain', R + '/Materials', X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m)
    m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property('two_sided', True)
    bad = []
    def E(c, *ins, **k):   # one node; ins = (input pin, node or (node, output pin))
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, s in ins:
            n, o = s if isinstance(s, tuple) else (s, '')
            if not ML.connect_material_expressions(n, o, e, pin): bad.append((c, pin))
        return e
    K = lambda v: E('Constant', r=v); K3 = lambda *v: E('Constant3Vector', constant=X.LinearColor(*v, 1)); Pm = lambda n, d: E('ScalarParameter', parameter_name=n, default_value=d)
    w = lambda v: K(v) if isinstance(v, (int, float)) else v
    add = lambda a, b: E('Add', ('A', w(a)), ('B', w(b))); sub = lambda a, b: E('Subtract', ('A', w(a)), ('B', w(b))); mul = lambda a, b: E('Multiply', ('A', w(a)), ('B', w(b))); div = lambda a, b: E('Divide', ('A', w(a)), ('B', w(b))); mx = lambda a, b: E('Max', ('A', w(a)), ('B', w(b)))
    sat = lambda a: E('Saturate', ('', a)); frac = lambda a: E('Frac', ('', a)); flo = lambda a: E('Floor', ('', a)); ab = lambda a: E('Abs', ('', a)); nrm = lambda a: E('Normalize', ('VectorInput', a)); sin = lambda a: E('Sine', ('', a)); cross = lambda a, b: E('CrossProduct', ('A', a), ('B', b)); dot = lambda a, b: E('DotProduct', ('A', a), ('B', b)); app = lambda a, b: E('AppendVector', ('A', w(a)), ('B', w(b))); lerp = lambda a, b, t: E('LinearInterpolate', ('A', w(a)), ('B', w(b)), ('Alpha', w(t)))
    def ch(a, c): return E('ComponentMask', ('', a), r='x' in c, g='y' in c, b='z' in c, a=False)
    root = lambda a: E('SquareRoot', ('', a)); BOX = (2200, 2200, 1300); GROUND = 1156.0
    uv = E('TextureCoordinate', coordinate_index=0); u, v = ch(uv, 'x'), ch(uv, 'y'); st = E('TextureCoordinate', coordinate_index=1); zr = E('TextureCoordinate', coordinate_index=2); raw = ch(zr, 'y'); isS = flo(raw); rnd = frac(raw); t = E('Time')
    cam = E('CameraPositionWS'); here = E('WorldPosition', world_position_shader_offset=X.WorldPositionIncludedOffsets.WPT_EXCLUDE_ALL_SHADER_OFFSETS); fall = E('VectorParameter', parameter_name='Fall', default_value=X.LinearColor(70, 30, -1250, 1)); rou = Pm('Round', 0.0); box = K3(*BOX)
    rel = sub(frac(sub(add(app(st, ch(zr, 'x')), mul(div(fall, box), mul(t, add(mul(rnd, .4), .8)))), div(cam, box))), .5)
    ph0 = add(mul(t, .35), mul(rnd, 7.0)); sway = mul(app(app(sin(ph0), sin(add(mul(ph0, .77), .25))), 0.0), Pm('Sway', 0.0)); dDrop = add(mul(rel, box), sway)
    cyc = add(mul(t, 1.7), mul(rnd, 13.0)); ph = frac(cyc); jump = mul(flo(cyc), E('Constant2Vector', r=.3819, g=.618)); camxy, camz = ch(cam, 'xy'), ch(cam, 'z')
    dSpl = app(mul(sub(frac(sub(add(st, jump), div(camxy, 2200.0))), .5), 2200.0), sub(GROUND, camz)); D = lerp(dDrop, dSpl, isS); far = root(dot(D, D)); W = add(cam, D)
    wx, wy, wz = ch(W, 'x'), ab(ch(W, 'y')), ch(W, 'z'); lx = mul(ab(sub(frac(div(add(wx, 300.0), 3200.0)), .5)), 3200.0); soft = lambda a: sat(mul(a, .1))
    dry = mul(mul(mul(soft(sub(1205.0, lx)), soft(sub(wy, 2330.0))), mul(soft(sub(4100.0, wy)), soft(sub(2350.0, wz)))), mul(soft(wx), soft(sub(12200.0, wx))))   # 1 inside a lab
    ar = ab(div(D, box)); exy = sat(mul(sub(.5, mx(ch(ar, 'x'), ch(ar, 'y'))), 8.0)); ez = lerp(sat(mul(sub(.5, ch(ar, 'z')), 8.0)), 1.0, isS)
    size = mul(mul(mul(sub(1.0, dry), exy), mul(ez, sat(mul(sub(far, 60.0), .012)))), mul(lerp(sat(mul(sub(Pm('Amount', 1.0), rnd), 1000.0)), 1.0, isS), lerp(1.0, Pm('Splash', 1.0), isS)))
    dn, axis = nrm(D), nrm(fall); right = nrm(cross(axis, dn)); up = lerp(axis, cross(dn, right), rou); vary = add(mul(rnd, .6), .7); wid = mx(mul(Pm('Wid', 3.0), vary), mul(far, .0011)); hgt = lerp(mul(Pm('Len', 60.0), add(mul(frac(mul(rnd, 17.0)), .6), .7)), wid, rou)
    cu, cv = sub(u, .5), sub(v, .5); oDrop = add(mul(right, mul(cu, wid)), mul(up, mul(cv, hgt))); oSpl = mul(app(app(cu, cv), 0.0), mul(add(ph, .25), 34.0))
    ML.connect_material_property(add(add(sub(cam, here), D), mul(lerp(oDrop, oSpl, isS), size)), '', X.MaterialProperty.MP_WORLD_POSITION_OFFSET)
    core = sub(1.0, ab(mul(cu, 2.0))); c2 = mul(app(cu, cv), 2.0); L = root(dot(c2, c2)); aS = mul(mul(sat(mul(core, 1.8)), mul(v, v)), sat(mul(sub(1.0, v), 7.0))); aR = sat(mul(sub(1.0, L), 2.4)); aP = mul(sat(sub(1.0, mul(ab(sub(L, .78)), 6.0))), mul(sub(1.0, ph), .8))
    ML.connect_material_property(mul(lerp(lerp(aS, aR, rou), aP, isS), Pm('Opac', .9)), '', X.MaterialProperty.MP_OPACITY)
    c = lerp(E('VectorParameter', parameter_name='Col', default_value=X.LinearColor(.5, 0, 0, 1)), E('VectorParameter', parameter_name='Col2', default_value=X.LinearColor(.9, 0, 0, 1)), frac(mul(rnd, 5.0)))
    ML.connect_material_property(mul(mul(c, Pm('Glow', 1.0)), add(1.0, mul(sin(add(mul(t, 2.3), mul(rnd, 9.0))), Pm('Flick', 0.0)))), '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.recompile_material(m); save(m); P('bad links', bad)
    for n, a, b, f, nums in LOOKS:
        q = f'{R}/Materials/MI_Rain_{n}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('MI_Rain_' + n, R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, m)
        for pn, c in (('Col', a), ('Col2', b), ('Fall', f)): ML.set_material_instance_vector_parameter_value(i, pn, X.LinearColor(*c, 1))
        for pn, x in {**dict(Round=0, Sway=0, Flick=0), **nums}.items(): ML.set_material_instance_scalar_parameter_value(i, pn, x)
        save(i)
    o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; d = o.static_mesh_import_data; d.combine_meshes = True; d.generate_lightmap_u_vs = False; d.set_editor_property('auto_generate_collision', False)
    k = X.AssetImportTask(); k.filename = V + 'blender/out/SM_Rain.fbx'; k.destination_path = R + '/Props'; k.destination_name = 'SM_Rain'; k.automated = True; k.replace_existing = True; k.save = False; k.options = o; at.import_asset_tasks([k]); sm = X.load_asset(R + '/Props/SM_Rain')
    ss = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); bs = ss.get_lod_build_settings(sm, 0); bs.use_full_precision_u_vs = True; bs.remove_degenerates = False; ss.set_lod_build_settings(sm, 0, bs)
    sm.set_material(0, X.load_asset(R + '/Materials/MI_Rain_Blood')); sm.set_editor_property('positive_bounds_extension', X.Vector(3000, 3000, 6000)); sm.set_editor_property('negative_bounds_extension', X.Vector(3000, 3000, 0)); sm.get_editor_property('body_setup').set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX); save(sm)
    q = R + '/Props/PB_Rain'; bp = X.load_asset(q) if EAL.does_asset_exist(q) else EAL.duplicate_asset(R + '/Props/PB_WaveWall', q); X.BlueprintEditorLibrary.compile_blueprint(bp); cdo = X.get_default_object(X.load_object(None, q + '.PB_Rain_C')); cdo.set_editor_property('static_mesh', sm); cdo.get_editor_property('static_mesh_component').set_editor_property('evaluate_world_position_offset', True); X.BlueprintEditorLibrary.compile_blueprint(bp); save(bp)
    P('tris', sm.get_num_triangles(0), 'uv sets', ss.get_num_uv_channels(sm, 0), 'shape', ss.get_simple_collision_count(sm), 'nanite', sm.get_editor_property('nanite_settings').enabled, 'class mesh', cdo.get_editor_property('static_mesh').get_name(), 'moves', X.get_default_object(X.load_object(None, q + '.PB_Rain_C')).get_editor_property('static_mesh_component').get_editor_property('evaluate_world_position_offset'))
if PART == 'place':   # it waits 26 m under the map; only its drops come up. LOOK (1-8) = preview that look, 0 = hidden in the editor, for the saved level (the game hides it at the start)
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; LOOK = globals().get('LOOK', 0)
    if 'ML2_Rain' not in A:
        J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=R + '/Props/PB_Rain.PB_Rain', name='ML2_Rain', xform={'translation': {'x': 0, 'y': 0, 'z': -2600}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0}, 'scale3D': {'x': 1, 'y': 1, 'z': 1}})); A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
    a = A['ML2_Rain']; a.set_is_temporarily_hidden_in_editor(LOOK == 0); a.modify(); a.set_actor_location(X.Vector(0, 0, -2600), False, False); co = a.get_components_by_class(X.StaticMeshComponent)[0]; co.modify(); co.set_editor_property('cast_shadow', False); co.set_editor_property('evaluate_world_position_offset', True)   # Fortnite props switch it off by default
    co.set_material(0, X.load_asset(R + '/Materials/MI_Rain_' + LOOKS[max(LOOK, 1) - 1][0])); b = a.get_actor_bounds(False); P(type(a).__name__, co.static_mesh.get_name(), [round(x) for x in b[0].to_tuple() + b[1].to_tuple()], str(co.get_collision_enabled()))
if PART == 'devices':   # three weather loops: copies of the rumble loop (heard everywhere, muted by the player's own sound switch)
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; D = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
    for n, vol in (('Rain', .30), ('Fire', .34), ('Wind', .34)):
        k = X.AssetImportTask(); k.filename = f'{V}uefn/sfx/{n}_Loop.wav'; k.destination_path = R + '/Audio'; k.destination_name = n + '_Loop'; k.automated = True; k.replace_existing = True; k.save = False; at.import_asset_tasks([k])
        w = X.load_asset(f'{R}/Audio/{n}_Loop'); w.set_editor_property('looping', True); save(w); l = 'ML2_Audio' + n + 'Loop'
        if l in A: S.destroy_actor(A[l])
        a = S.duplicate_actor(A['ML2_AudioRumble']); a.set_actor_label(l); a.modify(); a.set_editor_property('audio', w); d = {'refPath': a.get_path_name()}
        o = {q['displayName']: q for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; await call_tool(D + 'SetClassicDeviceOption', devicePath=d, optionName=o['Volume']['name'], value=str(vol))
        o = {q['displayName']: q['currentValue'] for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; P(l, a.get_editor_property('audio').get_name(), {q: o[q] for q in ('Can be Heard By', 'Volume', 'Loop Audio', 'Enable Volume Attenuation', 'Fade in Duration')})
if PART == 'wire':
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    await setp({'RainSounds': []}); new = {'Rain': ref('ML2_Rain'), 'RainSounds': [ref(f'ML2_Audio{n}Loop') for n in ('Rain', 'Fire', 'Wind')]}
    await setp(new); got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new))); P({k: (len(v) if isinstance(v, list) else str(v)[-46:]) for k, v in got.items()})
