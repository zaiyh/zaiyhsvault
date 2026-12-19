# Places the Monster Lab map from our own imported meshes (StealTycoon/Map). Run inside UEFN via mcp.py py.
# Idempotent: destroys every actor labelled MLM_* first, so re-running never duplicates.
# Coordinates in cm. Ground top z = G. Belt runs +X along y = 0. Labs: 4 per side, doors facing the belt.
# Lab-local coords (bx, by) are Blender metres x100: bx across (right = +), by depth from the front face into the lab.
X = unreal
G = 1152.0
F = 1100.0                                  # |y| of every lab's front face
LAB_X = [1000.0, 3200.0, 5400.0, 7600.0]       # 2200 pitch: ~6.6 m of grass between 1536-wide pods
F1, F2 = 30.0, 430.0                        # lab floor-1 / floor-2 top above ground
M = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map/'
CUBE = '/Engine/BasicShapes/Cube'           # 100 cm cube, pivot at centre (validation-safe)
SLOTS_B = [(-400, 400), (400, 400), (-400, 670), (400, 670), (-400, 940), (400, 940), (-400, 1210), (400, 1210)]  # plinths (bx, by)
S = X.get_editor_subsystem(X.EditorActorSubsystem)
_c = {}
def load(p):
    if p not in _c: _c[p] = X.load_asset(p if p.startswith('/') else M + p)
    return _c[p]
n_placed = [0]
def put(label, mesh, x, y, z, yaw=0.0, scale=(1, 1, 1), folder='MonsterLab/Map', mats=None):
    a = S.spawn_actor_from_object(load(mesh), X.Vector(x, y, z), X.Rotator(0, 0, yaw))
    a.set_actor_label(label); a.set_actor_scale3d(X.Vector(*scale)); a.set_folder_path(folder)
    if mats:
        for idx, mpath in mats.items(): a.static_mesh_component.set_material(idx, load(mpath))
    n_placed[0] += 1; return a
def slot_index(mesh, name):
    return [str(s.material_slot_name) for s in load(mesh).static_materials].index(name)

def clear():
    n = 0
    for a in S.get_all_level_actors():
        lb = a.get_actor_label()
        if lb.startswith('MLM_') or lb.startswith('ML_'): S.destroy_actor(a); n += 1   # ML_ = obsolete stage-1 grey-box devices
    return n

def lab(i, side, cx):
    """side -1: lab at y<0, yaw 0 (door faces +Y). side +1: lab at y>0, yaw 180."""
    yaw = 0.0 if side < 0 else 180.0
    oy = side * F
    def W(bx, by):                      # lab-local -> world (pod mesh body extends -Y at yaw 0)
        return (cx + bx, oy - by) if side < 0 else (cx - bx, oy + by)
    fold = f'MonsterLab/Map/Lab{i}'; n = f'MLM_L{i}_'
    acc, glw = M + f'MI_Lab_Accent_{i}', M + f'MI_Lab_Glow_{i}'
    put(n + 'Pod', 'SM_LabPod', cx, oy, G, yaw, folder=fold,
        mats={slot_index('SM_LabPod', 'Accent'): acc, slot_index('SM_LabPod', 'Glow'): glw})
    put(n + 'LaserFrame', 'SM_LaserFrame', cx, oy, G + F1 - 5, yaw, folder=fold, mats={slot_index('SM_LaserFrame', 'Glow'): glw})
    for k, (bx, by) in enumerate(SLOTS_B):
        x, y = W(bx, by); put(f'{n}Plinth{k}', 'SM_SpecimenPlinth', x, y, G + F1, yaw, folder=fold,
                              mats={slot_index('SM_SpecimenPlinth', 'Accent'): acc})
        px, py = W(bx * 0.45, by)       # collect pad toward the runner
        put(f'{n}Collect{k}', 'SM_CollectPad', px, py, G + F1, yaw + 90, folder=fold)
    x, y = W(0, 160); put(n + 'CollectZone', 'SM_CollectPad', x, y, G + F1, yaw, (3.6, 2.2, 1), folder=fold, mats={slot_index('SM_CollectPad', 'Accent'): acc})
    x, y = W(-560, 170); put(n + 'LockPad', 'SM_LockPad', x, y, G + F1, yaw, folder=fold)
    x, y = W(0, 1420); put(n + 'RebirthPlinth', 'SM_SpecimenPlinth', x, y, G + F1, yaw, (1.2, 1.2, 1.6), folder=fold, mats={slot_index('SM_SpecimenPlinth', 'Accent'): acc})
    # lane from the belt edge to the door: 300 wide, glowing edge strips
    y_belt, y_door = side * 403, oy
    ly = (y_belt + y_door) / 2; L = abs(y_door - y_belt)
    put(n + 'Lane', CUBE, cx, ly, G + 1.5, 0, (3.0, L / 100, 0.03), folder=fold, mats={0: acc})
    for ex in (-160, 160):
        put(f'{n}LaneEdge{ex}', CUBE, cx + ex, ly, G + 2.5, 0, (0.2, L / 100, 0.05), folder=fold, mats={0: glw})

def run():
    removed = clear()
    for i, (side, cx) in enumerate([(-1, x) for x in LAB_X] + [(1, x) for x in LAB_X]):
        lab(i, side, cx)
    # belt: 7 conveyor segments from x=-512 (just past the Machine's chute) to x=6656
    for k in range(9):
        put(f'MLm_Belt{k}'.replace('MLm','MLM'), 'SM_ConveyorSeg', -512 + 1024 * k, 0, G, 0, folder='MonsterLab/Map/Belt')
    put('MLM_BeltEndCap', CUBE, -512 + 1024 * 9 + 60, 0, G + 120, 0, (1.2, 8.2, 2.4), folder='MonsterLab/Map/Belt', mats={0: M + 'MI_Lab_Trim'})
    # The Machine: chute mouth (+635) lands on the belt start
    put('MLM_TheMachine', 'SM_TheMachine', -512 - 640 * 1.5, 0, G, 0, (1.5, 1.5, 1.5), folder='MonsterLab/Map/Hub')
    return f'removed {removed} placed {n_placed[0]}'

P(run())
X.EditorLoadingAndSavingUtils.save_current_level()
