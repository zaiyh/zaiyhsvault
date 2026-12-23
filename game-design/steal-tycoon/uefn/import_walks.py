# Imports each monster's walk loop (meshy/game/<n>/<Cap>_Meshy_Walk.fbx) into <Cap>_Meshy/.
# SAME: anim only, onto the idle's skeleton -> SK_<Cap>Meshy_Walk (anim).
# NEW (Meshy rig / quad rig): a new skeletal mesh SK_<Cap>Walk + its anim, wearing MI_<Cap>Meshy.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); returns OUT.
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
SRC = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/meshy/game/'
SAME = ['Gloop', 'Gogtoad', 'Pogoblin', 'Lampgrub', 'Kraklaw', 'Bootcrab', 'Grinbat', 'Mothrax', 'Wraplet', 'Chompvine', 'Vialwidow', 'Dreadlure', 'Scalpede', 'Yetling', 'Gutterling', 'Crickneck', 'Lockergeist', 'Gravelynx', 'Hollowsuit', 'Blinkless']
NEW = ['Stitchy', 'Coatrat', 'Voltjaw', 'Fungo', 'Hexhound', 'Brainstalker', 'Shockfin', 'Shardhulk', 'Plaguebeak', 'Rustreaper', 'Cryotitan', 'Valerie']
ONLY = globals().get('ONLY')   # optional subset
EAL = X.EditorAssetLibrary
at = X.AssetToolsHelpers.get_asset_tools()
OUT = []


def task(f, dest, name, ui):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = dest; t.destination_name = name
    t.automated = True; t.save = True; t.replace_existing = True; t.options = ui
    return t


def match_root_scale(idle, walk):
    # an animation imported on its own loses the root bone's x100, so the monster shrinks to nothing
    t=str(X.AnimationLibrary.get_animation_track_names(walk)[0]); s=X.AnimationLibrary.get_bone_pose_for_frame(idle,t,0,False).scale3d; n=X.AnimationLibrary.get_num_frames(walk)+1
    ps=[X.AnimationLibrary.get_bone_pose_for_frame(walk,t,i,False) for i in range(n)]
    if abs(ps[0].scale3d.x-s.x)<.01: return 'ok already'
    walk.modify(); c=walk.controller; r=c.set_bone_track_keys(t,[p.translation for p in ps],[p.rotation for p in ps],[s]*n)
    X.EditorAssetLibrary.save_loaded_asset(walk,False); return r, n, X.AnimationLibrary.get_bone_pose_for_frame(walk,t,n//2,False).scale3d.x


for Cap in SAME + NEW:
    if ONLY and Cap not in ONLY:
        continue
    d = f'{R}/{Cap}_Meshy'; f = globals().get('SRC2', SRC) + Cap.lower() + f'/{Cap}_Meshy_Walk.fbx'
    ui = X.FbxImportUI(); ui.import_materials = False; ui.import_textures = False; ui.import_animations = True
    if Cap in SAME:
        ui.import_mesh = False; ui.import_as_skeletal = True
        ui.mesh_type_to_import = X.FBXImportType.FBXIT_ANIMATION
        ui.skeleton = X.load_asset(f'{d}/SK_{Cap}Meshy_Skeleton')
        t = task(f, d, f'SK_{Cap}Meshy_Walk', ui)
    else:
        ui.import_mesh = True; ui.import_as_skeletal = True
        ui.mesh_type_to_import = X.FBXImportType.FBXIT_SKELETAL_MESH
        t = task(f, d, f'SK_{Cap}Walk', ui)
    at.import_asset_tasks([t])
    got = [p.split('.')[-1] for p in t.imported_object_paths]
    if Cap in SAME: got.append(match_root_scale(X.load_asset(f'{d}/SK_{Cap}Meshy_Anim'), X.load_asset(f'{d}/SK_{Cap}Meshy_Walk')))
    if Cap in NEW:
        sk = X.load_asset(f'{d}/SK_{Cap}Walk')
        if sk:
            mi = X.load_asset(f'{d}/MI_{Cap}Meshy')
            mats = sk.materials
            for i in range(len(mats)):
                m = mats[i]; m.material_interface = mi; mats[i] = m
            sk.modify(); sk.materials = mats   # without modify() the material is not saved: 9 monsters walked grey until 2026-12-21
            EAL.save_loaded_asset(sk)
            got.append(('height', round(sk.get_bounds().box_extent.z * 2, 1), 'old', round(X.load_asset(f'{d}/SK_{Cap}Meshy').get_bounds().box_extent.z * 2, 1)))
    OUT.append((Cap, got))
OUT
