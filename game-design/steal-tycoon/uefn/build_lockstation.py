# STB-style lock station at the back wall of every lab (zaiyh 2026-12-19: "no door lock" - the old pad was a faint
# disc nobody saw). Raised red glowing step plate + back-wall panel with a big glowing padlock and the hint billboard
# on it. Moves the existing lock trigger (ML2_L{L}_LockPad mutator zone) + MLM_L{L}_LockPad onto the plate.
# Rebuildable: deletes ML2_LockSt* first. Run with MCP execute_python: exec(open(<this file>).read()); OUT
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map/'
EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); ML = X.MaterialEditingLibrary
TRIM, SHELL = X.load_asset(R + 'MI_Lab_Trim'), X.load_asset(R + 'MI_Lab_Shell')
red = X.load_asset(R + 'MI_Lock_Red') or at.create_asset('MI_Lock_Red', R[:-1], X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
ML.set_material_instance_parent(red, X.load_asset(R + 'M_LabSurface'))
ML.set_material_instance_vector_parameter_value(red, 'Color', X.LinearColor(1.0, 0.0, 0.0, 1))   # tuned by eye 2026-12-19
ML.set_material_instance_scalar_parameter_value(red, 'Emit', 0.35)
EAL.save_loaded_asset(red)
CUBE, CYL = X.load_asset('/Engine/BasicShapes/Cube'), X.load_asset('/Engine/BasicShapes/Cylinder')
OUT = []
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_LockSt'): S.destroy_actor(a)
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
n = [0]
def part(mesh, x, y, z0, sx, sy, sz, mat):   # z0 = bottom; sizes in cm (BasicShapes are 100 cm)
    a = S.spawn_actor_from_object(mesh, X.Vector(x, y, z0 + sz / 2))
    a.set_actor_scale3d(X.Vector(sx / 100, sy / 100, sz / 100))
    a.static_mesh_component.set_material(0, mat)
    a.set_actor_label(f'ML2_LockSt{n[0]}'); a.set_folder_path('ML2_LockStation'); n[0] += 1

F = 1152.0
for L in range(8):
    pod = A.get(f'MLM_L{L}_Pod')
    if not pod: continue
    o, e = pod.get_actor_bounds(False)
    side = -1 if o.y < 0 else 1                       # which way is the back wall
    back = o.y + side * e.y                            # outer face of the back wall
    x = pod.get_actor_location().x
    wy = back - side * 70                              # panel just in front of the back wall's inner face
    py = back - side * 300                             # step plate centre
    # step plate: dark ring, red glowing disc, white rim
    part(CYL, x, py, F, 300, 300, 18, TRIM)
    part(CYL, x, py, F + 18, 250, 250, 10, red)
    part(CYL, x, py, F + 28, 150, 150, 4, SHELL)
    part(CYL, x, py, F + 32, 120, 120, 4, red)
    # wall panel with red border
    part(CUBE, x, wy, F + 20, 330, 16, 400, red)
    part(CUBE, x, wy - side * 6, F + 35, 300, 16, 370, TRIM)
    # padlock: body + shackle (two posts and a top bar), glowing red, a dark keyhole
    pz = F + 120
    part(CUBE, x, wy - side * 16, pz, 120, 18, 100, red)
    part(CUBE, x, wy - side * 26, pz + 30, 18, 6, 40, TRIM)
    for dx in (-42, 42):
        part(CUBE, x + dx, wy - side * 16, pz + 100, 18, 16, 60, red)
    part(CUBE, x, wy - side * 16, pz + 160, 102, 16, 18, red)
    # move the trigger + old disc onto the plate, the hint billboard onto the panel above the padlock
    for lab in (f'ML2_L{L}_LockPad', f'MLM_L{L}_LockPad'):
        if lab in A:
            p = A[lab].get_actor_location(); A[lab].set_actor_location(X.Vector(x, py, p.z), False, False)
    if f'ML2_L{L}_LockHint' in A:
        h = A[f'ML2_L{L}_LockHint']
        h.set_actor_location(X.Vector(x, wy - side * 30, F + 340), False, False)
    OUT.append((L, round(back), round(py)))
OUT.append(('parts', n[0]))

# Press-E lock button at the foot of each panel, centred under the padlock (zaiyh 2026-12-19: "the door lock doesn't work at all"), wired to
# LockButtons. Same lock as the plate. Run after the part above: `await buttons()`.
async def buttons():
    import json
    J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
    for a in S.get_all_level_actors():
        if a.get_actor_label().startswith('ML2_LockBtn'): S.destroy_actor(a)
    refs = []
    for L in range(8):
        pod = [a for a in S.get_all_level_actors() if a.get_actor_label() == f'MLM_L{L}_Pod'][0]
        o, e = pod.get_actor_bounds(False)
        side = -1 if o.y < 0 else 1
        wy = o.y + side * e.y - side * 70
        x = pod.get_actor_location().x
        r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath='/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button',
                              name=f'ML2_LockBtn{L}', xform={'translation': {'x': x, 'y': wy - side * 45, 'z': F}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0},
                                                              'scale3D': {'x': 1, 'y': 1, 'z': 1}}))
        refs.append({'refPath': r['refPath']})
    dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': g['Script']['refPath']},
                    values=json.dumps({'LockButtons': refs}), bOverrideUnchangedValues=True)
    return len(refs)
