# Monster Lab map geometry, run inside UEFN (mcp.py py). Idempotent: deletes every actor labelled MLM_* first.
# All pieces are Military Base kit (512 grid, walls centred on their line, z=0 at bottom) placed by measured pivots.
# Lab-local coords: lx across (-768..768), ly depth from the front face (0..1536, away from the carpet).
# Usage: set ONLY_LAB = None to build all 8 labs, or an index to build one for review.
X = unreal
G = 1152.0          # ground z (grid top)
FT = 24.0           # floor slab thickness on top of ground (Floor_01 spans -12..12, placed at G+12)
ST = 384.0          # storey height
F = 1100.0          # |y| of every lab's front face
LAB_X = [900.0, 2500.0, 4100.0, 5700.0]
MB = '/Game/Environments/Sets/MilitaryBase/Exports/'
ONLY_LAB = globals().get('ONLY_LAB', None)

S = X.get_editor_subsystem(X.EditorActorSubsystem)
_mesh = {}
def mesh(n):
    if n not in _mesh: _mesh[n] = X.load_asset(n if n.startswith('/') else MB + n)
    return _mesh[n]

def clear(prefix='MLM_'):
    n = 0
    for a in S.get_all_level_actors():
        if a.get_actor_label().startswith(prefix): S.destroy_actor(a); n += 1
    return n

count = [0]
def put(name, m, x, y, z, yaw=0.0, scale=(1, 1, 1), folder='MonsterLab/Map', mat=None):
    a = S.spawn_actor_from_object(mesh(m), X.Vector(x, y, z), X.Rotator(0, 0, yaw))  # Rotator(roll, pitch, yaw)
    a.set_actor_label(name); a.set_actor_scale3d(X.Vector(*scale)); a.set_folder_path(folder)
    if mat: a.static_mesh_component.set_material(0, X.load_asset(mat))
    count[0] += 1
    return a

def lab(i, side, cx):
    """side=+1 labs sit at y>0 facing -y (carpet); side=-1 mirrored."""
    n = f'MLM_L{i}_'; fold = f'MonsterLab/Map/Lab{i}'
    yaw0 = 0.0 if side > 0 else 180.0                       # floor tile +Y runs into the lab
    W = lambda lx, ly: (cx + lx * side, side * (F + ly))    # mirror x too so left/right stay consistent from the door
    z1 = G + FT; z2 = z1 + ST; zr = z2 + ST
    for storey, zf in ((1, G + 12), (2, G + 12 + ST), (3, G + 12 + 2 * ST)):   # ground floor, floor 2, roof slab
        for tx in (-512, 0, 512):
            for ty in (0, 512, 1024):
                if storey == 2 and tx == 512 and ty == 1024: continue      # stair hole, back-right
                x, y = W(tx, ty); put(f'{n}Floor{storey}_{tx}_{ty}', 'S_MilitaryBase_Floor_01', x, y, zf, yaw0, folder=fold)
    for k, zb in enumerate((z1, z2)):
        # front: window | big archway (the door) | window. Upper storey: window | solid | window.
        for tx, m in ((-512, 'S_MilitaryBase_Windows'), (0, 'S_MilitaryBase_ArchwayLarge' if k == 0 else 'S_MilitaryBase_WindowC'), (512, 'S_MilitaryBase_Windows')):
            x, y = W(tx, 0); put(f'{n}Front{k}_{tx}', m, x, y, zb, yaw0, folder=fold)
        for tx in (-512, 0, 512):
            x, y = W(tx, 1536); put(f'{n}Back{k}_{tx}', 'S_MilitaryBase_Solid' if tx else 'S_MilitaryBase_WindowC', x, y, zb, yaw0, folder=fold)
        for lx in (-768, 768):
            for ty in (256, 768, 1280):
                x, y = W(lx, ty); put(f'{n}Side{k}_{lx}_{ty}', 'S_MilitaryBase_Windows' if ty == 768 else 'S_MilitaryBase_Solid', x, y, zb, yaw0 + 90, folder=fold)
    # roof parapet
    for tx in (-512, 0, 512):
        for ty, yw in ((0, 0), (1536, 0)):
            x, y = W(tx, ty); put(f'{n}Parapet_{tx}_{ty}', 'S_MilitaryBase_QuarterWall', x, y, zr + FT, yaw0 + yw, folder=fold)
    for lx in (-768, 768):
        for ty in (256, 768, 1280):
            x, y = W(lx, ty); put(f'{n}ParapetS_{lx}_{ty}', 'S_MilitaryBase_QuarterWall', x, y, zr + FT, yaw0 + 90, folder=fold)
    # stairs up to floor 2 (back-right strip, rising toward the back wall). StairF spans x -256..0, y 0..512.
    x, y = W(768, 1024); put(f'{n}Stairs', 'S_MilitaryBase_StairF', x, y, z1 - 12, yaw0 if side > 0 else 180.0, folder=fold)

def run():
    removed = clear()
    labs = [(i, s, LAB_X[i % 4]) for i, s in enumerate([1] * 4 + [-1] * 4)]
    for i, s, cx in labs:
        if ONLY_LAB is None or ONLY_LAB == i: lab(i, s, cx)
    return f'removed {removed} placed {count[0]}'

P(run())
