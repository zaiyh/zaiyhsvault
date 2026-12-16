# Read-only: where the mode pads and player spawns really are.
import unreal
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in eas.get_all_level_actors():
    n = a.get_actor_label()
    if n in ("EasyPad", "MediumPad", "HardPad") or "PlayerStart" in a.get_class().get_name():
        b = a.get_actor_bounds(False)
        unreal.log("BTPY dump %s loc=%s yaw=%.0f boundsExt=%s" % (n, a.get_actor_location(), a.get_actor_rotation().yaw, b[1]))
unreal.log("BTPY dump done")
