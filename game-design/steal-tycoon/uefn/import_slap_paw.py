# Slap glove model: SM_SlapPaw (30K tris, 4096 colour + normal) into StealTycoon/Props through import_static.py, then full-size
# textures, a wetter surface and no collision (it floats next to its own player). Run via MCP python.
ITEMS = [('slap_paw', 'SM_SlapPaw')]
exec(open('C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/import_static.py').read())
for n in ('T_SlapPaw_C', 'T_SlapPaw_N'):
    t = X.load_asset(f'{D}/{n}'); t.modify(); t.set_editor_property('lod_bias', 0); t.set_editor_property('max_texture_size', 0); EAL.save_loaded_asset(t, False)
mi = X.load_asset(f'{D}/MI_SlapPaw'); mi.modify(); ML.set_material_instance_scalar_parameter_value(mi, 'Roughness', 0.28); ML.update_material_instance(mi); EAL.save_loaded_asset(mi, False)
m = X.load_asset(f'{D}/SM_SlapPaw'); m.modify(); m.set_material(0, mi)
m.get_editor_property('body_setup').set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
X.EditorStaticMeshLibrary.remove_collisions(m); EAL.save_loaded_asset(m, False)
b = m.get_bounding_box()
P(OUT, 'size cm', [round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.max.z - b.min.z)], 'mat', m.get_material(0).get_name(),
  [(x, X.load_asset(f'{D}/{x}').blueprint_get_size_x(), X.load_asset(f'{D}/{x}').get_editor_property('lod_bias')) for x in ('T_SlapPaw_C', 'T_SlapPaw_N')])
