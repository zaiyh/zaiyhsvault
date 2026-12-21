# Traps + code keypad (2026-12-21). Run via MCP python (mcp.py py). Idempotent: deletes its own ML2_ actors first.
# - SM_Trap (blender/trap_mesh.py) + PB_Trap (copy of PB_Jar) -> TrapProp
# - ML2_TrapStun: copy of ML2_CarrySlow, speed 0.5 for 3 s + upward pop -> TrapStun
# - ML2_L#_TrapBtn: one per lab, inside beside the door -> TrapButtons
# - Code kiosk: the parked SM_Kiosk (ML2_StandShopHub) back in the hub at (5100, -1250), 4 dials + ENTER on its front,
#   ML2_CodeSign "CODES" above it -> CodeDials / CodeEnter
import json
X = unreal; EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools()
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S = X.get_editor_subsystem(X.EditorActorSubsystem)
def actors(): return {a.get_actor_label(): a for a in S.get_all_level_actors()}
A = actors()
for l in [k for k in A if k.startswith('ML2_') and ('_TrapBtn' in k or k.startswith('ML2_CodeDial') or k in ('ML2_CodeEnter', 'ML2_CodeSign', 'ML2_TrapStun'))]:
    S.destroy_actor(A[l])
A = actors()
# mesh + prop
t = X.AssetImportTask(); t.filename = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/SM_Trap.fbx'
t.destination_path = R + '/Props'; t.destination_name = 'SM_Trap'; t.automated = True; t.replace_existing = True; t.save = True
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.static_mesh_import_data.combine_meshes = True; ui.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
t.options = ui; at.import_asset_tasks([t])
sm = X.load_asset(R + '/Props/SM_Trap')
for i, m in enumerate(('MI_Lab_Slime', 'MI_Lab_Trim', 'MI_Lab_Hazard')): sm.set_material(i, X.load_asset(R + '/Map/' + m))
EAL.save_loaded_asset(sm)
p = R + '/Props/PB_Trap'
if EAL.does_asset_exist(p): EAL.delete_asset(p)
bp = EAL.duplicate_asset(R + '/Props/PB_Jar', p); X.BlueprintEditorLibrary.compile_blueprint(bp)
cdo = X.get_default_object(X.load_object(None, p + '.PB_Trap_C')); cdo.set_editor_property('static_mesh', sm)
X.BlueprintEditorLibrary.compile_blueprint(bp); EAL.save_loaded_asset(bp)

async def opts(ref, kv):
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
    meta = {o['displayName']: (o['name'], {v['label']: v['value'] for v in (o['allowedValues'] or [])}) for o in ol}
    bad = []
    for k, v in kv.items():
        n, vals = meta[k]
        rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=n, value=vals.get(v, v))
        if isinstance(rr, str) and 'rror' in rr: bad.append(f'{k}: {rr[:120]}')
    return bad
def dup(src, label, loc, yaw):
    d = S.duplicate_actor(src); d.set_actor_label(label)
    d.set_actor_location(loc, False, False); d.set_actor_rotation(X.Rotator(0, 0, yaw), False); return d
errs = []
stun = dup(A['ML2_CarrySlow'], 'ML2_TrapStun', X.Vector(-3600, 2600, -348), 0)
errs += await opts(stun.get_path_name(), {'Speed': '0.5', 'Infinite Duration': 'FALSE', 'Effect Duration': '3.0',
                                          'Apply Impulse': 'ON', 'Forward Impulse': '0.0', 'Upward Impulse': '900.0'})
# trap buttons: inside each lab, 330 cm to the side of the door, 120 cm in
btn_src = A['ML2_Spin0']
tb = []
for L in range(8):
    d = A[f'ML2_L{L}_Door'].get_actor_location(); sg = 1 if d.y > 0 else -1
    b = dup(btn_src, f'ML2_L{L}_TrapBtn', X.Vector(d.x - 330, d.y + sg * 120, d.z + 100), 0); tb.append({'refPath': b.get_path_name()})
# code kiosk
k = A['ML2_StandShopHub']; k.set_actor_location(X.Vector(5100, -1250, 1152), False, False); k.set_actor_rotation(X.Rotator(0, 0, 180), False)
o, e = k.get_actor_bounds(False); front = o.y + e.y + 25; top = o.z + e.z
dials = []
for i in range(4):
    b = dup(btn_src, f'ML2_CodeDial{i}', X.Vector(5100 - 105 + 70 * i, front, 1262), 0); dials.append({'refPath': b.get_path_name()})
ent = dup(btn_src, 'ML2_CodeEnter', X.Vector(5100 + 200, front, 1262), 0)
sign = dup(A['ML2_LuckSign'], 'ML2_CodeSign', X.Vector(5100, o.y + e.y - 20, top + 90), 0)
errs += await opts(sign.get_path_name(), {'Text': 'CODES'})
# wire
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
sp = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
for clear in ({'TrapButtons': [], 'CodeDials': []},):
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps(clear), bOverrideUnchangedValues=True)
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, bOverrideUnchangedValues=True,
                values=json.dumps({'TrapButtons': tb, 'CodeDials': dials, 'CodeEnter': {'refPath': ent.get_path_name()},
                                   'TrapStun': {'refPath': stun.get_path_name()}, 'TrapProp': {'refPath': p + '.PB_Trap_C'}}))
chk = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['TrapButtons', 'CodeDials', 'CodeEnter', 'TrapStun', 'TrapProp']))
P('errs', errs); P('wired', len(chk.get('TrapButtons', [])), len(chk.get('CodeDials', [])), str(chk.get('TrapProp'))[-40:], str(chk.get('CodeEnter'))[-30:])
P('kiosk', [round(o.x - e.x), round(o.x + e.x), round(o.y - e.y), round(o.y + e.y), round(top)])
