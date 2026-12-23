# Stun turret assets + devices (2026-12-22). Model: blender/stun_turret.py. Code: verse/stun_turret.verse + StunTurret section of
# monster_lab_game.verse. Run via MCP python; safe to run again. PART = 'assets' first, then compile the Verse, then PART = 'devices'.
import json
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools()
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Props'
G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
def imp(f, name, dest=D, mesh=False):
    t = X.AssetImportTask(); t.filename = G + f; t.destination_path = dest; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if mesh:
        o = X.FbxImportUI(); o.import_mesh = True; o.import_as_skeletal = False; o.import_materials = False; o.import_textures = False
        o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.set_editor_property('auto_generate_collision', False); o.static_mesh_import_data.generate_lightmap_u_vs = False; t.options = o
    at.import_asset_tasks([t]); return X.load_asset(f'{dest}/{name}')
def mi(name, parent, src=None):
    p = f'{D}/{name}'
    if not EAL.does_asset_exist(p):
        if src: EAL.duplicate_asset(src, p)
        else: at.create_asset(name, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    m = X.load_asset(p); m.modify()
    if parent: ML.set_material_instance_parent(m, X.load_asset(parent))
    return m
if PART == 'assets':
    c = imp('blender/out/stun_turret/StunTurret.png', 'T_StunTurret_C'); n = imp('blender/out/stun_turret/StunTurret_normal.png', 'T_StunTurret_N')
    n.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); n.set_editor_property('srgb', False); n.set_editor_property('flip_green_channel', True); n.set_editor_property('max_texture_size', 1024)
    paint = mi('MI_StunTurret', R + '/Materials/M_MonsterTex')
    ML.set_material_instance_texture_parameter_value(paint, 'Color', c); ML.set_material_instance_texture_parameter_value(paint, 'Normal', n); ML.set_material_instance_scalar_parameter_value(paint, 'Roughness', 0.42); ML.update_material_instance(paint)
    glow = mi('MI_StunTurret_Glow', None, R + '/Map/MI_Lab_Glow')
    ML.set_material_instance_vector_parameter_value(glow, 'Color', X.LinearColor(0.02, 0.42, 1.0, 1.0)); ML.set_material_instance_scalar_parameter_value(glow, 'Emit', 0.35); ML.update_material_instance(glow)
    glass = X.load_asset(R + '/Map/Materials/M_LabGlassClear'); slot = {'Paint': paint, 'Glass': glass, 'Glow': glow}
    for x in (c, n, paint, glow): EAL.save_loaded_asset(x, False)
    for name in ('SM_TurretBase', 'SM_TurretHead', 'SM_ZapBolt'):
        m = imp(f'blender/out/stun_turret/{name}.fbx', name, mesh=True); m.modify()
        for s, x in slot.items():
            if m.get_material_index(s) >= 0: m.set_material(m.get_material_index(s), x)
        if name != 'SM_TurretBase': X.EditorStaticMeshLibrary.remove_collisions(m)
        if name == 'SM_TurretBase':   # solid up to the jar, so nobody stands inside the head (the FBX's UCX shape doesn't come in)
            bs = m.get_editor_property('body_setup'); g = bs.get_editor_property('agg_geom'); k = X.KBoxElem()
            for key, v in (('center', X.Vector(0, 0, 75)), ('x', 84.0), ('y', 84.0), ('z', 150.0)): k.set_editor_property(key, v)
            g.set_editor_property('box_elems', [k]); bs.set_editor_property('agg_geom', g)
        EAL.save_loaded_asset(m, False); b = m.get_bounding_box()
        P(name, 'cm', [(round(getattr(b.min, k)), round(getattr(b.max, k))) for k in 'xyz'], 'tris', m.get_num_triangles(0), [(s, m.get_material(m.get_material_index(s)).get_name()) for s in slot if m.get_material_index(s) >= 0], 'slots', len(m.static_materials),
          'collision', X.EditorStaticMeshLibrary.get_simple_collision_count(m), X.EditorStaticMeshLibrary.get_convex_collision_count(m))
    P('zap', imp('uefn/sfx/Turret_Zap.wav', 'Turret_Zap', R + '/Audio')); EAL.save_asset(R + '/Audio/Turret_Zap', False)
if PART == 'devices':
    S = X.get_editor_subsystem(X.EditorActorSubsystem); A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    sp = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps({'TurretTimers': []}), bOverrideUnchangedValues=True)
    for l in [k for k in A if k == 'ML2_AudioZap' or k.startswith('ML2_TurretTimer')]: S.destroy_actor(A[l])
    z = S.duplicate_actor(A['ML2_AudioSlap']); z.modify(); z.set_actor_label('ML2_AudioZap'); z.set_editor_property('audio', X.load_asset(R + '/Audio/Turret_Zap'))
    z.set_actor_location(A['ML2_AudioSlap'].get_actor_location() + X.Vector(0, 200, 0), False, False)
    timers = []
    for L in range(8):   # the countdown over each lab's turret: a copy of that lab's own shelf tag, so it already faces the door
        t = S.duplicate_actor(A[f'ML2_TagS{L * 8}']); t.modify(); t.set_actor_label(f'ML2_TurretTimer{L}'); t.set_actor_scale3d(X.Vector(1.5, 1.5, 1.5)); t.set_actor_rotation(X.Rotator(0, 0, 0), False); d = A[f'ML2_L{L}_Door'].get_actor_location(); sg = 1 if d.y > 0 else -1
        t.set_actor_location(X.Vector(d.x, d.y + sg * 800, d.z + 260), False, False); timers.append({'refPath': t.get_path_name()})
        ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': t.get_path_name()}))
        for o in ol:   # 24 is the most it takes; the actor scale does the rest
            if o['displayName'] == 'Text Size': await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': t.get_path_name()}, optionName=o['name'], value='24')
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, bOverrideUnchangedValues=True, values=json.dumps({'TurretTimers': timers, 'ZapSound': {'refPath': z.get_path_name()}}))
    dev.modify()
    chk = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['TurretTimers', 'ZapSound']))
    P('wired timers', len(chk.get('TurretTimers', [])), str(chk.get('ZapSound'))[-40:], 'audio', z.get_editor_property('audio').get_name())
