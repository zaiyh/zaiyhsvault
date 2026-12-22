# Sharper monsters (blender/rebake_sharp.py -> meshy/sharp/<n>/): swaps the skeletal mesh (new UVs only), colour, normal and glow
# texture inside the assets the game already uses. Animations and skeletons are not imported again; material slots are put back
# exactly as they were (the walk meshes use a slot called Mon). Set ONLY = ['Vatgator', ...] first. Prints before/after to compare.
import os
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); EAL = X.EditorAssetLibrary; SE = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
SRC = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/meshy/sharp/'
info = lambda s: (SE.get_num_verts(s, 0), [round(v, 1) for v in s.get_bounds().box_extent.to_tuple()], s.skeleton.get_name(), [(str(m.material_slot_name), m.material_interface.get_name() if m.material_interface else None) for m in s.materials])


def run(f, d, n, o=None):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = d; t.destination_name = n; t.automated = True; t.save = False; t.replace_existing = True
    if o: t.options = o
    at.import_asset_tasks([t])


for Cap in ONLY:
    d = f'{R}/{Cap}_Meshy'; s = SRC + Cap.lower() + f'/{Cap}_Meshy'
    for tag, tx in (('color', 'Color'), ('normal', 'Normal'), ('emissive', 'Emissive')):
        n = f'T_{Cap}Meshy_{tx}'
        if not os.path.exists(f'{s}_{tag}.png'):
            if EAL.does_asset_exist(f'{d}/{n}'): P(Cap, 'MISSING', tag)
            continue
        a = X.load_asset(f'{d}/{n}'); keep = {k: a.get_editor_property(k) for k in ('compression_settings', 'srgb', 'flip_green_channel', 'lod_group', 'lod_bias', 'max_texture_size', 'mip_gen_settings', 'never_stream')}
        run(f'{s}_{tag}.png', d, n); a = X.load_asset(f'{d}/{n}'); a.modify()
        for k, v in keep.items(): a.set_editor_property(k, v)
        # Epic's download limit is 400 MB (355 used on 2026-12-21): bump maps at half size look the same in game and save about 1.5 MB+ each.
        if tx == 'Normal': a.set_editor_property('max_texture_size', 1024)
        EAL.save_loaded_asset(a, False)
    for n, f in ((f'SK_{Cap}Meshy', s + '.fbx'), (f'SK_{Cap}Walk', s + '_Walk.fbx')):
        if not EAL.does_asset_exist(f'{d}/{n}'): continue
        a = X.load_asset(f'{d}/{n}'); was = info(a); slots = [(m.material_slot_name, m.material_interface) for m in a.materials]
        # 9 walk meshes were saved with the plain default material (import_walks.py set it without modify()), so they walked grey.
        slots = [(sn, X.load_asset(f'{d}/MI_{Cap}Meshy') if not mi or mi.get_name() == 'WorldGridMaterial' else mi) for sn, mi in slots]
        ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = True; ui.import_animations = False; ui.import_materials = False; ui.import_textures = False
        ui.mesh_type_to_import = X.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeleton = a.skeleton
        run(f, d, n, ui); a = X.load_asset(f'{d}/{n}'); a.modify(); mats = a.materials
        for i, (sn, mi) in enumerate(slots): m = mats[i]; m.material_slot_name = sn; m.material_interface = mi; mats[i] = m
        a.materials = mats; EAL.save_loaded_asset(a, False); now = info(a)
        P(n, 'SAME' if was[1:] == now[1:] and abs(was[0] - now[0]) < was[0] * .1 else 'DIFFERENT', was, now)
