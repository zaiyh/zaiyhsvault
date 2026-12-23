# 2026-12-22: sharper ground (make_ground_tex.py: 2048 over 8 m + bump, plus a slow large-scale tint so it doesn't look tiled) and
# the sky pieces (blender/sky_props.py): ringed planet and slime moon far away, seven floating islands that bob. Safe to run again.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); S = X.get_editor_subsystem(X.EditorActorSubsystem); MP = X.MaterialProperty
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; M = R + '/Materials'; D = R + '/Map/Sky'; G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
def imp(f, name, dest, mesh=False):
    t = X.AssetImportTask(); t.filename = G + f; t.destination_path = dest; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if mesh:
        o = X.FbxImportUI(); o.import_mesh = True; o.import_as_skeletal = False; o.import_materials = False; o.import_textures = False; o.static_mesh_import_data.combine_meshes = True
        o.static_mesh_import_data.set_editor_property('auto_generate_collision', False); o.static_mesh_import_data.generate_lightmap_u_vs = False; t.options = o
    at.import_asset_tasks([t]); return X.load_asset(f'{dest}/{name}')
def wipe(name, folder):
    m = X.load_asset(f'{folder}/{name}') if EAL.does_asset_exist(f'{folder}/{name}') else at.create_asset(name, folder, X.Material, X.MaterialFactoryNew()); m.modify(); ML.delete_all_material_expressions(m); return m
C_ = ML.connect_material_expressions
def E(cls, m, **k):
    e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + cls), 0, 0)
    for a, v in k.items(): e.set_editor_property(a, v)
    return e
# ---- ground
c = imp('uefn/tex/T_GrassGround.png', 'T_GrassGround', M); n = imp('uefn/tex/T_GrassGround_N.png', 'T_GrassGround_N', M); n.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); n.set_editor_property('srgb', False)
m = wipe('M_GrassGround', M); xy = E('ComponentMask', m, r=True, g=True, b=False); C_(E('WorldPosition', m), '', xy, ''); near = E('Divide', m, const_b=800.0); far = E('Divide', m, const_b=6700.0)
for d in (near, far): C_(xy, '', d, 'A')
a = E('TextureSample', m, texture=c); b = E('TextureSample', m, texture=c); q = E('TextureSample', m, texture=n, sampler_type=X.MaterialSamplerType.SAMPLERTYPE_NORMAL); C_(near, '', a, 'UVs'); C_(far, '', b, 'UVs'); C_(near, '', q, 'UVs')
k = E('Multiply', m, const_b=.55); C_(b, 'G', k, 'A'); k2 = E('Add', m, const_b=.40); C_(k, '', k2, 'A'); out = E('Multiply', m); C_(a, 'RGB', out, 'A'); C_(k2, '', out, 'B')
ML.connect_material_property(out, '', MP.MP_BASE_COLOR); ML.connect_material_property(q, 'RGB', MP.MP_NORMAL); r = E('Constant', m, r=.92); ML.connect_material_property(r, '', MP.MP_ROUGHNESS); s = E('Constant', m, r=.15); ML.connect_material_property(s, '', MP.MP_SPECULAR)
ML.recompile_material(m)
for x in (c, n, m): EAL.save_loaded_asset(x, False)
# ---- sky materials: Ball = turning textured planet, Flat = plain colour that bobs with its island
ball = wipe('M_SkyBall', D); tc = E('TextureCoordinate', ball); pan = E('Panner', ball, speed_x=.0016, speed_y=0.0); C_(tc, '', pan, 'Coordinate'); col = E('TextureSampleParameter2D', ball, parameter_name='Color', texture=imp('blender/out/sky/T_SkyPlanet.png', 'T_SkyPlanet', D)); gl = E('TextureSampleParameter2D', ball, parameter_name='Glow', texture=imp('blender/out/sky/T_SkyMoon_E.png', 'T_SkyMoon_E', D))
C_(pan, '', col, 'UVs'); C_(pan, '', gl, 'UVs'); fill = E('ScalarParameter', ball, parameter_name='Fill', default_value=.35); gp = E('ScalarParameter', ball, parameter_name='GlowPower', default_value=0.0)
f1 = E('Multiply', ball); C_(col, 'RGB', f1, 'A'); C_(fill, '', f1, 'B'); f2 = E('Multiply', ball); C_(gl, 'RGB', f2, 'A'); C_(gp, '', f2, 'B'); f3 = E('Add', ball); C_(f1, '', f3, 'A'); C_(f2, '', f3, 'B')
ML.connect_material_property(col, 'RGB', MP.MP_BASE_COLOR); ML.connect_material_property(f3, '', MP.MP_EMISSIVE_COLOR); r = E('Constant', ball, r=1.0); ML.connect_material_property(r, '', MP.MP_ROUGHNESS); ML.recompile_material(ball)
flat = wipe('M_SkyFlat', D); vc = E('VectorParameter', flat, parameter_name='Color', default_value=X.LinearColor(.5, .5, .5, 1)); em = E('ScalarParameter', flat, parameter_name='Emit', default_value=.12); e1 = E('Multiply', flat); C_(vc, '', e1, 'A'); C_(em, '', e1, 'B')
bob = E('ScalarParameter', flat, parameter_name='Bob', default_value=140.0); tm = E('Time', flat); op = E('ObjectPositionWS', flat); ox = E('ComponentMask', flat, r=True, g=False, b=False); C_(op, '', ox, ''); ph = E('Multiply', flat, const_b=.0007); C_(ox, '', ph, 'A'); t1 = E('Multiply', flat, const_b=.55); C_(tm, '', t1, 'A')
ad = E('Add', flat); C_(t1, '', ad, 'A'); C_(ph, '', ad, 'B'); sn = E('Sine', flat, period=6.2832); C_(ad, '', sn, ''); up = E('Multiply', flat); C_(sn, '', up, 'A'); C_(bob, '', up, 'B'); z3 = E('Multiply', flat); C_(up, '', z3, 'A'); C_(E('Constant3Vector', flat, constant=X.LinearColor(0, 0, 1, 0)), '', z3, 'B')
ML.connect_material_property(vc, '', MP.MP_BASE_COLOR); ML.connect_material_property(e1, '', MP.MP_EMISSIVE_COLOR); ML.connect_material_property(z3, '', MP.MP_WORLD_POSITION_OFFSET); r = E('Constant', flat, r=.8); ML.connect_material_property(r, '', MP.MP_ROUGHNESS); ML.recompile_material(flat)
for x in (ball, flat, X.load_asset(D + '/T_SkyPlanet'), X.load_asset(D + '/T_SkyMoon_E')): EAL.save_loaded_asset(x, False)
def mi(name, parent, tex=(), num=(), col=None):
    p = f'{D}/MI_{name}'
    if not EAL.does_asset_exist(p): at.create_asset('MI_' + name, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    i = X.load_asset(p); i.modify(); ML.set_material_instance_parent(i, parent)
    for k, v in tex: ML.set_material_instance_texture_parameter_value(i, k, v)
    for k, v in num: ML.set_material_instance_scalar_parameter_value(i, k, v)
    if col: ML.set_material_instance_vector_parameter_value(i, 'Color', X.LinearColor(*col, 1))
    ML.update_material_instance(i); EAL.save_loaded_asset(i, False); return i
moon = imp('blender/out/sky/T_SkyMoon.png', 'T_SkyMoon', D); EAL.save_loaded_asset(moon, False)
SL = {'Planet': mi('SkyPlanet', ball, (('Color', X.load_asset(D + '/T_SkyPlanet')),), (('Fill', .45),)), 'Moon': mi('SkyMoon', ball, (('Color', moon), ('Glow', X.load_asset(D + '/T_SkyMoon_E'))), (('Fill', .3), ('GlowPower', 1.6)))}
for k, c3, e, bobv in (('Rock', (.10, .055, .17), .15, 140), ('RockLight', (.24, .15, .36), .15, 140), ('Grass', (.07, .30, .06), .12, 140), ('Metal', (.05, .05, .09), .1, 140), ('Trim', (.75, .42, .05), .15, 140), ('Slime', (.18, .95, .04), 1.1, 140), ('Crystal', (.50, .10, .95), .9, 140), ('Glass', (.20, .75, .95), .6, 140),
                     ('RingA', (1, .60, .36), .5, 0), ('RingB', (.45, .16, .72), .5, 0), ('RingC', (.20, .90, .75), .6, 0)): SL[k] = mi('Sky' + k, flat, (), (('Emit', e), ('Bob', float(bobv))), c3)
mesh = {}
for nme in ('SM_SkyPlanet', 'SM_SkyMoon', 'SM_SkyIslandA', 'SM_SkyIslandB', 'SM_SkyIslandC'):
    ms = imp(f'blender/out/sky/{nme}.fbx', nme, D, True); ms.modify()
    for i, sm in enumerate(ms.static_materials): ms.set_material(i, SL[str(sm.material_slot_name)])
    X.EditorStaticMeshLibrary.remove_collisions(ms); EAL.save_loaded_asset(ms, False); mesh[nme] = ms
for a in list(S.get_all_level_actors()):
    if a.get_actor_label().startswith('ML2_SkyDeco'): S.destroy_actor(a)
for i, (nme, x, y, z, yaw, pitch, sc) in enumerate((('SM_SkyPlanet', 60000, -34000, 27000, 0, 24, 74), ('SM_SkyMoon', -42000, 36000, 27000, 40, 0, 48), ('SM_SkyIslandA', 16800, -7400, 6400, 200, 0, 1.25), ('SM_SkyIslandB', 9000, 10800, 6000, 40, 0, 1.2), ('SM_SkyIslandC', 2500, -10800, 5900, 10, 0, 1.3),
        ('SM_SkyIslandA', -7600, 6200, 6900, 330, 0, 1.0), ('SM_SkyIslandB', 15500, 7600, 8600, 120, 0, .9), ('SM_SkyIslandC', -6200, -7800, 7700, 150, 0, 1.0), ('SM_SkyIslandB', 7000, -13500, 9400, 250, 0, 1.6))):
    a = S.spawn_actor_from_object(mesh[nme], X.Vector(x, y, z), X.Rotator(roll=pitch * .7, pitch=pitch, yaw=yaw)); a.set_actor_label(f'ML2_SkyDeco{i}'); a.set_folder_path('ML2_Border'); a.set_actor_scale3d(X.Vector(sc, sc, sc)); k = a.get_component_by_class(X.StaticMeshComponent); k.set_editor_property('cast_shadow', False)
P('ground + sky done')
