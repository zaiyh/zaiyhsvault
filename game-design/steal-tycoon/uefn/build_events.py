# Event visuals (2026-12-20): MI_Belt_* belt glow colours, MI_Strike_*, SM_/PB_Meteor, SM_/PB_Bolt (blender/strike_meshes.py), PB_BeltSeg.
# Run through the MCP execute_python (mcp.py py build_events.py).
X=unreal; EAL=X.EditorAssetLibrary; at=X.AssetToolsHelpers.get_asset_tools(); ML=X.MaterialEditingLibrary
R='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
base=X.load_asset(R+'/Map/M_LabSurface')
def mi(name, col, emit):
    p=R+'/Materials/'+name
    m=X.load_asset(p) or at.create_asset(name, R+'/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(m, base)
    ML.set_material_instance_vector_parameter_value(m,'Color',X.LinearColor(*col,1.0))
    ML.set_material_instance_scalar_parameter_value(m,'Emit',emit)
    ML.set_material_instance_scalar_parameter_value(m,'Rough',0.55)
    EAL.save_loaded_asset(m); return m
glow=(0.25,1.0,0.55)
mats={'MI_Belt_Normal':(glow,2.0),'MI_Belt_Hazard':((1.0,0.72,0.05),0.0),'MI_Belt_Blood':((1.0,0.03,0.02),4.0),
 'MI_Belt_Toxic':((0.55,1.0,0.0),4.0),'MI_Belt_Demon':((0.55,0.0,1.0),4.0),'MI_Belt_Meteor':((1.0,0.42,0.0),4.0),
 'MI_Belt_Storm':((0.1,0.55,1.0),4.0),'MI_Belt_Meltdown':((1.0,0.05,0.65),5.0),
 'MI_Strike_Meteor':((1.0,0.35,0.02),25.0),'MI_Strike_Bolt':((0.6,0.85,1.0),40.0)}
M={k:mi(k,*v) for k,v in mats.items()}
# hazard read back the real hazard values (it may have its own emit)
hz=X.load_asset(R+'/Map/MI_Lab_Hazard')
for p in hz.get_editor_property('scalar_parameter_values'):
    ML.set_material_instance_scalar_parameter_value(M['MI_Belt_Hazard'],str(p.parameter_info.name),p.parameter_value)
EAL.save_loaded_asset(M['MI_Belt_Hazard'])
FBXD='C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/'
def mesh(name,mat):
    t=X.AssetImportTask(); t.filename=FBXD+name+'.fbx'; t.destination_path=R+'/Props'; t.destination_name=name
    t.automated=True; t.replace_existing=True; t.save=True
    ui=X.FbxImportUI(); ui.import_mesh=True; ui.import_as_skeletal=False; ui.import_materials=False; ui.import_textures=False
    ui.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
    t.options=ui; at.import_asset_tasks([t])
    m=X.load_asset(R+'/Props/'+name); m.set_material(0,mat); EAL.save_loaded_asset(m); return m
sm_met=mesh('SM_Meteor',M['MI_Strike_Meteor'])
sm_bolt=mesh('SM_Bolt',M['MI_Strike_Bolt'])
def prop(name,sm):
    p=R+'/Props/'+name
    if EAL.does_asset_exist(p): EAL.delete_asset(p)
    bp=EAL.duplicate_asset(R+'/Props/PB_Jar',p)
    X.BlueprintEditorLibrary.compile_blueprint(bp)
    cdo=X.get_default_object(X.load_object(None,p+'.'+name+'_C'))
    cdo.set_editor_property('static_mesh',sm)
    X.BlueprintEditorLibrary.compile_blueprint(bp); EAL.save_loaded_asset(bp)
    return cdo
c1=prop('PB_Meteor',sm_met); c2=prop('PB_Bolt',sm_bolt)
c3=prop('PB_BeltSeg',X.load_asset(R+'/Map/SM_ConveyorSeg'))
comp=c3.get_editor_property('static_mesh_component') if hasattr(c3,'static_mesh_component') else None
P('ok', [n for n in M], comp.get_collision_profile_name() if comp else 'nocomp', comp.get_collision_enabled() if comp else '')
