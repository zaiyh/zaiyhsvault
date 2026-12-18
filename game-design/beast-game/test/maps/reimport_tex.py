"""Re-import one PNG over an existing texture, keeping its settings. python reimport_tex.py <png> <asset name>"""
import sys
from ue import t
png, name = sys.argv[1].replace("\\", "/"), sys.argv[2]
src = r'''import unreal
o = open(r"C:/Users/isaia/Documents/Fortnite Projects/MyProjectBeastTrainTest/Saved/bt/out_reimp.txt", "w")
ar = unreal.AssetRegistryHelpers.get_asset_registry()
hits = [a for a in ar.get_assets_by_path("/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e", recursive=True) if str(a.asset_name) == "%s"]
for a in hits:
    tex = a.get_asset(); before = (tex.lod_group, tex.lod_bias, tex.never_stream)
    task = unreal.AssetImportTask(); task.filename = r"%s"; task.destination_path = str(a.package_path)
    task.destination_name = "%s"; task.replace_existing = True; task.replace_existing_settings = False; task.automated = True; task.save = True
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    tex = unreal.load_asset(str(a.package_name)); tex.set_editor_property("lod_group", before[0]); tex.set_editor_property("lod_bias", before[1]); tex.set_editor_property("never_stream", before[2])
    unreal.EditorAssetLibrary.save_asset(str(a.package_name))
    o.write("%%s %%s size %%s\n" %% (a.package_name, before, tex.blueprint_get_size_x()))
o.write("hits %%d\n" %% len(hits)); o.close()
''' % (name, png, name)
t('editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'execute_python', {'script': {'content': src, 'language': 'Python'}})
print(open("out_reimp.txt").read())
