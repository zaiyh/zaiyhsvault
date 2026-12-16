# Lists Fortnite gallery / prop assets whose names match map-building keywords (read-only).
import unreal
reg = unreal.AssetRegistryHelpers.get_asset_registry()
words = ["diner", "gasstation", "gas_station", "train", "rail", "streetlight", "street_light", "lamppost", "road",
         "highway", "car_", "sedan", "truck", "bus", "busstop", "bus_stop", "billboard", "powerline", "telephonepole",
         "fence", "cornfield", "corn", "barn", "farm", "depot", "station", "platform", "wreck", "junk"]
hits = {}
assets = []
for mod, cls in (("/Script/Engine", "Blueprint"), ("/Script/Engine", "StaticMesh"), ("/Script/FortniteGame", "FortPlaysetItemDefinition")):
    got = reg.get_assets(unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath(mod, cls)], recursive_paths=True))
    unreal.log("BTPY props class %s got %s" % (cls, None if got is None else len(got)))
    assets += list(got or [])
unreal.log("BTPY props scanned %d" % len(assets))
for a in assets:
    n = str(a.asset_name).lower()
    c = str(a.asset_class_path.asset_name)
    if c not in ("Blueprint", "BlueprintGeneratedClass", "StaticMesh", "FortPlaysetItemDefinition", "FortPlaysetPropItemDefinition", "World"):
        continue
    for w in words:
        if w in n:
            hits.setdefault(w, []).append("%s %s" % (c, a.package_name))
            break
for w, l in hits.items():
    unreal.log("BTPY props %s count=%d" % (w, len(l)))
    for x in l[:12]:
        unreal.log("BTPY props   %s" % x)
unreal.log("BTPY props done")
