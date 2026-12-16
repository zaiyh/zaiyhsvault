# Second read-only search: train/rail/pole meshes, whole folders of the diner/gas kits, and scary music stings.
import unreal
reg = unreal.AssetRegistryHelpers.get_asset_registry()
def assets_of(mod, cls):
    return list(reg.get_assets(unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath(mod, cls)], recursive_paths=True)) or [])
meshes = assets_of("/Script/Engine", "StaticMesh")
words = ["locomotive", "boxcar", "railcar", "traincar", "train_car", "tram", "subway", "railroad", "railway", "traintrack",
         "train_track", "tracks", "telephonepole", "telephone_pole", "powerpole", "power_pole", "utilitypole", "utility_pole",
         "powerline", "streetlamp", "street_lamp", "streetlight", "busstop", "bus_stop", "bench", "lamp_post"]
for w in words:
    l = [str(a.package_name) for a in meshes if w in str(a.asset_name).lower()]
    if l:
        unreal.log("BTPY p2 %s count=%d" % (w, len(l)))
        for x in l[:10]:
            unreal.log("BTPY p2   %s" % x)
for folder in ("/Game/Environments/Arid/Diner/", "/Game/Environments/Arid/Props/Gas_Station/", "/BREnv_Sets_Vega_Transit/", "/Game/Environments/Helios/Props/Transit/"):
    l = [str(a.asset_name) for a in meshes if str(a.package_name).startswith(folder)]
    unreal.log("BTPY p2 FOLDER %s count=%d: %s" % (folder, len(l), ", ".join(sorted(l))[:1500]))
snd = []
for mod, cls in (("/Script/Engine", "SoundWave"), ("/Script/Engine", "SoundCue"), ("/Script/MetasoundEngine", "MetaSoundSource")):
    snd += assets_of(mod, cls)
unreal.log("BTPY p2 sounds total %d" % len(snd))
for w in ["sting", "horror", "scary", "creepy", "spooky", "dread", "tension", "suspense", "jumpscare", "scare", "eerie", "death", "eliminated", "gameover", "game_over", "defeat"]:
    l = [str(a.package_name) for a in snd if w in str(a.asset_name).lower()]
    if l:
        unreal.log("BTPY p2 SND %s count=%d" % (w, len(l)))
        for x in l[:10]:
            unreal.log("BTPY p2   %s" % x)
unreal.log("BTPY p2 done")
