# Places the stage-1 grey-box island: 8 labs (4 each side of a belt along +X), the game device, pools. Prints one summary.
from mc import *
import json
G=1152.0; T=512.0  # ground z, cm per device tile (verify in capture)
A=dict(btn='/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button',
 mut='/CRD_VolumetricRegion/SetupAssets/PID_Device_Mutator.PID_Device_Mutator',
 bar='/CRD_VolumetricRegion/SetupAssets/PID_Device_Barrier.PID_Device_Barrier',
 mod='/CreativeCoreDevices/SetupAssets/PID_Device_MovementModulator.PID_Device_MovementModulator',
 spawn='/CRD_PlayerSpawn/ItemDefinitions/PID_Device_PlayerSpawnPad.PID_Device_PlayerSpawnPad',
 jar='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/PB_Jar',
 game='/501b7e32-197f-4918-85fb-e556f28c8ee5/_Verse.StealTycoon-monster_lab_game')
errs=[]
def P_(kind,name,x,y,z=0,yaw=0,s=(1,1,1)):
    r=place(A[kind],name,x,y,G+z,yaw,s)
    if isinstance(r,dict) and 'refPath' in r: return r['refPath']
    errs.append(f'{name}: {str(r)[:150]}'); return None
ALLOWED={}
def snap(ref,k,v):
    key=(ref.split('.')[-1].split('_UAID')[0],k)
    if key not in ALLOWED:
        r=call('CreativeDeviceTools.CreativeDeviceSubsystem','GetClassicDeviceOptionValues',{'devicePath':{'refPath':ref},'optionName':k})
        ALLOWED[key]=[x['value'] for x in r] if isinstance(r,list) else []
    vals=ALLOWED[key]
    if not vals or str(v) in vals: return v
    try: return min(vals,key=lambda a:abs(float(a)-float(v)))
    except ValueError: return v
def opt(ref,**kv):
    for k,v in kv.items():
        k=k.replace('__',' '); v=snap(ref,k,v)
        r=call('CreativeDeviceTools.CreativeDeviceSubsystem','SetClassicDeviceOption',{'devicePath':{'refPath':ref},'optionName':k,'value':str(v)})
        if isinstance(r,str) and ('rror' in r or 'not' in r.lower()) : errs.append(f'{k}={v}: {r[:150]}')
def wall(name,x,y,w,d,h=1.0):  # always-on barrier used as a wall
    r=P_('bar',name,x,y); opt(r,BarrierWidth=w/T,BarrierDepth=d/T,BarrierHeight=h); return r
out=dict(ShelfButtons=[],ShelfJars=[],Doors=[],LockButtons=[],HomeZones=[],CollectPads=[],Spawners=[],BeltButtons=[],BeltJars=[])
W,D=1536.0,1024.0  # lab inner width (x) and depth (y)
for side in (1,-1):
    for i in range(4):
        L=len(out['Doors']); cx=900+1800*i; y0=side*400; y1=side*(400+D); cy=(y0+y1)/2; yaw=0 if side>0 else 180
        n=f'ML_L{L}_'
        wall(n+'WallBack',cx,y1,W,25); wall(n+'WallL',cx-W/2,cy,40,D); wall(n+'WallR',cx+W/2,cy,40,D)
        door=P_('bar',n+'Door',cx,y0); opt(door,BarrierWidth=W/T,BarrierDepth=25/T,BarrierHeight=1.0); out['Doors'].append(door)
        for s in range(6):
            x=cx-600+240*s; y=y1-side*120
            b=P_('btn',n+f'Shelf{s}',x,y,0,yaw+180); opt(b,InteractTime=1.0); out['ShelfButtons'].append(b)
            out['ShelfJars'].append(P_('jar',n+f'Jar{s}',x,y,110,0,(0.5,0.5,0.7)))
        lk=P_('btn',n+'Lock',cx-W/2+80,y0+side*80,0,yaw); out['LockButtons'].append(lk)
        hz=P_('mut',n+'Home',cx,cy); opt(hz,ZoneWidth=W/T,ZoneDepth=D/T,ZoneHeight=1.0,bAllowWeaponFire='True'); out['HomeZones'].append(hz)
        cp=P_('mut',n+'Collect',cx+W/2-150,y0+side*200); opt(cp,ZoneWidth=200/T,ZoneDepth=200/T,ZoneHeight=0.5,ZoneVisibleDuringGame='True',bAllowWeaponFire='True'); out['CollectPads'].append(cp)
        out['Spawners'].append(P_('spawn',n+'Spawn',cx,cy,0,-yaw+90 if side>0 else 90))
for k in range(10):
    out['BeltButtons'].append(P_('btn',f'ML_BeltBtn{k}',-500-100*k,0,-2000)); out['BeltJars'].append(P_('jar',f'ML_BeltJar{k}',-500-100*k,0,-1900,0,(0.5,0.5,0.7)))
for b in out['BeltButtons']: opt(b,InteractTime=0.0)
mod=P_('mod','ML_CarrySlow',-300,600,-1500); opt(mod,Speed=0.7,InfiniteDuration='True',VisibleDuringGame='Hidden',**{'Pad has Collision':'False'})
wall('ML_Machine',-300,0,512,512,1.0)
game=P_('game','ML_MonsterLabGame',0,0,0)
json.dump(dict(out,CarrySlow=mod,Game=game),open('layout_refs.json','w'),indent=0)
print('placed', sum(len(v) for v in out.values())+3, 'errors', len(errs)); print('\n'.join(errs[:12]))
