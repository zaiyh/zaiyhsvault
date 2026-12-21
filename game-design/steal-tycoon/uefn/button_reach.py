# zaiyh playtest 4 (3:18 "I can't open the shop", 1:22 wheel): these buttons were Fortnite's default plate, edge-on to the
# player, interact radius 0. Buttons with a model (store, luck, wheel) get the settings of the ones that work (hidden, 1.5 m).
# Trap + keypad have no model, so the plate stays visible and turns to face the player. Nothing moves. Safe to re-run.
import json, re
X = unreal
S = X.get_editor_subsystem(X.EditorActorSubsystem)
A = {}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: continue
LIST = 'CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions'
SET = 'CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption'
for l in sorted(A):
    model = l in ('ML2_Shop0', 'ML2_Luck0', 'ML2_Spin0')
    trap = re.fullmatch(r'ML2_L\d_TrapBtn', l)
    if not (model or trap or re.fullmatch(r'ML2_Code(Dial\d|Enter)', l)): continue
    a = A[l]; ref = {'refPath': a.get_path_name()}
    a.modify()
    for c in a.get_components_by_class(X.SceneComponent): c.modify()
    want = {'InteractionRadius': '1.500000'} if (model or trap) else {}
    if model:
        r = await call_tool(LIST, devicePath=ref)
        o = [o for o in (json.loads(r) if isinstance(r, str) else r) if o['name'] == 'VisibleDuringGame'][0]
        want['VisibleDuringGame'] = [v['value'] for v in o['allowedValues'] if v['label'] == 'NO'][0]
    else:
        a.set_actor_rotation(X.Rotator(roll=0, pitch=0, yaw=90 if (a.get_actor_location().y < 0) != bool(trap) else -90), False)
    for n, v in want.items(): await call_tool(SET, devicePath=ref, optionName=n, value=v)
    r = await call_tool(LIST, devicePath=ref)
    r = {o['name']: o.get('currentLabel') or o.get('currentValue') for o in (json.loads(r) if isinstance(r, str) else r)}
    p = a.get_actor_location()
    P(l, r['VisibleDuringGame'], r['InteractionRadius'], 'yaw', int(a.get_actor_rotation().yaw), int(p.x), int(p.y), int(p.z))
