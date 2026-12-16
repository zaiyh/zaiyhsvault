import unreal, os, traceback
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "place.txt")
L = []
def p(*a): L.append(" ".join(str(x) for x in a))
try:
    ar = unreal.AssetRegistryHelpers.get_asset_registry()
    found = [x for x in ar.get_assets_by_path("/MyProjectBeastTrainTest", True)]
    for x in found: p("ASSET", x.package_name, x.asset_name, x.asset_class_path.asset_name)
    roots = [str(r) for r in ar.get_sub_paths("/", False) if "2c5cb15c" in str(r) or "Beast" in str(r)]
    p("ROOTS", roots)
    for r in roots:
        for x in ar.get_assets_by_path(r, True): p("A2", x.package_name, x.asset_name, x.asset_class_path.asset_name)
    cls = [c for c in unreal.ObjectIterator(unreal.Class) if "train_test" in c.get_name()]
    for c in cls: p("CLASS", c.get_path_name())
    s = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    if not any("train_test" in a.get_class().get_name() for a in s.get_all_level_actors()):
        for c in cls:
            if c.get_name().startswith(("SKEL","REINST","TRASH")): continue
            a = s.spawn_actor_from_class(c, unreal.Vector(0, 600, 0))
            p("SPAWN", a, a and a.get_class().get_path_name())
            if a: a.set_actor_label("TrainTest"); break
    for a in s.get_all_level_actors(): p("ACTOR", a.get_actor_label(), a.get_class().get_path_name(), a.get_actor_location())
except Exception:
    p(traceback.format_exc())
open(out, "w", encoding="utf-8").write("\n".join(L))
