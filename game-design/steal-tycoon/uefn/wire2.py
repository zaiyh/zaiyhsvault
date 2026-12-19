from mc import *; import json
R=json.load(open('layout_refs.json'))
S=call('EditorToolset.ObjectToolset','GetProperties',{'instance':{'refPath':R['Game']},'properties':['Script']})
S=json.loads(S)['Script']['refPath'] if isinstance(S,str) else S['Script']['refPath']
keys=['ShelfButtons','ShelfJars','Doors','LockButtons','HomeZones','CollectPads','Spawners','BeltButtons','BeltJars']
vals={k:[{'refPath':r} for r in R[k]] for k in keys}; vals['CarrySlow']={'refPath':R['CarrySlow']}
r=call('EditorToolset.ObjectToolset','SetProperties',{'instance':{'refPath':S},'values':json.dumps(vals),'bOverrideUnchangedValues':True})
print('set:',str(r)[:400])
g=call('EditorToolset.ObjectToolset','GetProperties',{'instance':{'refPath':S},'properties':keys+['CarrySlow']})
g=json.loads(g) if isinstance(g,str) else g
print({k:(len(v) if isinstance(v,list) else bool(v)) for k,v in g.items()})
