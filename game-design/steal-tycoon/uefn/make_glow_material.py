exec(open(r'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/mat_helpers.py').read())
X=unreal; EAL=X.EditorAssetLibrary
SRC=ROOT+'/Materials/M_MonsterTex'; DST=ROOT+'/Materials/M_MonsterGlow'
m=X.load_asset(DST) if EAL.does_asset_exist(DST) else EAL.duplicate_asset(SRC,DST)
G['m']=m
old=mel.get_material_property_input_node(m,X.MaterialProperty.MP_EMISSIVE_COLOR)
if old.get_class().get_name()=='MaterialExpressionAdd' and mel.get_num_material_expressions(m)>12: P('already has glow'); raise SystemExit
gt=E(X.MaterialExpressionTextureSampleParameter2D); gt.set_editor_property('parameter_name','Glow')
gt.set_editor_property('texture',X.load_asset(ROOT+'/Voltjaw_Meshy/T_VoltjawMeshy_Emissive'))
pulse=add(0.7,mul(0.3,sin(mul(time(),sparam('GlowSpeed',3.0)))))
glow=mul(mul(mask(gt,'rgb'),sparam('GlowStrength',6.0)),pulse)
mel.connect_material_property(add(old,glow),'',X.MaterialProperty.MP_EMISSIVE_COLOR)
mel.recompile_material(m); EAL.save_asset(DST,only_if_is_dirty=False)
P('glow material ok, nodes',mel.get_num_material_expressions(m))
exec(open(r'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/mat_helpers.py').read())
X=unreal; EAL=X.EditorAssetLibrary; DST=ROOT+'/Materials/M_MonsterGlow'
m=X.load_asset(DST); G['m']=m
old=mel.get_material_property_input_node(m,X.MaterialProperty.MP_EMISSIVE_COLOR)
# height glow: parts above HeightGlowStart (mesh-local units, model is 230 tall) glow in HeightGlowColor; black default = off
raw=E(X.MaterialExpressionPreSkinnedPosition); vi=E(X.MaterialExpressionVertexInterpolator); C(raw,vi,'VS')
z=mask(vi,'b'); hm=sat(mul(sub(z,sparam('HeightGlowStart',175.0)),0.04))
pulse=add(0.7,mul(0.3,sin(mul(time(),sparam('GlowSpeed',3.0)))))
hg=mul(mul(hm,vparam('HeightGlowColor',(0,0,0))),pulse)
mel.connect_material_property(add(old,hg),'',X.MaterialProperty.MP_EMISSIVE_COLOR)
mel.recompile_material(m); EAL.save_asset(DST,only_if_is_dirty=False)
mi=X.load_asset(ROOT+'/Brainstalker_Meshy/MI_BrainstalkerMeshy'); L=mel
L.set_material_instance_vector_parameter_value(mi,'HeightGlowColor',X.LinearColor(0.2,0.03,0.11,1))   # was 4.0,0.6,2.2: a flat pink head, the brain folds were invisible (2026-12-21)
L.set_material_instance_scalar_parameter_value(mi,'GlowStrength',1.5)
EAL.save_asset(ROOT+'/Brainstalker_Meshy/MI_BrainstalkerMeshy',only_if_is_dirty=False)
mo=X.load_asset(ROOT+'/Mothrax_Meshy/MI_MothraxMeshy'); L.set_material_instance_scalar_parameter_value(mo,'GlowStrength',2.5)
EAL.save_asset(ROOT+'/Mothrax_Meshy/MI_MothraxMeshy',only_if_is_dirty=False)
P('height glow ok', mel.get_num_material_expressions(m))
