# Imports the Blender giant parts (FBX, metres) into /MyProjectBeastTrainTest/Giant.
import unreal, os
SRC = r"C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out"
DEST = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Giant"
tasks = []
for n in ("SM_Giant_Body", "SM_Giant_Thigh", "SM_Giant_Shin"):
    t = unreal.AssetImportTask()
    t.filename = os.path.join(SRC, n + ".fbx")
    t.destination_path = DEST
    t.automated = True
    t.replace_existing = True
    t.save = True
    tasks.append(t)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
for t in tasks:
    unreal.log("BTPY import %s -> %s" % (os.path.basename(t.filename), list(t.imported_object_paths)))
for p in unreal.EditorAssetLibrary.list_assets(DEST, recursive=True):
    a = unreal.EditorAssetLibrary.load_asset(p)
    if isinstance(a, unreal.StaticMesh):
        b = a.get_bounding_box()
        unreal.log("BTPY mesh %s min=%s max=%s" % (p, b.min, b.max))
    else:
        unreal.log("BTPY asset %s %s" % (p, a.get_class().get_name()))
unreal.log("BTPY import done")
