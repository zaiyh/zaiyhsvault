# 2026-12-21: whole view washed white = thick event fog (55-70% opacity) on the fast test schedule; fog cut to 1/4, max 30%, base sky sun flare off.
import json
X=unreal; S=X.get_editor_subsystem(X.EditorActorSubsystem)
def J(r): return json.loads(r) if isinstance(r,str) and r[:1] in '[{' else r
async def setopts(a, want):
    ol=J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath':a.get_path_name()}))
    meta={o['displayName']:(o['name'],{str(v['label']).lower():v['value'] for v in (o['allowedValues'] or [])}, o['currentValue']) for o in ol}
    out=[]
    for k,v in want.items():
        nm,vals,cur=meta[k]
        val=vals.get(str(v).lower(), v)
        r=await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath':a.get_path_name()}, optionName=nm, value=val)
        out.append((k,str(cur)[:12],'->',str(val)[:12], 'ERR '+str(r)[:80] if isinstance(r,str) and 'rror' in r else 'ok'))
    return out
async def main():
    for a in S.get_all_level_actors():
        try: l=a.get_actor_label()
        except Exception: continue
        if l.startswith('ML2_EventSky'):
            d={'0':0.035,'1':0.05,'2':0.05,'3':0.02,'4':0.06,'5':0.045}[l[-1]]
            P(l, await setopts(a, {'Fog Density': f'{round(d*0.25,4)}', 'Fog Max Opacity':'0.3', 'Secondary Fog Density':'0.0'}))   # the second layer (0.03) was missed until 2026-12-21 evening
        elif l=='ML2_BaseSky':
            P(l, await setopts(a, {'Enable Sun Flare':'False','Override Fog':'True','Fog Density':'0.004','Fog Max Opacity':'0.12','Secondary Fog Density':'0.0'}))
await main()
