# Swap the 4K Meshy retextures (meshy/meshy_retex.py) into the hub props' existing textures: same assets, same UVs,
# 2048 -> 4096 colour + normal (zaiyh 2026-12-21: props "very low resolution"). Run via MCP python.
import os
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); EAL = X.EditorAssetLibrary
RAW = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/meshy/raw/'
PR = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/'
CAM = lambda n: ''.join(w.capitalize() for w in n.split('_'))
NAMES = ['gear_stall', 'labstore_stall', 'kiosk', 'wheel_stand', 'fuse_machine', 'wave_portal', 'star_gate', 'slime_fountain',
         'mutant_tree', 'mutant_planter', 'lab_lamp', 'lab_bench', 'spec_tank']
FIX = {'labstore_stall': 'LabStoreStall'}
done = []
for n in NAMES:
    d = RAW + n + '/retex4k/'
    if not os.path.exists(d + n + '.png'): done.append((n, 'not ready')); continue
    c = FIX.get(n, CAM(n))
    col = f'T_{c}_C' if EAL.does_asset_exist(PR + f'T_{c}_C') else f'T_{c}'
    for src, dst, normal in ((d + n + '.png', col, False), (d + n + '_normal.png', f'T_{c}_N', True)):
        if not os.path.exists(src): continue
        t = X.AssetImportTask(); t.filename = src; t.destination_path = PR[:-1]; t.destination_name = dst
        t.automated = True; t.save = False; t.replace_existing = True; at.import_asset_tasks([t])
        tx = X.load_asset(PR + dst)
        if normal:
            tx.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); tx.set_editor_property('srgb', False)
            tx.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP)
        tx.set_editor_property('max_texture_size', 0); EAL.save_loaded_asset(tx)
        done.append((dst, tx.blueprint_get_size_x()))
for x in done: P(x)
