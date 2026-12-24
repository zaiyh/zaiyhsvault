# 2026-12-24: now imports blender/out/labpod_slim = labpod_stairs without the faces nobody can see (blender/drop_hidden.py). Undo: labpod_stairs below, run again.
# 2026-12-22: blender/out/labpod_stairs (lab_pod.py --glass with the stairs outside).
# Glass lab (zaiyh 2026-12-21: "almost all windows with pillars so people can see in"). Imports blender/out/labpod_glass
# (lab_pod.py --glass) as StealTycoon/Map/SM_LabPodGlass with SM_LabPod's import settings and materials (matched by slot
# name), then swaps every MLM_L#_Pod to it, carrying each lab's per-slot overrides (accent/glow colours, clear glass)
# by slot name. SM_LabPod (the old lab) was deleted 2026-12-22; its settings now come from SM_LabPodGlass itself.
X = unreal; sml = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); at = X.AssetToolsHelpers.get_asset_tools(); EAL = X.EditorAssetLibrary
D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
FBX = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/labpod_slim/SM_LabPod.fbx'
MODE = 'glass'
was = old = X.load_asset(f'{D}/SM_LabPodGlass'); P('slots before', [str(s.material_slot_name) for s in was.static_materials] if was else None)
slot = lambda s: str(s.material_slot_name).split('_')[0]
if MODE == 'glass':
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
    sm.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    sm.set_editor_property('build_nanite', False)
    t = X.AssetImportTask(); t.filename = FBX; t.destination_path = D; t.destination_name = 'SM_LabPodGlass'
    t.automated = True; t.save = False; t.replace_existing = True; t.options = ui
    at.import_asset_tasks([t])
    new = X.load_asset(f'{D}/SM_LabPodGlass')
    base = {slot(s): s.material_interface for s in old.static_materials}
    mats = new.static_materials
    for k, s in enumerate(mats):
        s.material_interface = base.get(slot(s)); mats[k] = s
    new.static_materials = mats
    bs = new.get_editor_property('body_setup')
    bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    new.set_editor_property('body_setup', bs)
    ns = sml.get_nanite_settings(new); ns.set_editor_property('fallback_target', X.NaniteFallbackTarget.PERCENT_TRIANGLES)
    ns.set_editor_property('fallback_percent_triangles', 1.0); ns.set_editor_property('keep_percent_triangles', 1.0)
    sml.set_nanite_settings(new, ns, apply_changes=True)
    step = lambda p, z: (lambda q: (setattr(q, 'percent_triangles', p), setattr(q, 'screen_size', z), q)[2])(X.EditorScriptingMeshReductionSettings())
    o = X.EditorScriptingMeshReductionOptions(); o.auto_compute_lod_screen_size = False; o.reduction_settings = [step(1.0, 1.0), step(.5, .2)]; sml.set_lods(new, o)   # as in full_detail.py
    EAL.save_asset(f'{D}/SM_LabPodGlass', only_if_is_dirty=False)
    to = new
else:
    to = old
S = X.get_editor_subsystem(X.EditorActorSubsystem)
n = 0; miss = []
for a in S.get_all_level_actors():
    lb = a.get_actor_label()
    if not (lb.startswith('MLM_L') and lb.endswith('_Pod')): continue
    c = a.get_components_by_class(X.StaticMeshComponent)[0]
    fr = c.static_mesh
    ov = {slot(s): c.get_material(i) for i, s in enumerate(fr.static_materials)}   # what each slot shows now
    c.set_static_mesh(to)
    for i, s in enumerate(to.static_materials):
        m = ov.get(slot(s))
        if m: c.set_material(i, m)
        else: miss.append((lb, slot(s)))
    n += 1
b = to.get_bounding_box()
P('pods', n, 'mesh', to.get_name(), 'size', round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.max.z - b.min.z),
  'slots', [slot(s) for s in to.static_materials], 'missing', miss[:5])
