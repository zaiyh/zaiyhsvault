# Playtest 2 (zaiyh 2026-12-20), all 8 labs:
#  - weapon upgrade stand removed (UpgradeButtons emptied first, then ML2_Upg*/ML2_UpgSt* deleted)
#  - plinths spread: rows 380/720/1060/1400 cm in from the door (was 400/700/1000/1300), columns +-780 (was +-650)
#  - lock pad moved to the entrance (480 cm beside the door line, 190 in) with a LOCK billboard above it
#  - REBIRTH/COLLECTION/SETTINGS letters lowered and shrunk (they poked through the upper floor)
#  - every lab moved 1000 cm back toward the outer wall; door walkway extended with 5 more lane tiles
# Run once (not idempotent: a 2nd run moves the labs again). exec(open(<this>).read()); `await main()` last.
import json
X = unreal
BILL = '/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard'
BACK = 1000.0
OPTS = {'Font': 'Burbank', 'Show Border': 'OFF', 'Display Mode': 'TWO SIDED', 'Text Justification': 'CENTER',
        'View Distance': 'INIFINITE', 'Outline': 'THICK', 'Shadow': 'LOWERRIGHT', 'Text Size': '24',
        'Resolution Multiplier': '3.0', 'Text Color': '(R=1.0,G=0.78,B=0.1,A=1.0)'}

def J(r):
    return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r

async def main(first=0):
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    W = X.EditorLevelLibrary.get_editor_world()
    All = S.get_all_level_actors()
    A = {a.get_actor_label(): a for a in All}
    dev = [a for a in All if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': g['Script']['refPath']},
                    values=json.dumps({'UpgradeButtons': []}), bOverrideUnchangedValues=True)
    gone = 0
    for n, a in list(A.items()):
        if n.startswith('ML2_Upg'):
            S.destroy_actor(a); gone += 1
    All = S.get_all_level_actors()
    A = {a.get_actor_label(): a for a in All}
    def mv(n, x=None, y=None, z=None):
        a = A.get(n)
        if not a: return False
        l = a.get_actor_location()
        a.set_actor_location(X.Vector(l.x if x is None else x, l.y if y is None else y, l.z if z is None else z), False, False)
        return True
    report = []
    for L in range(first, 8):
        d = A[f'ML2_L{L}_Door']; c = d.get_actor_location(); cx, dy = c.x, c.y; s = 1.0 if dy > 0 else -1.0
        box = [a for a in All if 'Border' not in a.get_actor_label() and 'Lane' not in a.get_actor_label()
               and abs(a.get_actor_location().x - cx) <= 1100 and 1150 <= s * a.get_actor_location().y <= 3100]
        for k in range(8):
            r, pl = k // 2, A.get(f'MLM_L{L}_Plinth{k}')
            if not pl: continue
            ox = pl.get_actor_location().x; side = 1.0 if ox > cx else -1.0
            nx, ny = cx + side * 780.0, dy + s * (380.0 + 340.0 * r)
            col = A.get(f'MLM_L{L}_Collect{k}')
            if col: mv(f'MLM_L{L}_Collect{k}', x=nx + (col.get_actor_location().x - ox), y=ny)
            for n in (f'MLM_L{L}_Plinth{k}', f'ML2_L{L}_Shelf{k}', f'ML2_L{L}_Jar{k}', f'ML2_TagS{L * 8 + k}'):
                mv(n, x=nx, y=ny)
        lp = A.get(f'ML2_L{L}_LockPad'); lx = cx - 480.0
        if lp: lx = cx + (480.0 if lp.get_actor_location().x > cx else -480.0)
        ly = dy + s * 190.0
        for n in (f'ML2_L{L}_LockPad', f'MLM_L{L}_LockPad'): mv(n, x=lx, y=ly)
        for st in ('Rebirth', 'Collect', 'Settings'):
            t = A.get(f'ML2_Stand{st}{L}Text')
            if t:
                t.set_actor_scale3d(X.Vector(1.0, 1.0, 1.0)); mv(f'ML2_Stand{st}{L}Text', z=1220.0)
        for a in box:
            l = a.get_actor_location(); a.set_actor_location(X.Vector(l.x, l.y + s * BACK, l.z), False, False)
        lane = A.get(f'MLM_L{L}_Lane4'); added = 0
        if lane:
            for i in range(5):
                dup = S.duplicate_actor(lane, W, X.Vector(0.0, s * 200.0 * (i + 1), 0.0))
                if dup: dup.set_actor_label(f'MLM_L{L}_Lane{5 + i}'); added += 1
        res = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=BILL, name=f'ML2_L{L}_LockLabel',
                                xform={'translation': {'x': lx, 'y': ly + s * BACK, 'z': 1241.0}, 'rotation': {'pitch': 0, 'yaw': 90, 'roll': 0},
                                       'scale3D': {'x': 1.0, 'y': 1.0, 'z': 1.0}}))
        ref = res['refPath']
        ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
        meta = {o['displayName']: (o['name'], {v['label']: v['value'] for v in (o['allowedValues'] or [])}) for o in ol}
        for k, v in list(OPTS.items()) + [('Text', 'LOCK')]:
            if k in meta:
                nm, vals = meta[k]
                await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=nm, value=vals.get(v, v))
        report.append((L, len(box), added))
    return gone, report
