
import unreal
NAMES=['Bootcrab', 'Brainstalker', 'Coatrat', 'Fungo', 'Gloop', 'Gogtoad', 'Grinbat', 'Hexhound', 'Kraklaw', 'Lampgrub', 'Mothrax', 'Pogoblin', 'Stitchy', 'Voltjaw', 'Wraplet', 'Cogwraith', 'Flaskmaw', 'Voidling', 'Hydragoo', 'Spiralord', 'Hexeye', 'Pyrowyrm', 'Fangrave', 'Howlgrim', 'Beakerbug', 'Sludgepup', 'Boltmouse', 'Petriblob', 'Syringler', 'Coilsnake', 'Moldmunch', 'Gaugeowl', 'Vatgator', 'Clonekin', 'Magnetmaw', 'Hazbrute', 'Plasmaray']
MUTS=["Radiant","Toxic","Frozen","Molten","Shadow","Ghost","Cosmic","Glitch","Prism","Candy","Crystal","Crimson"]
MATN=["M_Mut_Radiant","M_Mut_Toxic","M_Mut_Frozen","M_Mut_Molten","MI_Mut_Shadow","M_Mut_Ghost","M_Mut_Cosmic","M_Mut_Glitch","M_Mut_Prism","M_Mut_Candy","MI_Mut_Crystal","M_Mut_Crimson"]
R="/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon"
ar=unreal.AssetRegistryHelpers.get_asset_registry()
ALL={str(a.asset_name):str(a.package_name) for a in ar.get_assets_by_path(R,True)}
MATS=[unreal.EditorAssetLibrary.load_asset(ALL[n]) for n in MATN]
sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
def skin(bp,mat):
    for h in sub.k2_gather_subobject_data_for_blueprint(bp):
        o=unreal.SubobjectDataBlueprintFunctionLibrary.get_object(unreal.SubobjectDataBlueprintFunctionLibrary.get_data(h))
        if isinstance(o,unreal.SkeletalMeshComponent): o.set_editor_property('override_materials',[mat]); return True
    return False
def build(names):
    done=[]; bad=[]
    for n in names:
        for kind in ("","_Walk"):
            src=R+"/Props/Monsters/PB_Mon_%s%s"%(n,kind)
            if not unreal.EditorAssetLibrary.does_asset_exist(src): bad.append(src); continue
            for mi,mu in enumerate(MUTS):
                dst=R+"/Props/Monsters/Variants/PB_Mon_%s%s_%s"%(n,kind,mu)
                bp=unreal.EditorAssetLibrary.load_asset(dst) if unreal.EditorAssetLibrary.does_asset_exist(dst) else unreal.EditorAssetLibrary.duplicate_asset(src,dst)
                if not bp or not skin(bp,MATS[mi]): bad.append(dst); continue
                unreal.BlueprintEditorLibrary.compile_blueprint(bp)
                unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
                done.append(dst)
    return len(done),bad
