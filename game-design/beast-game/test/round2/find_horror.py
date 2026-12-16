# Read-only: lists the Creative survival-horror music assets.
import unreal
reg = unreal.AssetRegistryHelpers.get_asset_registry()
out = []
for mod, cls in (("/Script/Engine", "SoundWave"), ("/Script/Engine", "SoundCue"), ("/Script/MetasoundEngine", "MetaSoundSource")):
    for a in list(reg.get_assets(unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath(mod, cls)], recursive_paths=True)) or []):
        p = str(a.package_name)
        if "Survival_Horror" in p or "SurvivalHorror" in p:
            d = ""
            if cls == "SoundWave":
                try:
                    d = "%.1fs" % unreal.load_asset(p).get_editor_property("duration")
                except Exception as e:
                    d = "?"
            out.append("%s %s %s" % (cls, p, d))
for x in sorted(out):
    unreal.log("BTPY hor %s" % x)
unreal.log("BTPY hor done %d" % len(out))
