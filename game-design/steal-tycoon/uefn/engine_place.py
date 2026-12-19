# Places engine v2's devices on the Blender map (positions from map_place.py's layout). Idempotent: clears ML2_* first.
# Run from the scratchpad with the venv python (uses mc.py). Writes engine_refs.json for engine_wire.py. One summary line.
from mc import *
import json
G = 1152.0; F = 1412.0; T = 512.0
LAB_X = [1300.0, 4500.0, 7700.0, 10900.0]
SLOTS_B = [(-650, 400), (650, 400), (-650, 700), (650, 700), (-650, 1000), (650, 1000), (-650, 1300), (650, 1300)]
A = dict(btn='/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button',
         mut='/CRD_VolumetricRegion/SetupAssets/PID_Device_Mutator.PID_Device_Mutator',
         bar='/CRD_VolumetricRegion/SetupAssets/PID_Device_Barrier.PID_Device_Barrier',
         mod='/CreativeCoreDevices/SetupAssets/PID_Device_MovementModulator.PID_Device_MovementModulator',
         spawn='/CRD_PlayerSpawn/ItemDefinitions/PID_Device_PlayerSpawnPad.PID_Device_PlayerSpawnPad',
         bill='/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard',
         gran='/CreativeCoreDevices/SetupAssets/PID_Device_ItemGranter.PID_Device_ItemGranter',
         jar='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/PB_Jar',
         game='/501b7e32-197f-4918-85fb-e556f28c8ee5/_Verse.StealTycoon-monster_lab_game')
errs = []

def clear():
    code = "S=unreal.get_editor_subsystem(unreal.EditorActorSubsystem); n=0\n" \
           "for a in S.get_all_level_actors():\n" \
           "    if a.get_actor_label().startswith('ML2_'): S.destroy_actor(a); n+=1\nP(n)"
    open('_clr.py', 'w').write(code)
    import subprocess, sys, os
    return subprocess.run([sys.executable, 'mcp.py', 'py', '_clr.py'], capture_output=True, text=True,
                          env=dict(os.environ, PYTHONIOENCODING='utf-8')).stdout.strip()

def put(kind, name, x, y, z, yaw=0, s=(1, 1, 1)):
    r = place(A[kind], 'ML2_' + name, x, y, G + z, yaw, s)
    if isinstance(r, dict) and 'refPath' in r: return r['refPath']
    errs.append(f'{name}: {str(r)[:150]}'); return None

ALLOWED = {}
def snap(ref, k, v):
    key = (A_of.get(ref), k)
    if key not in ALLOWED:
        r = call('CreativeDeviceTools.CreativeDeviceSubsystem', 'GetClassicDeviceOptionValues', {'devicePath': {'refPath': ref}, 'optionName': k})
        ALLOWED[key] = [x['value'] for x in r] if isinstance(r, list) else []
    vals = ALLOWED[key]
    if not vals or str(v) in vals: return v
    try: return min(vals, key=lambda a: abs(float(a) - float(v)))
    except ValueError: return v
A_of = {}
def opt(ref, kind, **kv):
    if not ref: return
    A_of[ref] = kind
    for k, v in kv.items():
        k = k.replace('__', ' '); v = snap(ref, k, v)
        r = call('CreativeDeviceTools.CreativeDeviceSubsystem', 'SetClassicDeviceOption', {'devicePath': {'refPath': ref}, 'optionName': k, 'value': str(v)})
        if isinstance(r, str) and ('rror' in r or 'not ' in r.lower()): errs.append(f'{kind}.{k}={v}: {r[:120]}')

print('cleared', clear())
out = {k: [] for k in ('ShelfButtons', 'ShelfJars', 'Doors', 'LockPads', 'LockSigns', 'HomeZones', 'CollectPads', 'Spawners',
                       'BeltButtons', 'BeltJars', 'Granters', 'TierButtons')}
for L, (side, cx) in enumerate([(-1, x) for x in LAB_X] + [(1, x) for x in LAB_X]):
    oy = side * F
    def W(bx, by): return (cx + bx, oy - by) if side < 0 else (cx - bx, oy + by)
    n = f'L{L}_'
    for k, (bx, by) in enumerate(SLOTS_B):
        x, y = W(bx, by)
        b = put('btn', f'{n}Shelf{k}', x, y, 30); opt(b, 'btn', InteractTime=0.5, VisibleDuringGame='False', InteractionRadius=1.5)
        out['ShelfButtons'].append(b)
        out['ShelfJars'].append(put('jar', f'{n}Jar{k}', x, y, 92, 0, (0.5, 0.5, 0.7)))
    d = put('bar', n + 'Door', cx, oy, 0); opt(d, 'bar', BarrierWidth=1.0, BarrierDepth=0.05, BarrierHeight=1.0); out['Doors'].append(d)
    x, y = W(0, 1440); z = put('mut', n + 'LockPad', x, y, 30); opt(z, 'mut', ZoneWidth=0.5, ZoneDepth=0.5, ZoneHeight=0.5, bAllowWeaponFire='True'); out['LockPads'].append(z)
    x, y = W(0, 800); z = put('mut', n + 'Home', x, y, 0); opt(z, 'mut', ZoneWidth=4.0, ZoneDepth=3.0, ZoneHeight=2.0, bAllowWeaponFire='True'); out['HomeZones'].append(z)
    x, y = W(0, 160); z = put('mut', n + 'Collect', x, y, 30); opt(z, 'mut', ZoneWidth=1.0, ZoneDepth=0.5, ZoneHeight=0.5, bAllowWeaponFire='True'); out['CollectPads'].append(z)
    hb = put('bill', n + 'LockHint', cx, side * (F + 1540), 330, 90 if side < 0 else -90)
    opt(hb, 'bill', Text='STEP HERE TO LOCK YOUR DOOR', TextSize=24, ShowBorder='True')
    sp = put('spawn', n + 'Spawn', cx + 320, side * (F - 220), 0, -90 if side < 0 else 90); opt(sp, 'spawn', VisibleInGame='False'); out['Spawners'].append(sp)
    bb = put('bill', n + 'Sign', cx, side * (F - 60), 520, 90 if side < 0 else -90); opt(bb, 'bill', TextSize=48, ShowBorder='True'); out['LockSigns'].append(bb)
for k, y in enumerate((-1200, -400, 400, 1200)):                       # hub spawns, facing the belt
    sp = put('spawn', f'HubSpawn{k}', -3200, y, 0, 0); opt(sp, 'spawn', VisibleInGame='False'); out['Spawners'].append(sp)
for k in range(10):
    out['BeltButtons'].append(put('btn', f'BeltBtn{k}', -500 - 100 * k, 0, -2000))
    out['BeltJars'].append(put('jar', f'BeltJar{k}', -500 - 100 * k, 0, -1900, 0, (0.5, 0.5, 0.7)))
for b in out['BeltButtons']: opt(b, 'btn', InteractTime=0.0, VisibleDuringGame='False', InteractionRadius=2.0)
for t in range(4):
    g = put('gran', f'Granter{t + 1}', -3600, -2000 + 200 * t, -800); opt(g, 'gran', bEquipGrantedItem='True', bGrantOnGameStart='False'); out['Granters'].append(g)
for t in range(3):
    b = put('btn', f'BuyTier{t + 2}', -2700, 1300 + 350 * t, 0, 180); opt(b, 'btn', InteractTime=0.3); out['TierButtons'].append(b)
mod = put('mod', 'CarrySlow', -3600, 2400, -1500); opt(mod, 'mod', Speed=0.7, InfiniteDuration='True', VisibleDuringGame='NO', **{'Pad has Collision': 'False'})
game = put('game', 'MonsterLabGame', -512, 0, 20)
json.dump(dict(out, CarrySlow=mod, Game=game), open('engine_refs.json', 'w'), indent=0)
print('placed', sum(len(v) for v in out.values()) + 2, 'errors', len(errs)); print('\n'.join(errs[:15]))
