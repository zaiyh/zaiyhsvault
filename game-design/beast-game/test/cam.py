# Puts the editor camera at the spawn looking at the mode pads (then at START), for a facing check.
import unreal, sys
ues = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
which = open(r"C:/Users/isaia/Documents/Fortnite Projects/MyProjectBeastTrainTest/Saved/bt/cam.txt").read().strip()
if which == "start":
    ues.set_level_viewport_camera_info(unreal.Vector(0.0, 150.0, 220.0), unreal.Rotator(0.0, 8.0, -90.0))
else:
    ues.set_level_viewport_camera_info(unreal.Vector(0.0, -150.0, 220.0), unreal.Rotator(0.0, 8.0, 90.0))
unreal.log("BTPY cam %s" % which)
