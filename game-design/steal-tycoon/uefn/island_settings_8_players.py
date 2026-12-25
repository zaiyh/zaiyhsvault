# Island Settings fixes from the 2026-12-25 bug hunt: 8 players (there are 8 labs; a 9th got no lab, HUD or money) and late
# joiners spawn right away (with one endless round, "spawn during new round" could leave them watching). Run: unreal-mcp script.
import json
X = unreal; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in "[{" else r
S = X.get_editor_subsystem(X.EditorActorSubsystem)
a = [a for a in S.get_all_level_actors() if isinstance(a, X.Actor) and 'IslandSettings' in a.get_path_name()][0]
DD = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; ref = {'refPath': a.get_path_name()}
a.modify()
for f, want in (('Max Players', '8'), ('Join in Progress Behavior', 'SpawnImmediately')):
    o = [z for z in J(await call_tool(DD + 'ListClassicDeviceOptions', devicePath=ref, NameFilter=f)) if z['displayName'] == f][0]
    before = o['currentLabel'] or o['currentValue']
    assert any(v['value'] == want for v in o['allowedValues']), (f, o['allowedValues'])
    await call_tool(DD + 'SetClassicDeviceOption', devicePath=ref, optionName=o['name'], value=want)
    n = [z for z in J(await call_tool(DD + 'ListClassicDeviceOptions', devicePath=ref, NameFilter=f)) if z['displayName'] == f][0]
    P(f, ':', before, '->', n['currentLabel'] or n['currentValue'], '| option', o['name'])
P('dirty packages', [p.get_name().split('/')[-1][:50] for p in X.EditorLoadingAndSavingUtils.get_dirty_map_packages() + X.EditorLoadingAndSavingUtils.get_dirty_content_packages()][:6])
