# Finds the Day Sequence device blueprint in the asset registry (read-only).
import unreal
ar = unreal.AssetRegistryHelpers.get_asset_registry()
f = unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "Blueprint")], recursive_paths=True)
n = 0
for d in ar.get_assets(f):
    name = str(d.asset_name)
    if "daysequence" in name.lower().replace("_", ""):
        unreal.log("BTPY dayseq %s" % d.package_name)
        n += 1
unreal.log("BTPY dayseq done %d" % n)
