# Lists lighting / time-of-day actors in the open level (read-only).
import unreal
keys = ("time", "day", "sky", "light", "fog", "atmos", "cloud", "post", "island", "rig")
for a in unreal.EditorLevelLibrary.get_all_level_actors():
    cls = a.get_class().get_name()
    if any(k in cls.lower() for k in keys) or any(k in a.get_actor_label().lower() for k in keys):
        unreal.log("BTPY light %s | %s | %s" % (a.get_actor_label(), cls, a.get_path_name()))
ws = unreal.EditorLevelLibrary.get_editor_world().get_world_settings()
for p in ("disable_all_time_of_day_managers", "b_disable_all_time_of_day_managers"):
    try:
        unreal.log("BTPY world %s=%s" % (p, ws.get_editor_property(p)))
    except Exception as e:
        unreal.log("BTPY world no %s" % p)
unreal.log("BTPY light done")
