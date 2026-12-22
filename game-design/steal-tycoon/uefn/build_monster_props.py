X=unreal; AT=X.AssetToolsHelpers.get_asset_tools(); EAL=X.EditorAssetLibrary
R='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
SIZE={'Bootcrab':(500,375),'Brainstalker':(201,191),'Coatrat':(161,180),'Fungo':(244,222),'Gloop':(211,206),'Gogtoad':(360,295),'Grinbat':(379,120),'Hexhound':(292,386),'Kraklaw':(321,315),'Lampgrub':(285,416),'Mothrax':(442,276),'Pogoblin':(184,115),'Stitchy':(177,124),'Voltjaw':(236,183),'Wraplet':(357,203)}
sds=X.get_engine_subsystem(X.SubobjectDataSubsystem); L=X.SubobjectDataBlueprintFunctionLibrary
if globals().get('ONLY'):   # new monsters: measured from the imported mesh
    _b=lambda n: X.load_asset(f'{R}/{n}_Meshy/SK_{n}Meshy').get_bounds().box_extent
    SIZE={n:SIZE.get(n) or (round(_b(n).x*2),round(_b(n).y*2)) for n in ONLY}
import sys
todo=list(SIZE)
done=[]
for n in todo:
    dst=f'{R}/Props/Monsters/PB_Mon_{n}'
    if EAL.does_asset_exist(dst): EAL.delete_asset(dst)
    bp=EAL.duplicate_asset(f'{R}/Props/PB_Jar', dst)
    hs=sds.k2_gather_subobject_data_for_blueprint(bp)
    root=hs[0]; base=None
    for h in hs:
        o=L.get_object(L.get_data(h))
        if o and o.get_name()=='StaticMeshComponent0': base=(h,o)
    base[1].set_editor_property('static_mesh', None)
    X.get_default_object(bp.generated_class()).set_editor_property('static_mesh', None)   # PB_Jar's class default is SM_Aura now: a dark drum around the monster

    p=X.AddNewSubobjectParams(parent_handle=base[0], new_class=X.SkeletalMeshComponent, blueprint_context=bp)
    nh,fail=sds.add_new_subobject(p)
    sds.rename_subobject(nh, X.Text('Monster'))
    sk=L.get_object(L.get_data(nh))
    sk.set_editor_property('skeletal_mesh_asset', X.load_asset(f'{R}/{n}_Meshy/SK_{n}Meshy')) if hasattr(sk,'skeletal_mesh_asset') else sk.set_editor_property('skeletal_mesh', X.load_asset(f'{R}/{n}_Meshy/SK_{n}Meshy'))
    sk.set_editor_property('animation_mode', X.AnimationMode.ANIMATION_SINGLE_NODE)
    ad=sk.get_editor_property('animation_data'); ad.set_editor_property('anim_to_play', X.load_asset(f'{R}/{n}_Meshy/SK_{n}Meshy_Anim')); ad.set_editor_property('saved_looping', True); ad.set_editor_property('saved_playing', True)
    sk.set_editor_property('animation_data', ad)
    s=min(150.0/max(SIZE[n]), 0.65)
    sk.set_editor_property('relative_scale3d', X.Vector(s, s, s))
    sk.set_collision_enabled(X.CollisionEnabled.NO_COLLISION)
    X.BlueprintEditorLibrary.compile_blueprint(bp); EAL.save_loaded_asset(bp); done.append((n, round(s,3)))
P('built', done)
