# The six machines in real 4K (zaiyh 2026-12-22): UEFN ships textures at 2048 at most, so each machine is cut into quarters with a
# 2048 picture each (blender/tile4k.py + tile4k_pics.py). JOBS picks which to bring in. Old one-picture textures stay until size_report says otherwise.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Props'; ML = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools()
T = 'C:/Users/isaia/AppData/Local/Temp/claude/s/162848382622/scratchpad/tile4k/'
ALL = {'fuse_machine': ('FuseMachine', .5), 'wave_portal': ('WavePortal', .4), 'gear_stall': ('GearStall', .6), 'labstore_stall': ('LabStoreStall', .6), 'wheel_stand': ('WheelStand', .3), 'star_gate': ('StarGate', .4)}
JOBS = globals().get('JOBS', list(ALL)); sub = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); base = X.load_asset(R + '/Materials/M_MonsterTex'); save = lambda a: EAL.save_loaded_asset(a, False)
def imp(f, name, opts=None):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = D; t.destination_name = name; t.automated = True; t.replace_existing = True; t.save = False
    if opts: t.options = opts
    at.import_asset_tasks([t]); return X.load_asset(f'{D}/{name}')
for raw in JOBS:
    nm, fb = ALL[raw]; mis = []
    for k in range(4):
        c = imp(f'{T}{raw}/T_{raw}_C{k}.png', f'T_{nm}_C{k}'); n = imp(f'{T}{raw}/T_{raw}_N{k}.png', f'T_{nm}_N{k}')
        n.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); n.set_editor_property('srgb', False); n.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP)
        c.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_DEFAULT); c.set_editor_property('srgb', True)
        for t in (c, n): t.set_editor_property('address_x', X.TextureAddress.TA_CLAMP); t.set_editor_property('address_y', X.TextureAddress.TA_CLAMP); save(t)
        p = f'{D}/MI_{nm}_{k}'
        if not EAL.does_asset_exist(p): at.create_asset(f'MI_{nm}_{k}', D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
        mi = X.load_asset(p); ML.set_material_instance_parent(mi, base); ML.set_material_instance_texture_parameter_value(mi, 'Color', c); ML.set_material_instance_texture_parameter_value(mi, 'Normal', n)
        ML.set_material_instance_scalar_parameter_value(mi, 'Roughness', .45); ML.set_material_instance_scalar_parameter_value(mi, 'EdgeGlow', 0.0); ML.update_material_instance(mi); save(mi); mis.append(mi)
    o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.generate_lightmap_u_vs = False
    m = imp(f'{T}{raw}/SM_{nm}.fbx', f'SM_{nm}', o); m.modify()
    m.set_editor_property('static_materials', [X.StaticMaterial(material_interface=mis[int(str(s.material_slot_name)[-1])] if str(s.material_slot_name)[:1] == 'T' and str(s.material_slot_name)[-1] in '0123' else mis[0], material_slot_name=s.material_slot_name) for s in m.static_materials])
    ns = sub.get_nanite_settings(m); ns.set_editor_property('enabled', True); ns.set_editor_property('keep_percent_triangles', .25); ns.set_editor_property('fallback_target', X.NaniteFallbackTarget.PERCENT_TRIANGLES); ns.set_editor_property('fallback_percent_triangles', fb); sub.set_nanite_settings(m, ns, apply_changes=True)
    bs = m.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); save(m); b = m.get_bounding_box()
    P(nm, [round(v) for v in (b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z)], m.get_num_nanite_triangles(), m.get_num_triangles(0), [(str(s.material_slot_name), s.material_interface.get_name()) for s in m.static_materials], c.blueprint_get_size_x())
