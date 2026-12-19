# Wires engine_refs.json into the game device's @editables and prints the resulting array lengths.
from mc import *; import json
R=json.load(open('engine_refs.json'))
S=call('EditorToolset.ObjectToolset','GetProperties',{'instance':{'refPath':R['Game']},'properties':['Script']})
S=(json.loads(S) if isinstance(S,str) else S)['Script']['refPath']
keys=['ShelfButtons','ShelfJars','Doors','LockPads','LockSigns','HomeZones','CollectPads','Spawners','BeltButtons','BeltJars','Granters','TierButtons']
vals={k:[{'refPath':r} for r in R[k]] for k in keys}; vals['CarrySlow']={'refPath':R['CarrySlow']}
MB='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/Monsters/PB_Mon_'   # built by build_monster_props.py
vals['MonsterAssets']=[{'refPath':f'{MB}{n}.PB_Mon_{n}_C'} for n in ['Bootcrab','Brainstalker','Coatrat','Fungo','Gloop','Gogtoad','Grinbat','Hexhound','Kraklaw','Lampgrub','Mothrax','Pogoblin','Stitchy','Voltjaw','Wraplet']]
r=call('EditorToolset.ObjectToolset','SetProperties',{'instance':{'refPath':S},'values':json.dumps(vals),'bOverrideUnchangedValues':True})
g=call('EditorToolset.ObjectToolset','GetProperties',{'instance':{'refPath':S},'properties':keys+['CarrySlow']})
g=json.loads(g) if isinstance(g,str) else g
print({k:(len(v) if isinstance(v,list) else bool(v)) for k,v in g.items()})
