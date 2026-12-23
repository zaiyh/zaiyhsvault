# Playtest 5 (zaiyh 2026-12-23): change the mood and the sky, not the light on the ground and in the labs. M_EventSky is painted on the boss's
# sky dome (SM_Universe, unlit, casts nothing): three-colour gradient, drifting clouds, stars, a moon. One MI_Sky_<Look> per belt look, plus the
# universe's own two materials as instances, because Verse can only set materials from the Materials folder.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Map/Sky'; MP = X.MaterialProperty
p = D + '/M_EventSky'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_EventSky', D, X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m); m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT)
def E(c, *ins, **k):
    e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
    for pin, n in ins: n, o = n if isinstance(n, tuple) else (n, ''); assert ML.connect_material_expressions(n, o, e, pin), (c, pin)
    return e
V = lambda n, *c: E('VectorParameter', parameter_name=n, default_value=X.LinearColor(*c, 1)); N = lambda n, v: E('ScalarParameter', parameter_name=n, default_value=v)
mul = lambda a, b: E('Multiply', ('A', a), ('B', b)); add = lambda a, b: E('Add', ('A', a), ('B', b)); sat = lambda a: E('Saturate', ('', a))
view = E('Multiply', ('A', E('CameraVectorWS')), const_b=-1.0); z = sat(E('ComponentMask', ('', view), r=False, g=False, b=True, a=False))
low = E('LinearInterpolate', ('A', V('Low', 1, .3, .1)), ('B', V('Mid', .5, .1, .1)), ('Alpha', sat(E('Multiply', ('A', z), const_b=3.0)))); grad = E('LinearInterpolate', ('A', low), ('B', V('High', .1, 0, 0)), ('Alpha', sat(E('Multiply', ('A', E('Subtract', ('A', z), const_b=.28)), const_b=1.7))))
tex = lambda t, s, uv: E('TextureSample', ('UVs', uv), texture=X.load_asset(f'{D}/{t}'), sampler_type=s); COLR, MSK = X.MaterialSamplerType.SAMPLERTYPE_COLOR, X.MaterialSamplerType.SAMPLERTYPE_MASKS
c1 = tex('T_Universe', COLR, E('Panner', ('Coordinate', E('TextureCoordinate', u_tiling=2.0, v_tiling=1.0)), speed_x=.004)); c2 = tex('T_Universe', COLR, E('Panner', ('Coordinate', E('TextureCoordinate', u_tiling=3.0, v_tiling=1.6)), speed_x=-.0026))
cloud = sat(mul(E('Desaturation', ('', (c1, 'RGB'))), E('Multiply', ('A', E('Desaturation', ('', (c2, 'RGB')))), const_b=9.0)))
sky = add(grad, mul(mul(V('Cloud', 1, .5, .3), N('Clouds', .5)), cloud)); st = tex('T_UniStars', MSK, E('TextureCoordinate', coordinate_index=1, u_tiling=2.0, v_tiling=2.0)); sky = add(sky, mul(E('Multiply', ('A', (st, 'R')), const_b=2.0), mul(N('Stars', 0.0), z)))
md = E('Normalize', ('VectorInput', E('ComponentMask', ('', V('MoonDir', .75, .45, .38)), r=True, g=True, b=True, a=False))); d = sat(E('DotProduct', ('A', view), ('B', md)))
disc = sat(E('Multiply', ('A', E('Subtract', ('A', d), const_b=.9925)), const_b=900.0)); face = E('LinearInterpolate', ('B', E('Desaturation', ('', (c2, 'RGB')))), ('Alpha', E('Constant', r=.35)), const_a=.9); halo = E('Multiply', ('A', E('Power', ('Base', d), const_exponent=70.0)), const_b=.55)
moon = mul(mul(V('Moon', 1, .3, .2), N('MoonGlow', 0.0)), add(mul(disc, face), halo)); ML.connect_material_property(mul(add(sky, moon), N('Bright', 1.0)), '', MP.MP_EMISSIVE_COLOR); ML.recompile_material(m); EAL.save_loaded_asset(m, False)
#            low, mid, high, cloud, clouds, stars, moon, moonglow
LOOK = {'Blood': ((.85, .09, .03), (.42, .02, .01), (.10, 0, .01), (1, .20, .08), .55, .5, (1, .10, .04), 1.0), 'Toxic': ((.50, .95, .10), (.10, .50, .10), (.01, .14, .08), (.65, 1, .20), .60, 0, (1, 1, 1), 0),
        'Demon': ((1, .30, .02), (.45, .04, .01), (.09, 0, .03), (1, .42, .06), .75, 0, (1, 1, 1), 0), 'Meteor': ((1, .40, .14), (.22, .10, .52), (.02, .015, .15), (1, .50, .35), .40, 1.6, (1, 1, 1), 0),
        'Storm': ((.30, .52, .85), (.08, .15, .42), (.02, .03, .16), (.62, .80, 1), .80, 0, (1, 1, 1), 0), 'Meltdown': ((.60, 1, .16), (.72, .05, .50), (.16, 0, .26), (1, .35, .85), .60, .8, (1, 1, 1), 0),
        'Frozen': ((.62, .90, 1), (.14, .48, .95), (.03, .10, .45), (.85, .97, 1), .55, .5, (1, 1, 1), 0), 'Shadow': ((.60, .16, .85), (.20, .03, .46), (.025, 0, .10), (.70, .32, 1), .60, 1.2, (.62, .36, 1), .55)}
def inst(name, parent):
    q = f'{R}/Materials/{name}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset(name, R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, parent); return i
for n, (lo, mi, hi, cc, ca, sa, mc, mg) in LOOK.items():
    i = inst('MI_Sky_' + n, m); [ML.set_material_instance_vector_parameter_value(i, k, X.LinearColor(*v, 1)) for k, v in (('Low', lo), ('Mid', mi), ('High', hi), ('Cloud', cc), ('Moon', mc))]
    [ML.set_material_instance_scalar_parameter_value(i, k, v) for k, v in (('Clouds', ca), ('Stars', sa), ('MoonGlow', mg))]; ML.update_material_instance(i); EAL.save_loaded_asset(i, False)
for n, par, glow in (('MI_Sky_Universe', 'M_Universe', None), ('MI_Sky_Galaxy', 'M_UniGalaxy', None), ('MI_Sky_NoGalaxy', 'M_UniGalaxy', 0.0)):
    i = inst(n, X.load_asset(f'{D}/{par}')); glow is None or ML.set_material_instance_scalar_parameter_value(i, 'Glow', glow); ML.update_material_instance(i); EAL.save_loaded_asset(i, False)
P('sky cost', ML.get_statistics(m).num_pixel_shader_instructions, 'made', len(LOOK) + 3)
