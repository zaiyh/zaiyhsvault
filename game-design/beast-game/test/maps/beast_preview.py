"""Temporary editor copies of the beast's part meshes in a row (TMP_beast_*) for renders. python beast_preview.py add|remove"""
import sys
from ue import t
src = r'''import unreal
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_actor_label().startswith("TMP_beast_"): sub.destroy_actor(a)
o = open(r"C:/Users/isaia/Documents/Fortnite Projects/MyProjectBeastTrainTest/Saved/bt/out_bp.txt", "w")
if "%s" == "add":
    ar = unreal.AssetRegistryHelpers.get_asset_registry(); x = 0
    for a in sorted(ar.get_assets_by_path("/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Beast", recursive=True), key=lambda a: str(a.asset_name)):
        if str(a.asset_class_path.asset_name) == "StaticMesh" and str(a.asset_name).startswith("SM_Beast_"):
            m = a.get_asset(); b = m.get_bounding_box()
            act = sub.spawn_actor_from_object(m, unreal.Vector(-61000.0, 4000.0 + x - b.min.y, -b.min.z))
            act.set_actor_label("TMP_beast_%%s" %% a.asset_name); x += (b.max.y - b.min.y) + 60
            o.write("%%s %%.0f\n" %% (a.asset_name, b.max.z - b.min.z))
    o.write("width %%.0f\n" %% x)
o.close()
''' % sys.argv[1]
t('editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'execute_python', {'script': {'content': src, 'language': 'Python'}})
print(open("out_bp.txt").read())
