# Read-only: lists ground-like actors and their bounds, and nav data.
import unreal
for a in unreal.EditorLevelLibrary.get_all_level_actors():
    c = a.get_class().get_name()
    n = a.get_name()
    if any(k in (n + c) for k in ("Plane", "Floor", "Landscape", "Nav", "Ground", "Terrain", "Island", "Water")):
        o, e = a.get_actor_bounds(False)
        unreal.log("BTPY %s | %s | center=%s extent=%s" % (n, c, o, e))
unreal.log("BTPY done")
