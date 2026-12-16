import unreal, os, traceback
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe.txt")
L = []
def p(*a): L.append(" ".join(str(x) for x in a))
try:
    p("version", unreal.SystemLibrary.get_engine_version())
    names = dir(unreal)
    p("count", len(names))
    for k in ("Subsystem","verse","creative_prop","creativeprop","npc","teleporter","AssetTools","FortCreative","StaticMeshActor","Factory"):
        p("==", k, [n for n in names if k.lower() in n.lower()][:80])
    s = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in s.get_all_level_actors():
        p("ACTOR", a.get_actor_label(), a.get_class().get_path_name(), a.get_actor_location())
    ar = unreal.AssetRegistryHelpers.get_asset_registry()
    for path in ("/Engine/BasicShapes",):
        p(path, [str(x.package_name) for x in ar.get_assets_by_path(path, True)][:30])
except Exception:
    p(traceback.format_exc())
open(out, "w", encoding="utf-8").write("\n".join(L))
print("probe done")
