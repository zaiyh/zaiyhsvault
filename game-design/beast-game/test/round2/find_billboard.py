# Finds the Billboard device class so it can be spawned by script.
import unreal
ar = unreal.AssetRegistryHelpers.get_asset_registry()
f = unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "Blueprint")], recursive_paths=True)
hits = [a for a in ar.get_assets(f) if "illboard" in str(a.asset_name)]
for a in hits[:20]:
    unreal.log("BTPY bb %s %s" % (a.package_name, a.asset_name))
unreal.log("BTPY bb count %d" % len(hits))
