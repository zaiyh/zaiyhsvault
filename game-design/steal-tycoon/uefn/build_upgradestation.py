# Weapon upgrade station INSIDE every lab (zaiyh 2026-12-19: "the weapon upgrader inside the building, not outside").
# Front-RIGHT corner inside (front-left holds the Rebirth plinth); console faces the centre aisle: gold-glow plinth + console with a big gold up-arrow; moves the lab's upgrade
# button (ML2_Upg{L}) onto the console and its sign (ML2_UpgSign{L}) above it. Hides the old hub tier buttons.
# Rebuildable: deletes ML2_UpgSt* first. Run with MCP execute_python: exec(open(<this file>).read()); OUT
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map/'
EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); ML = X.MaterialEditingLibrary
TRIM, SHELL = X.load_asset(R + 'MI_Lab_Trim'), X.load_asset(R + 'MI_Lab_Shell')
gold = X.load_asset(R + 'MI_Upg_Gold') or at.create_asset('MI_Upg_Gold', R[:-1], X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
ML.set_material_instance_parent(gold, X.load_asset(R + 'M_LabSurface'))
ML.set_material_instance_vector_parameter_value(gold, 'Color', X.LinearColor(1.0, 0.55, 0.0, 1))
ML.set_material_instance_scalar_parameter_value(gold, 'Emit', 0.5)
EAL.save_loaded_asset(gold)
CUBE, CYL = X.load_asset('/Engine/BasicShapes/Cube'), X.load_asset('/Engine/BasicShapes/Cylinder')
OUT = []
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_UpgSt'): S.destroy_actor(a)
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
n = [0]
def part(mesh, x, y, z0, sx, sy, sz, mat, yaw=0.0, roll=0.0):   # z0 = bottom; sizes in cm (BasicShapes are 100 cm)
    a = S.spawn_actor_from_object(mesh, X.Vector(x, y, z0 + sz / 2), X.Rotator(roll=roll, pitch=0, yaw=yaw))
    a.set_actor_scale3d(X.Vector(sx / 100, sy / 100, sz / 100))
    a.static_mesh_component.set_material(0, mat)
    a.set_actor_label(f'ML2_UpgSt{n[0]}'); a.set_folder_path('ML2_UpgradeStation'); n[0] += 1

F = 1152.0
for L in range(8):
    pod = A.get(f'MLM_L{L}_Pod')
    if not pod: continue
    o, e = pod.get_actor_bounds(False)
    side = -1 if o.y < 0 else 1                       # +1: lab interior is +Y of its door
    front = o.y - side * e.y                           # outer face of the front (door) wall
    cx = pod.get_actor_location().x
    x, y = cx + 820, front + side * 265                # front-right corner inside, clear of the Rebirth plinth + shelf 1
    f = -1                                             # console faces -X, toward the aisle
    # plinth: dark disc, gold glow ring, white top
    part(CYL, x, y, F, 260, 260, 16, TRIM)
    part(CYL, x, y, F + 16, 230, 230, 8, gold)
    part(CYL, x, y, F + 24, 200, 200, 6, SHELL)
    # console facing the lab's centre aisle (+X): body, gold frame, dark screen, big gold up-arrow
    part(CUBE, x - 40 * f, y, F + 30, 60, 150, 170, TRIM)
    part(CUBE, x - 6 * f, y, F + 60, 10, 130, 140, gold)
    part(CUBE, x + 0 * f, y, F + 66, 8, 118, 128, SHELL)
    part(CUBE, x + 6 * f, y, F + 80, 6, 24, 60, gold)               # arrow shaft
    for d in (-1, 1):                                                # arrow head: two bars at 45 degrees
        part(CUBE, x + 6 * f, y + d * 20, F + 140, 6, 16, 62, gold, roll=-d * 45)
    # move the button onto the console front and the sign above it
    if f'ML2_Upg{L}' in A:
        A[f'ML2_Upg{L}'].set_actor_location(X.Vector(x + 40 * f, y, F), False, False)
        A[f'ML2_Upg{L}'].set_actor_rotation(X.Rotator(0, 0, 0), False)
    if f'ML2_UpgSign{L}' in A:
        # low over the console, facing the aisle: edge-on to the front windows, so it can't be read from outside
        A[f'ML2_UpgSign{L}'].set_actor_location(X.Vector(x - 30 * f, y + side * 100, F + 240), False, False)
        A[f'ML2_UpgSign{L}'].set_actor_scale3d(X.Vector(0.75, 0.75, 0.75))   # the board must not poke through the front wall
        A[f'ML2_UpgSign{L}'].set_actor_rotation(X.Rotator(roll=0, pitch=0, yaw=90), False)   # faces the aisle (yaw 0 faces the front wall)
    OUT.append((L, round(x), round(y)))
# the old hub tier buttons are replaced by the in-lab stations: park them with the other hidden devices
for i, k in enumerate(('ML2_BuyTier2', 'ML2_BuyTier3', 'ML2_BuyTier4')):
    if k in A:
        A[k].set_actor_location(X.Vector(-3600, 1400 + i * 150, 352), False, False)
        A[k].set_actor_hidden_in_game(True)
OUT.append(('parts', n[0]))
