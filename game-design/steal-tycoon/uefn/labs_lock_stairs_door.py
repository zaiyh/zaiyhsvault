# zaiyh 2026-12-22, all 8 labs: step-on lock in the MIDDLE of the back wall (plus one upstairs, same lock), frames/kiosks and
# the Rebirth Shop stall gone (pictures float at the back wall with their prompts), a second laser door upstairs at the
# outside stairs. Show pieces behind the main Monster Lab machine removed. Idempotent. modify() first or it isn't saved.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem)
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
async def opts(a, want):
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': a.get_path_name()}))
    nm = {o['displayName']: o['name'] for o in ol}
    for k, v in want.items():
        await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': a.get_path_name()}, optionName=nm[k], value=str(v))
for l in [k for k in A if k.startswith('ML2_Prop_')]: S.destroy_actor(A.pop(l))
gone = 0
for L in range(8):
    pod = A[f'MLM_L{L}_Pod'].get_actor_location(); m = 1 if L < 4 else -1; base = 0.0 if L < 4 else 180.0
    def at(lx, deep, z): return X.Vector(pod.x + m * lx, pod.y - m * deep, z)
    def put(a, lx, deep, z, yaw=None, roll=0.0, sc=None):
        a.modify(); [c.modify() for c in a.get_components_by_class(X.SceneComponent)]
        a.set_actor_location(at(lx, deep, z), False, False)
        if yaw is not None: a.set_actor_rotation(X.Rotator(roll=roll, pitch=0.0, yaw=base + yaw), False)
        if sc: a.set_actor_scale3d(X.Vector(*sc))
        return a
    def copy(src, label):
        if label in A: S.destroy_actor(A.pop(label))
        d = S.duplicate_actor(A[src]); d.set_actor_label(label); A[label] = d; return d
    for l in (f'ML2_StandRebirth{L}', f'ML2_StandCollect{L}', f'ML2_StandSettings{L}', f'ML2_L{L}_RebirthShop'):
        if l in A: S.destroy_actor(A.pop(l)); gone += 1
    copy('ML2_ScreenShopHub', f'ML2_ScreenShop{L}')
    for kind, lx, btn, txt in (('Shop', -520, f'ML2_L{L}_RebirthShopBtn', f'ML2_L{L}_RebirthShopText'), ('Rebirth', -270, f'ML2_StandRebirth{L}Btn', f'ML2_StandRebirth{L}Text'),
                               ('Collect', 270, f'ML2_StandCollect{L}Btn', f'ML2_StandCollect{L}Text'), ('Settings', 520, f'ML2_StandSettings{L}Btn', f'ML2_StandSettings{L}Text')):
        put(A[f'ML2_Screen{kind}{L}'], lx, 1520, 1330, 0.0, 90.0, (1.5, 0.96, 1.0))
        put(A[btn], lx, 1440, 1290, 180.0)
        put(A[txt], lx, 1510, 1392)
        A[txt].set_actor_rotation(A[f'ML2_StandCollect{L}Text'].get_actor_rotation(), False)
    yaw = A[f'ML2_StandCollect{L}Text'].get_actor_rotation()
    for up, dz, deep in (('', 0, 1400), ('Up', 400, 1300)):
        for l, src in ((f'ML2_L{L}_LockPad', None), (f'MLM_L{L}_LockPad', None), (f'ML2_L{L}_LockLabel', None)):
            if up: copy(l, l + up)
        put(A[f'ML2_L{L}_LockPad{up}'], 0, deep, 1182 + dz); put(A[f'MLM_L{L}_LockPad{up}'], 0, deep, 1182 + dz)
        put(A[f'ML2_L{L}_LockLabel{up}'], 0, 1510, 1290 + dz); A[f'ML2_L{L}_LockLabel{up}'].set_actor_rotation(yaw, False)
        await opts(A[f'ML2_L{L}_LockPad{up}'], {'Zone Width': 0.32, 'Zone Depth': 0.32})
    put(copy(f'ML2_L{L}_Door', f'ML2_L{L}_Door2'), 1004, 960, 1582, 90.0)
    await opts(A[f'ML2_L{L}_Door2'], {'Barrier Width': 0.5, 'Barrier Height': 1.0})
    put(copy(f'MLM_L{L}_LaserFrame', f'MLM_L{L}_LaserFrame2'), 1004, 960, 1582, 90.0, 0.0, (0.56, 0.8, 0.79))
P('stands and stalls removed', gone, 'props left', [k for k in A if k.startswith('ML2_Prop_')])
