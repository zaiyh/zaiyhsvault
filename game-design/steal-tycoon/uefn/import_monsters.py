# Import Blender game models into UEFN (run via the MCP execute_python tool; P = output collector).
# Set NAMES first, e.g. NAMES=[('fungo','Fungo')]. Imports SK + idle anim + textures (normal: TC_NORMALMAP, sRGB off, green flipped) and makes MI_<Name>Meshy on M_MonsterTex.
X=unreal
R='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
SRC='C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/meshy/game/'
at=X.AssetToolsHelpers.get_asset_tools()
def task(f, dest, name, opts=None):
    t=X.AssetImportTask(); t.filename=f; t.destination_path=dest; t.destination_name=name
    t.automated=True; t.save=False; t.replace_existing=True
    if opts: t.options=opts
    return t
GLOW=globals().get('GLOW',{})   # {'Name': strength}: also imports _emissive.png and uses M_MonsterGlow
for low, Cap in NAMES:
    d=f'{R}/{Cap}_Meshy'; src=globals().get('SRC2',SRC)+low+'/'
    ui=X.FbxImportUI(); ui.import_mesh=True; ui.import_as_skeletal=True; ui.import_animations=True
    ui.import_materials=False; ui.import_textures=False; ui.mesh_type_to_import=X.FBXImportType.FBXIT_SKELETAL_MESH
    ts=[task(src+f'{Cap}_Meshy.fbx', d, f'SK_{Cap}Meshy', ui), task(src+f'{Cap}_Meshy_color.png', d, f'T_{Cap}Meshy_Color'), task(src+f'{Cap}_Meshy_normal.png', d, f'T_{Cap}Meshy_Normal')]
    if Cap in GLOW: ts.append(task(src+f'{Cap}_Meshy_emissive.png', d, f'T_{Cap}Meshy_Emissive'))
    at.import_asset_tasks(ts)
    for t in ts: P(Cap, 'imported', [p.split('.')[-1] for p in t.imported_object_paths])
    col=X.load_asset(f'{d}/T_{Cap}Meshy_Color'); nrm=X.load_asset(f'{d}/T_{Cap}Meshy_Normal')
    nrm.compression_settings=X.TextureCompressionSettings.TC_NORMALMAP; nrm.srgb=False; nrm.flip_green_channel=True
    for tx in (col, nrm):
        tx.set_editor_property('lod_bias',0)   # UEFN imports with 1 = half size in game
        tx.never_stream=False; tx.mip_gen_settings=X.TextureMipGenSettings.TMGS_FROM_TEXTURE_GROUP
    mi=X.load_asset(f'{d}/MI_{Cap}Meshy') or at.create_asset(f'MI_{Cap}Meshy', d, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    L=X.MaterialEditingLibrary
    L.set_material_instance_parent(mi, X.load_asset(R+'/Materials/M_MonsterTex'))
    L.set_material_instance_texture_parameter_value(mi, 'Color', col); L.set_material_instance_texture_parameter_value(mi, 'Normal', nrm)
    if Cap in GLOW:
        em=X.load_asset(f'{d}/T_{Cap}Meshy_Emissive'); em.never_stream=False; em.set_editor_property('max_texture_size',1024); em.set_editor_property('lod_bias',0)
        L.set_material_instance_parent(mi, X.load_asset(R+'/Materials/M_MonsterGlow'))
        for k,v in (('Color',col),('Normal',nrm),('Glow',em)): L.set_material_instance_texture_parameter_value(mi,k,v)
        L.set_material_instance_scalar_parameter_value(mi,'GlowStrength',GLOW[Cap])
        nrm.set_editor_property('max_texture_size',1024)   # same as import_sharp.py: keeps the download small
        for a in (col,nrm,em): X.EditorAssetLibrary.save_loaded_asset(a,False)
    sk=X.load_asset(f'{d}/SK_{Cap}Meshy')
    mats=sk.materials; m0=mats[0]; m0.material_interface=mi; mats[0]=m0; sk.modify(); sk.materials=mats
    for a in (mi,sk): X.EditorAssetLibrary.save_loaded_asset(a,False)
    P(Cap, 'bounds', sk.get_bounds().box_extent, 'assets', [a.split('.')[-1] for a in X.EditorAssetLibrary.list_assets(d)])
