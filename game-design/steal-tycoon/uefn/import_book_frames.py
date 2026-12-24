# Imports the Monster Book's rarity frames (uefn/make_book_frames.py) into StealTycoon/Book with the Book pictures' settings, at full size.
import os
X = unreal; EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Book'
SRC = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/tex'
ref = X.load_asset(R + '/T_Book_Voltjaw_Normal'); ts = []
K = ('compression_settings', 'srgb', 'lod_group', 'mip_gen_settings', 'never_stream', 'filter', 'address_x', 'address_y')
for i in range(9):
    t = X.AssetImportTask(); t.filename = f'{SRC}/T_BookRar_{i}.png'; t.destination_path = R; t.destination_name = f'T_BookRar_{i}'; t.automated = True; t.save = False; t.replace_existing = True; ts.append(t)
at.import_asset_tasks(ts)
for t in ts:
    a = X.load_asset(f'{R}/{t.destination_name}'); a.modify(); [a.set_editor_property(k, ref.get_editor_property(k)) for k in K]; a.set_editor_property('max_texture_size', 0)
    P(t.destination_name, a.blueprint_get_size_x(), a.blueprint_get_size_y(), str(a.get_editor_property('compression_settings')), EAL.save_loaded_asset(a, False))
