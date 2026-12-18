"""Temporary editor copies of the runtime ride tunnel + track at RideAt (TMP_ride_*), for renders. python ride_preview.py add|remove"""
import sys
from ue import t
mode = sys.argv[1]
src = r'''import unreal
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    if a.get_actor_label().startswith("TMP_ride_"): sub.destroy_actor(a)
if "%s" == "add":
    R = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Train/"
    for n in ("SM_Train_Tunnel", "SM_Train_Track"):
        m = unreal.load_asset(R + n)
        for i in range(-12, 13):
            a = sub.spawn_actor_from_object(m, unreal.Vector(-40000.0 + i * 1024.0, 0.0, 0.0))
            a.set_actor_label("TMP_ride_%%s_%%d" %% (n[-6:], i + 12))
''' % mode
t('editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'execute_python', {'script': {'content': src, 'language': 'Python'}})
print(mode, "done")
