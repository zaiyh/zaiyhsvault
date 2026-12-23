# PB_Mon_<n>_Walk = copy of PB_Mon_<n> whose Monster component plays the walk loop (import_walks.py made the anims).
# New-rig monsters swap mesh too and scale up so their height matches the idle mesh. YAW adds a turn if a rig faces another way.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); returns OUT.
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
EAL = X.EditorAssetLibrary
sds = X.get_engine_subsystem(X.SubobjectDataSubsystem); L = X.SubobjectDataBlueprintFunctionLibrary
NEW = ['Stitchy', 'Coatrat', 'Voltjaw', 'Fungo', 'Hexhound', 'Brainstalker', 'Shockfin', 'Shardhulk', 'Plaguebeak', 'Rustreaper', 'Cryotitan', 'Valerie']
ALL = ['Bootcrab', 'Brainstalker', 'Coatrat', 'Fungo', 'Gloop', 'Gogtoad', 'Grinbat', 'Hexhound', 'Kraklaw', 'Lampgrub',
       'Mothrax', 'Pogoblin', 'Stitchy', 'Voltjaw', 'Wraplet', 'Shockfin', 'Shardhulk', 'Plaguebeak', 'Rustreaper', 'Cryotitan', 'Chompvine', 'Vialwidow', 'Dreadlure', 'Scalpede', 'Valerie', 'Yetling', 'Gutterling', 'Crickneck', 'Lockergeist', 'Gravelynx', 'Hollowsuit', 'Blinkless']
YAW = globals().get('YAW', {})
ONLY = globals().get('ONLY')
OUT = []
for n in ALL:
    if ONLY and n not in ONLY:
        continue
    d = f'{R}/{n}_Meshy'; src = f'{R}/Props/Monsters/PB_Mon_{n}'; dst = src + '_Walk'
    if EAL.does_asset_exist(dst):
        EAL.delete_asset(dst)
    bp = EAL.duplicate_asset(src, dst)
    sk = None
    for h in sds.k2_gather_subobject_data_for_blueprint(bp):
        o = L.get_object(L.get_data(h))
        if o and o.get_name().startswith('Monster'):
            sk = o
    old = X.load_asset(f'{d}/SK_{n}Meshy')
    s = sk.get_editor_property('relative_scale3d').x
    if n in NEW:
        mesh = X.load_asset(f'{d}/SK_{n}Walk'); anim = X.load_asset(f'{d}/SK_{n}Walk_Anim')
        s *= old.get_bounds().box_extent.z / mesh.get_bounds().box_extent.z
    else:
        mesh = old; anim = X.load_asset(f'{d}/SK_{n}Meshy_Walk')
    sk.set_editor_property('skeletal_mesh_asset', mesh)
    ad = sk.get_editor_property('animation_data')
    ad.set_editor_property('anim_to_play', anim); ad.set_editor_property('saved_looping', True); ad.set_editor_property('saved_playing', True)
    sk.set_editor_property('animation_data', ad)
    sk.set_editor_property('relative_scale3d', X.Vector(s, s, s))
    if n in YAW:
        sk.set_editor_property('relative_rotation', X.Rotator(0, 0, YAW[n]))
    X.BlueprintEditorLibrary.compile_blueprint(bp); EAL.save_loaded_asset(bp)
    OUT.append((n, round(s, 3), anim.get_name() if anim else None))
OUT
