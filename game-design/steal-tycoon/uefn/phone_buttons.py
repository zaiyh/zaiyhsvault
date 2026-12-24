# Run inside UEFN (execute_python, async; re-running is safe). Everything here only changes what phone and tablet players see.
# 1) The three item bar buttons: fist = use, arrows = pick (before 2026-12-24 all three were the same white hand).
# 2) UI_PhoneButtons, a touch layout on the HUD Controller: hides Fortnite's buttons this game never uses. The rest keep Epic's own places.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/UI/Phone'; CR = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; UM = 'UMGEditor.WidgetBlueprintEditorSubsystem.'
EAL = X.EditorAssetLibrary; IP = '/Game/Athena/UI/InGame/Creative/PropertyEditor/Icon_Picker/'
def icon(folder, n): return '(' + ','.join('%sIcon=%s%s/%dx%d/T_UI_IconLibrary_%s_%d.T_UI_IconLibrary_%s_%d' % (k, IP, folder, z, z, n, z, n, z) for k, z in (('Small', 64), ('Large', 128))) + ')'
ICONS = {'ML2_BarUse': icon('Textures', 'fist'), 'ML2_BarPrev': icon('Textures_V2', 'LeftArrow'), 'ML2_BarNext': icon('Textures_V2', 'RightArrow')}
HIDE = ('BACKPACK', 'RELOAD', 'SECONDARY_ABILITY', 'MAP_PING', 'TOGGLE_AUTOFIRE', 'TOGGLE_MAP')
AC = [a for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors() if isinstance(a, X.Actor)]
for a in AC:
    if a.get_actor_label() in ICONS:
        dev = {'refPath': a.get_path_name()}; a.modify()
        for k, v in (('Mobile Icon', ICONS[a.get_actor_label()]), ('Mobile Has Text', 'False')): await call_tool(CR + 'SetClassicDeviceOption', devicePath=dev, optionName=k, value=v)
        print(a.get_actor_label(), [o['currentValue'][-60:] for o in await call_tool(CR + 'ListClassicDeviceOptions', devicePath=dev) if o['name'] in ('Mobile Icon', 'Mobile Has Text')])
p = R + '/UI_PhoneButtons'; bp = {'refPath': p + '.UI_PhoneButtons'}
if not EAL.does_asset_exist(p):
    await call_tool(UM + 'CreateWidgetBlueprint', folderPath=R, assetName='UI_PhoneButtons', parentClass={'refPath': '/Script/UMG.UserWidget'})
    await call_tool(UM + 'CreateAndAddWidget', widgetBlueprint=bp, widgetClass={'refPath': '/Script/UMG.CanvasPanel'}, widgetDisplayName='Root')
    root = {'refPath': bp['refPath'] + ':WidgetTree.Root'}
    for n in HIDE:
        await call_tool(UM + 'CreateAndAddWidget', widgetBlueprint=bp, widgetClass={'refPath': '/Script/CRD_HUDController.DeveloperLayoutButtonProxy'}, widgetDisplayName='Hide_' + n, parentWidget=root)
        w = X.find_object(None, root['refPath'].replace('.Root', '.Hide_' + n)); w.set_editor_property('action', getattr(X.VerseSubscribableInputAction, n))
        await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': w.get_path_name()}, values='{"bHideFromLayout": true}')
print(await call_tool(UM + 'CompileWidgetBlueprint', widgetBlueprint=bp)); EAL.save_asset(p, only_if_is_dirty=False)
for n in HIDE:
    w = bp['refPath'] + ':WidgetTree.Hide_' + n; print(n, X.find_object(None, w).get_editor_property('action'), await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': w}, properties=['bHideFromLayout', 'bApplyCanvasTransform']))
h = [a for a in AC if a.get_actor_label() == 'ML2_HUDController'][0]; h.modify(); h.set_editor_property('override_touch_control_layout', X.load_class(None, bp['refPath'] + '_C')); print(h.get_editor_property('override_touch_control_layout'))
