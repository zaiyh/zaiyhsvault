# The Star Conveyor's galaxy, moving (zaiyh 2026-12-22): a thin star face just in front of the painted one (blender/star_galaxy.py)
# on M_Galaxy: two layers of arms turning at different speeds, stars drifting slower and twinkling, a breathing core. Safe to run again.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools()
G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
def imp(f, d, name, opts=None):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = d; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{d}/{name}')
ta = imp(G + 'uefn/tex/T_Galaxy_Arms.png', R + '/Props', 'T_Galaxy_Arms'); ts = imp(G + 'uefn/tex/T_Galaxy_Stars.png', R + '/Props', 'T_Galaxy_Stars')
for t, s in ((ta, True), (ts, False)): t.set_editor_property('srgb', s); t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_DEFAULT if s else X.TextureCompressionSettings.TC_MASKS); EAL.save_loaded_asset(t, False)
p = R + '/Materials/M_Galaxy'
m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_Galaxy', R + '/Materials', X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m)
m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('two_sided', True)
def E(c, **k):
    e = ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)); [e.set_editor_property(a, v) for a, v in k.items()]; return e
C = lambda a, b, pin='', out='': ML.connect_material_expressions(a, out, b, pin)
def op(kind, a, b, oa='', ob=''): e = E(kind); C(a, e, 'A', oa); C(b, e, 'B', ob); return e
def mulc(a, v, o=''): e = E('Multiply', const_b=v); C(a, e, 'A', o); return e
def spin(speed, tile):
    uv = E('TextureCoordinate'); r = E('Rotator', speed=speed, center_x=.5, center_y=.5); C(uv, r, 'Coordinate'); s = E('Subtract', const_b=.5); C(r, s, 'A'); k = mulc(s, tile); a = E('Add', const_b=.5); C(k, a, 'A'); return a
def tex(t, uv, st): e = E('TextureSample', texture=t, sampler_type=st); C(uv, e, 'UVs'); return e
COL = X.MaterialSamplerType.SAMPLERTYPE_COLOR; MSK = X.MaterialSamplerType.SAMPLERTYPE_MASKS
a1 = tex(ta, spin(.32, .92), COL); a2 = tex(ta, spin(.62, .55), COL)          # radians a second: about 20 s and 10 s a turn
s1 = tex(ts, spin(.14, .9), MSK); s2 = tex(ts, spin(.24, .7), MSK)
uvn = E('Panner', speed_x=.05, speed_y=.035); C(E('TextureCoordinate', u_tiling=2.0, v_tiling=2.0), uvn, 'Coordinate'); tw = tex(ts, uvn, MSK)
w = E('Power', const_exponent=2.0); C(tw, w, 'Base', 'B'); w2 = mulc(w, 5.0)
big = op('Multiply', op('Add', mulc(s1, 1.0, 'G'), mulc(s2, .8, 'G')), w2); small = op('Add', mulc(s1, .9, 'R'), mulc(s2, .6, 'R')); stars = op('Add', mulc(big, 3.0), small)
starc = op('Multiply', stars, E('Constant3Vector', constant=X.LinearColor(1.0, .86, .55, 1)))
sn = E('Sine', period=3.2); C(E('Time'), sn); br = E('Add', const_b=1.0); C(mulc(sn, .16), br, 'A')
arms = op('Multiply', op('Add', mulc(a1, 1.15, 'RGB'), mulc(a2, .55, 'RGB')), br)
gl = E('ScalarParameter', parameter_name='Glow', default_value=1.5); out = op('Multiply', op('Add', arms, starc), gl)
ML.connect_material_property(out, '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.recompile_material(m); EAL.save_loaded_asset(m, False)
o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.generate_lightmap_u_vs = False; o.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
sm = imp(G + 'blender/out/SM_StarGalaxy.fbx', R + '/Props', 'SM_StarGalaxy', o); sm.set_material(0, m); EAL.save_loaded_asset(sm, False)
S = X.get_editor_subsystem(X.EditorActorSubsystem); A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; g = A['ML2_StarGate']; c = g.get_components_by_class(X.StaticMeshComponent)[0]
g.modify(); c.modify(); [c.set_material(k, c.static_mesh.get_material(k)) for k in range(4)]        # the placed prop still held its old one-picture material
if 'ML2_StarGalaxy' in A: S.destroy_actor(A['ML2_StarGalaxy'])
a = S.spawn_actor_from_object(sm, g.get_actor_location(), g.get_actor_rotation()); a.set_actor_label('ML2_StarGalaxy'); a.set_actor_scale3d(g.get_actor_scale3d()); k = a.static_mesh_component; k.set_collision_enabled(X.CollisionEnabled.NO_COLLISION); k.set_editor_property('cast_shadow', False)
q, e = a.get_actor_bounds(False); P('galaxy at', [round(v) for v in (q.x, q.y, q.z, e.x, e.y, e.z)], [x.get_name() for x in c.get_materials()], 'stats', ML.get_statistics(m).num_pixel_shader_instructions)
