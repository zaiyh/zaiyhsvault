# The boss event's sky (zaiyh 2026-12-23: "the whole sky should look like a universe"): textures from make_universe_tex.py, dome from
# blender/universe_dome.py. M_Universe = nebula that slowly turns + two sizes of twinkling stars; M_UniGalaxy = the spiral galaxy, additive.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); MP = X.MaterialProperty
G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'; D = R + '/Map/Sky'
def imp(f, name, opts=None):
    t = X.AssetImportTask(); t.filename = G + f; t.destination_path = D; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{D}/{name}')
tu, ts, ta = imp('uefn/tex/T_Universe.png', 'T_Universe'), imp('uefn/tex/T_UniStars.png', 'T_UniStars'), X.load_asset(R + '/Props/T_Galaxy_Arms')
for t, s in ((tu, True), (ts, False)):
    t.set_editor_property('srgb', s); t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_DEFAULT if s else X.TextureCompressionSettings.TC_MASKS); EAL.save_loaded_asset(t, False)
COL, MSK = X.MaterialSamplerType.SAMPLERTYPE_COLOR, X.MaterialSamplerType.SAMPLERTYPE_MASKS
def mat(name):
    p = f'{D}/{name}'; m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset(name, D, X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m)
    m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT)
    def E(c, *ins, **k):                                           # ins = (input pin, node or (node, output pin))
        e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]
        for pin, n in ins: n, o = n if isinstance(n, tuple) else (n, ''); assert ML.connect_material_expressions(n, o, e, pin), (c, pin)
        return e
    return m, E
m, E = mat('M_Universe')
neb = E('TextureSample', ('UVs', E('Panner', ('Coordinate', E('TextureCoordinate')), speed_x=.0012)), texture=tu, sampler_type=COL)
def stars(tile): return E('TextureSample', ('UVs', E('TextureCoordinate', coordinate_index=1, u_tiling=tile, v_tiling=tile)), texture=ts, sampler_type=MSK)
tw = E('TextureSample', ('UVs', E('Panner', ('Coordinate', E('TextureCoordinate', coordinate_index=1, u_tiling=2.0, v_tiling=2.0)), speed_x=.03, speed_y=.02)), texture=ts, sampler_type=MSK)
tw = E('Multiply', ('A', E('Power', ('Base', (tw, 'B')), const_exponent=2.0)), const_b=4.0)
small = E('Add', ('A', E('Multiply', ('A', (stars(2.0), 'R')), const_b=2.2)), ('B', E('Multiply', ('A', (stars(3.7), 'R')), const_b=1.1)))
big = E('Multiply', ('A', (stars(1.0), 'G')), const_b=6.0)
st = E('Multiply', ('A', E('Multiply', ('A', E('Add', ('A', small), ('B', big))), ('B', tw))), ('B', E('Constant3Vector', constant=X.LinearColor(.82, .88, 1, 1))))
sky = E('Multiply', ('A', (neb, 'RGB')), ('B', E('ScalarParameter', parameter_name='Nebula', default_value=1.0)))
ML.connect_material_property(E('Add', ('A', sky), ('B', st)), '', MP.MP_EMISSIVE_COLOR); ML.recompile_material(m); EAL.save_loaded_asset(m, False)
g, E = mat('M_UniGalaxy'); g.set_editor_property('blend_mode', X.BlendMode.BLEND_ADDITIVE); g.set_editor_property('two_sided', True)
def arms(speed, tile):
    r = E('Rotator', ('Coordinate', E('TextureCoordinate')), speed=speed, center_x=.5, center_y=.5); k = E('Multiply', ('A', E('Subtract', ('A', r), const_b=.5)), const_b=tile)
    return E('TextureSample', ('UVs', E('Add', ('A', k), const_b=.5)), texture=ta, sampler_type=COL)
both = E('Add', ('A', E('Multiply', ('A', (arms(.05, .96), 'RGB')), const_b=1.0)), ('B', E('Multiply', ('A', (arms(.09, .6), 'RGB')), const_b=.45)))
d = E('Distance', ('A', E('TextureCoordinate')), ('B', E('Constant2Vector', r=.5, g=.5)))
fade = E('Power', ('Base', E('Saturate', ('', E('Subtract', ('B', E('Multiply', ('A', d), const_b=2.05)), const_a=1.0)))), const_exponent=1.4)
tint = E('LinearInterpolate', ('A', E('Constant3Vector', constant=X.LinearColor(1.0, .95, .85, 1))), ('B', E('Constant3Vector', constant=X.LinearColor(.75, .55, 3.2, 1))), ('Alpha', E('Saturate', ('', E('Multiply', ('A', d), const_b=2.6)))))
out = E('Multiply', ('A', E('Multiply', ('A', both), ('B', tint))), ('B', E('Multiply', ('A', fade), ('B', E('ScalarParameter', parameter_name='Glow', default_value=2.2)))))
ML.connect_material_property(out, '', MP.MP_EMISSIVE_COLOR); ML.recompile_material(g); EAL.save_loaded_asset(g, False)
o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; o.static_mesh_import_data.combine_meshes = True
o.static_mesh_import_data.generate_lightmap_u_vs = False; o.static_mesh_import_data.auto_generate_collision = False
sm = imp('blender/out/SM_Universe.fbx', 'SM_Universe', o); sm.modify()
for i, q in enumerate(sm.static_materials): sm.set_material(i, {'Sky': m, 'Galaxy': g}[str(q.material_slot_name)])
X.EditorStaticMeshLibrary.remove_collisions(sm); EAL.save_loaded_asset(sm, False)
b = sm.get_bounding_box(); P('dome', [str(q.material_slot_name) for q in sm.static_materials], round(b.min.x), round(b.max.x), round(b.max.z), 'cost', ML.get_statistics(m).num_pixel_shader_instructions, ML.get_statistics(g).num_pixel_shader_instructions)
