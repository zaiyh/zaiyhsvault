# Rarity aura instead of the jar: imports SM_Aura (blender/aura_mesh.py), builds M_Aura (translucent unlit, fades up
# with UV V), MI_Aura_<Rarity> with each MI_Rarity_<Rarity>'s Color/Glow, and puts SM_Aura (no collision) on PB_Jar.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); returns OUT.
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
FBX = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/SM_Aura.fbx'
EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); ML = X.MaterialEditingLibrary
OUT = []
t = X.AssetImportTask(); t.filename = FBX; t.destination_path = R + '/Props'; t.destination_name = 'SM_Aura'
t.automated = True; t.replace_existing = True; t.save = True
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
t.options = ui
at.import_asset_tasks([t])
mesh = X.load_asset(R + '/Props/SM_Aura')
OUT.append(('mesh', bool(mesh)))

mp = R + '/Materials/M_Aura'
m = X.load_asset(mp)
if m:
    ML.delete_all_material_expressions(m)   # rebuild in place: the MI_Aura_* instances keep pointing at it
else:
    m = at.create_asset('M_Aura', R + '/Materials', X.Material, X.MaterialFactoryNew())
m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT)
m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT)
m.set_editor_property('two_sided', True)
# --- v2 (2026-12-19): every aura pulses; Speed > 0 (Legendary+) swirls + rising flame bands; Bolts > 0 (Mythic/Secret)
# adds flickering lightning arcs (tex/T_AuraBolts.png, make_bolt_tex.py) that jump around the column.
t2 = X.AssetImportTask(); t2.filename = FBX.replace('blender/out/SM_Aura.fbx', 'uefn/tex/T_AuraBolts.png')
t2.destination_path = R + '/Materials'; t2.destination_name = 'T_AuraBolts'; t2.automated = True; t2.replace_existing = True; t2.save = True
at.import_asset_tasks([t2])
bolt_tex = X.load_asset(R + '/Materials/T_AuraBolts')
gy = [0]
def E(cls, **props):
    gy[0] += 120
    e = ML.create_material_expression(m, cls, -1400 + (gy[0] // 1500) * 300, gy[0] % 1500)
    for k, v in props.items(): e.set_editor_property(k, v)
    return e
def W(a, b, pin=''): ML.connect_material_expressions(a, '', b, pin)
def P(name, d):
    e = E(X.MaterialExpressionScalarParameter, parameter_name=name, default_value=d); return e
def op(cls, a, b=None, cb=None):
    e = E(cls) if cb is None else E(cls, const_b=cb)
    W(a, e, 'A')
    if b is not None: W(b, e, 'B')
    return e
def fn(cls, a, **pr):
    e = E(cls, **pr); W(a, e); return e
Mul, Add, Sub = X.MaterialExpressionMultiply, X.MaterialExpressionAdd, X.MaterialExpressionSubtract
col = E(X.MaterialExpressionVectorParameter, parameter_name='Color')
glow, opac, speed, bolts = P('Glow', 0.2), P('Opacity', 1.0), P('Speed', 0.0), P('Bolts', 0.0)
uv = E(X.MaterialExpressionTextureCoordinate)
U = fn(X.MaterialExpressionComponentMask, uv, r=True, g=False)
V = fn(X.MaterialExpressionComponentMask, uv, r=False, g=True)     # V = 1 at the floor, 0 at the top (UE flips V)
T = E(X.MaterialExpressionTime)
sat = lambda a: fn(X.MaterialExpressionSaturate, a)
TS = op(Mul, T, speed)
# streaks around the column, rotating with Speed
swirl = op(Add, U, op(Mul, TS, cb=0.12))
streak = op(Add, op(Mul, fn(X.MaterialExpressionSine, op(Mul, swirl, cb=10.0), period=1.0), cb=0.325), cb=0.675)
# rising flame bands, only where Speed > 0
fl_in = op(Add, op(Add, op(Mul, U, cb=7.0), op(Mul, V, cb=1.5)), op(Mul, TS, cb=0.6))
flame = op(Add, op(Mul, fn(X.MaterialExpressionSine, fl_in, period=1.0), cb=0.65), cb=1.0)   # 0.35..1.65
on = sat(op(Mul, speed, cb=10.0))
lerp = E(X.MaterialExpressionLinearInterpolate, const_a=1.0)
W(flame, lerp, 'B'); W(on, lerp, 'Alpha')
pulse = op(Add, op(Mul, fn(X.MaterialExpressionSine, op(Mul, T, cb=0.8), period=1.0), cb=0.18), cb=1.0)
# edge glow: the side facing the camera is see-through so the monster shows, the silhouette edges glow (fresnel)
rim = op(Add, op(Mul, E(X.MaterialExpressionFresnel, exponent=1.6, base_reflect_fraction=0.0), cb=0.85), cb=0.15)
alpha = op(Mul, op(Mul, op(Mul, op(Mul, op(Mul, V, streak), lerp), pulse), opac), rim)
# lightning: texture jumps to a new spot ~7 times a second and flickers on/off
step = fn(X.MaterialExpressionFloor, op(Mul, T, cb=7.0))
bu = op(Add, op(Mul, U, cb=2.0), op(Mul, step, cb=0.37))
buv = E(X.MaterialExpressionAppendVector); W(bu, buv, 'A'); W(V, buv, 'B')
ts = E(X.MaterialExpressionTextureSample, texture=bolt_tex); W(buv, ts, 'UVs')
rnd = fn(X.MaterialExpressionFrac, op(Mul, fn(X.MaterialExpressionSine, op(Mul, step, cb=0.731), period=1.0), cb=437.585))
flick = sat(op(Mul, op(Sub, rnd, cb=0.3), cb=5.0))
boltR = E(X.MaterialExpressionComponentMask, r=True, g=False, b=False); ML.connect_material_expressions(ts, 'RGB', boltR, '')
boltA = op(Mul, op(Mul, op(Mul, boltR, bolts), flick), op(Add, op(Mul, V, cb=0.6), cb=0.4))
# colour: rarity colour, brighter where denser, white-hot bolts tinted by the rarity
base = op(Mul, col, op(Add, glow, cb=1.5))
emis = op(Mul, base, op(Add, op(Mul, alpha, cb=1.5), cb=1.0))
boltCol = op(Add, op(Mul, col, cb=4.0), E(X.MaterialExpressionConstant3Vector, constant=X.LinearColor(6, 6, 6, 1)))
emis = op(Add, emis, op(Mul, boltCol, boltA))
ML.connect_material_property(emis, '', X.MaterialProperty.MP_EMISSIVE_COLOR)
ML.connect_material_property(sat(op(Add, alpha, boltA)), '', X.MaterialProperty.MP_OPACITY)
ML.recompile_material(m); EAL.save_loaded_asset(m)

MOVE = {'Legendary': (1.0, 0.0), 'Mythic': (1.6, 1.0), 'Secret': (2.2, 1.5)}   # (Speed, Bolts)
for r in ['Common', 'Uncommon', 'Rare', 'Epic', 'Legendary', 'Mythic', 'Secret']:
    src = X.load_asset(f'{R}/Materials/MI_Rarity_{r}')
    p = f'{R}/Materials/MI_Aura_{r}'
    mi = X.load_asset(p) or at.create_asset(f'MI_Aura_{r}', R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(mi, m)
    c = [v.parameter_value for v in src.get_editor_property('vector_parameter_values') if str(v.parameter_info.name) == 'Color']
    g = [v.parameter_value for v in src.get_editor_property('scalar_parameter_values') if str(v.parameter_info.name) == 'Glow']
    if c: ML.set_material_instance_vector_parameter_value(mi, 'Color', c[0])
    if g: ML.set_material_instance_scalar_parameter_value(mi, 'Glow', g[0])
    sp, bo = MOVE.get(r, (0.0, 0.0))
    ML.set_material_instance_scalar_parameter_value(mi, 'Speed', sp); ML.set_material_instance_scalar_parameter_value(mi, 'Bolts', bo)
    EAL.save_loaded_asset(mi)
    OUT.append((r, [round(x, 2) for x in (c[0].r, c[0].g, c[0].b)] if c else None, round(g[0], 2) if g else None))

# PB_Jar (the pooled ShelfJars/BeltJars props) shows SM_Aura through the class's StaticMesh setting
# (a creative prop's StaticMeshComponent0 takes its mesh from the class default, not the component template).
cdo = X.get_default_object(X.load_object(None, R + '/Props/PB_Jar.PB_Jar_C'))
cdo.set_editor_property('static_mesh', mesh)
EAL.save_loaded_asset(X.load_asset(R + '/Props/PB_Jar'))
OUT
