# Imports the Monster Book pictures cut by blender/book_cut.py over StealTycoon/Book, with the settings those pictures already have.
# PART 0-3 = a quarter each (one run has a time limit). The Verse table only needs blender/book_pics_table.py again when a NEW monster comes in.
import os, glob
X = unreal; EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Book'
K = ('compression_settings', 'srgb', 'lod_group', 'mip_gen_settings', 'never_stream', 'max_texture_size', 'filter', 'address_x', 'address_y'); ref = X.load_asset(R + '/T_Book_Voltjaw_Normal'); keep = {k: ref.get_editor_property(k) for k in K}
fs = sorted(glob.glob(SRC + '/*.png'))[PART::4]; ts = []
for f in fs: t = X.AssetImportTask(); t.filename = f; t.destination_path = R; t.destination_name = os.path.basename(f)[:-4]; t.automated = True; t.save = False; t.replace_existing = True; ts.append(t)
at.import_asset_tasks(ts); n = 0
for t in ts:
    a = X.load_asset(f'{R}/{t.destination_name}'); a.modify(); [a.set_editor_property(k, v) for k, v in keep.items()]; n += bool(EAL.save_loaded_asset(a, False))
P('book part', PART, n, 'of', len(fs), str(keep['compression_settings']), keep['never_stream'], keep['max_texture_size'])
