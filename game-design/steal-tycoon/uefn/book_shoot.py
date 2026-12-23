# Monster Book pictures photographed in UEFN with the real materials (zaiyh 2026-12-22: "a picture of every monster"), instead of the Blender
# stand-ins. Sets up 24 monsters (8 x 3) of one look in the air above the map. MODE 'color' = the look on a plain backdrop, 'mask' = the same
# monsters flat white on black, which gives a clean cut-out. blender/book_cut.py cuts the photos. HALF 0 / 1 / 2 = monsters 0-23 / 24-47 / 48 and up.
# MODE 'clean' removes everything it made. Camera for every shot: see CAM below.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem); at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
import re, math
V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
src = open(V + 'verse/jar_roll.verse', encoding='utf-8').read(); names = re.findall(r'"([^"]+)"', re.search(r'MonsterNames:\[\]string = array\{(.*?)\}', src, re.S).group(1)); yaws = [float(v) for v in re.findall(r'-?\d+\.\d+', re.search(r'MonsterYaw:\[\]float = array\{(.*?)\}', src, re.S).group(1))]
TURNS = {'Lockergeist': -115}   # turned the other way, or its open door is out of sight
CELL = 200.0; MID = X.Vector(5500, 0, 9000)   # CAM: 5500+4537 (looking back along -x), pitch 0, yaw 180, fov 20 -> 8 cells across
import time; WHITE = f'M_TmpMask{int(time.time())}'   # a new name each run: the editor refuses the name of a deleted material
def mat(n, c):
    p = f'{R}/Tmp/{n}'
    if X.load_asset(p): return X.load_asset(p)   # not does_asset_exist: it stays true for a deleted one, and then the mask is not white
    m = at.create_asset(n, R + '/Tmp', X.Material, X.MaterialFactoryNew()); m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('two_sided', True); m.set_editor_property('used_with_skeletal_mesh', True)
    e = ML.create_material_expression(m, X.MaterialExpressionConstant3Vector); e.set_editor_property('constant', X.LinearColor(*c, 1)); ML.connect_material_property(e, '', X.MaterialProperty.MP_EMISSIVE_COLOR); ML.recompile_material(m); return m
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('THUMB_'): S.destroy_actor(a)
if MODE == 'clean':
    if EAL.does_directory_exist(R + '/Tmp'): EAL.delete_directory(R + '/Tmp')
    P('clean', EAL.does_directory_exist(R + '/Tmp'))
else:
    b = S.spawn_actor_from_class(X.StaticMeshActor, X.Vector(MID.x - 500, 0, MID.z), X.Rotator(0, 0, 0)); b.set_actor_label('THUMB_back'); b.static_mesh_component.set_static_mesh(X.load_asset('/Engine/BasicShapes/Cube')); b.set_actor_scale3d(X.Vector(.1, 40, 40))
    b.static_mesh_component.set_material(0, mat('M_TmpBack', (.16, .13, .22)) if MODE == 'color' else mat('M_TmpBlack', (0, 0, 0))); b.static_mesh_component.set_editor_property('cast_shadow', False); out = []
    for k in range(24):
        i = HALF * 24 + k
        if i >= len(names): break
        n = names[i].replace(' ', ''); p = f'{R}/Props/Monsters/Variants/PB_Mon_{n}_{LOOK}' if LOOK != 'Normal' else f'{R}/Props/Monsters/PB_Mon_{n}'
        a = S.spawn_actor_from_object(X.load_asset(p), MID, X.Rotator(0, 0, 0))
        if not a: out.append(('missing', n)); continue
        a.set_actor_label('THUMB_' + n); a.set_actor_rotation(X.Rotator(0, 0, yaws[i] + TURNS.get(n, TURN)), False); c, e = a.get_actor_bounds(False); s = CELL * .43 / max(e.y, e.z); a.set_actor_scale3d(X.Vector(s, s, s)); c, e = a.get_actor_bounds(False)
        to = X.Vector(MID.x, (3.5 - k % 8) * CELL, MID.z + (1 - k // 8) * CELL * 1.05); a.set_actor_location(a.get_actor_location() + (to - c), False, False)
        if MODE == 'mask':
            for m in a.get_components_by_class(X.MeshComponent): [m.set_material(q, mat(WHITE, (1, 1, 1))) for q in range(m.get_num_materials())]
            if any(m.get_material(q) != mat(WHITE, (1, 1, 1)) for m in a.get_components_by_class(X.MeshComponent) for q in range(m.get_num_materials())): out.append(('not white', n))
    P(LOOK, MODE, HALF, 'problems', out)
