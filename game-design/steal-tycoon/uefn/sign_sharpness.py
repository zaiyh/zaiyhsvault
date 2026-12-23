# Big signs (scale 1.8 and up, plus the Fusion and Waves names: lab signs, shop names, sky sign) at the sharpest text setting. The small monster tags stay at 3:
# there are about 200 of them and nobody reads them from close enough to see a difference. Run with the MCP execute_python tool.
import json
X = unreal; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S_ = X.get_editor_subsystem(X.EditorActorSubsystem); done = []
for a in S_.get_all_level_actors():
    if 'illboard' not in a.get_path_name() + str(a.get_class()) or (a.get_actor_scale3d().x < 1.8 and not a.get_actor_label().startswith('ML2_Hub_')): continue
    a.modify()
    await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': a.get_path_name()}, optionName='Resolution Multiplier', value='5.0')
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': a.get_path_name()}))
    done.append((a.get_actor_label(), round(a.get_actor_scale3d().x, 2), [o['currentValue'] for o in ol if o['name'] == 'Resolution Multiplier']))
P(len(done), done)
