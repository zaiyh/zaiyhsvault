# Ghost Cloak devices + sound (2026-12-22). Code: "ghost cloak" section of verse/monster_lab_game.verse. Run via MCP python; safe to run again.
# Compile the Verse first (it adds GhostClass, CloakSpeed and CloakSound). Sound: make_ghost_sfx.py.
import json
X = unreal; EAL = X.EditorAssetLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
G = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S = X.get_editor_subsystem(X.EditorActorSubsystem); A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
t = X.AssetImportTask(); t.filename = G + 'uefn/sfx/Ghost_Cloak.wav'; t.destination_path = R + '/Audio'; t.destination_name = 'Ghost_Cloak'; t.automated = True; t.replace_existing = True; t.save = False
X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); EAL.save_asset(R + '/Audio/Ghost_Cloak', False)
dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
OBJ = 'EditorToolset.ObjectToolset.'; CDS = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
NEW = {'ML2_GhostClass': 'ML2_ClassDesigner', 'ML2_GhostSelector': 'ML2_ClassSelector', 'ML2_CloakSpeed': 'ML2_SpeedBoost', 'ML2_AudioCloak': 'ML2_AudioZap'}
old = [l for l in NEW if l in A]
if old:   # unwire before deleting, or the device keeps dead references
    await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, bOverrideUnchangedValues=True, values=json.dumps({k: {'refPath': A[v].get_path_name()} for k, v in (('GhostClass', 'ML2_ClassSelector'), ('CloakSpeed', 'ML2_SpeedBoost'), ('CloakSound', 'ML2_AudioZap'))}))
    for l in old: S.destroy_actor(A[l])
N = {}
for l, src in NEW.items():
    a = S.duplicate_actor(A[src]); a.modify(); a.set_actor_label(l); a.set_actor_location(A[src].get_actor_location() + X.Vector(0, 0, 300) if 'Audio' not in l else A[src].get_actor_location() + X.Vector(0, 200, 0), False, False); N[l] = a
slot = X.CreativeClassOption(); slot.import_text('(ClassType=ClassSlot,ClassSlot=2)')
c = N['ML2_GhostClass']; c.set_editor_property('class_identifier', slot); c.set_editor_property('class_name', X.Text('Ghost'))
c.set_editor_property('nameplate_display_mode', X.IndicatorDisplayMode.NEVER); c.set_editor_property('nameplate_display_mode_override', True)
N['ML2_GhostSelector'].set_editor_property('class_to_switch_to', slot)
N['ML2_CloakSpeed'].set_editor_property('speed', 1.25); N['ML2_CloakSpeed'].set_editor_property('effect_duration', 10.0)
N['ML2_AudioCloak'].set_editor_property('audio', X.load_asset(R + '/Audio/Ghost_Cloak'))
await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, bOverrideUnchangedValues=True, values=json.dumps({k: {'refPath': N[v].get_path_name()} for k, v in (('GhostClass', 'ML2_GhostSelector'), ('CloakSpeed', 'ML2_CloakSpeed'), ('CloakSound', 'ML2_AudioCloak'))}))
dev.modify()
for k, v in J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['GhostClass', 'CloakSpeed', 'CloakSound', 'SlowSprint', 'SpeedBoost', 'ZapSound'])).items(): P(k, [l for l, a in {**A, **N}.items() if l not in old and a.get_path_name() == v['refPath']] or v)
for l in ('ML2_ClassDesigner', 'ML2_GhostClass', 'ML2_ClassSelector', 'ML2_GhostSelector', 'ML2_SpeedBoost', 'ML2_CloakSpeed'):
    o = J(await call_tool(CDS + 'ListClassicDeviceOptions', devicePath={'refPath': (N.get(l) or A[l]).get_path_name()}))
    P(l, {q['displayName']: (q['currentLabel'] or q['currentValue'])[-40:] for q in o if q['displayName'] in ('Class Identifier', 'Class Name', 'Always Show Name Plates', 'Class to Switch to', 'Sprinting Speed Multiplier', 'Speed', 'Effect Duration', 'Speed Multiplier', 'Respawn Player on Switch', 'Clear Items on Switch')})
P('actors', len(S.get_all_level_actors()))
