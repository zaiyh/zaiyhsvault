# Helpers for building UEFN materials from Python (run inside UEFN via the MCP execute_python tool):
#   exec(open(r'<vault>/game-design/steal-tycoon/uefn/mat_helpers.py').read())
# Gotchas: PreSkinnedPosition only via VertexInterpolator; Frac node fails from Python -> x - floor(x).
import unreal as X
ROOT = '/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/StealTycoon'
mel = X.MaterialEditingLibrary
at = X.AssetToolsHelpers.get_asset_tools()
G = {}

def E(c): return mel.create_material_expression(G['m'], c, 0, 0)
def C(a, b, bi='', ao=''): mel.connect_material_expressions(a, ao, b, bi)
def k(v):
    if isinstance(v, (tuple, list)):
        e = E(X.MaterialExpressionConstant3Vector); e.set_editor_property('constant', X.LinearColor(v[0], v[1], v[2], 1)); return e
    e = E(X.MaterialExpressionConstant); e.set_editor_property('r', float(v)); return e
def w(x): return x if isinstance(x, X.MaterialExpression) else k(x)
def op(cls, a, b):
    e = E(cls); C(w(a), e, 'A'); C(w(b), e, 'B'); return e
def mul(a, b): return op(X.MaterialExpressionMultiply, a, b)
def add(a, b): return op(X.MaterialExpressionAdd, a, b)
def sub(a, b): return op(X.MaterialExpressionSubtract, a, b)
def one(cls, a):
    e = E(cls); C(w(a), e, ''); return e
def sat(a): return one(X.MaterialExpressionSaturate, a)
def floor(a): return one(X.MaterialExpressionFloor, a)
def absv(a): return one(X.MaterialExpressionAbs, a)
def frac(a):
    a = w(a); return sub(a, floor(a))
def sin(a): return one(X.MaterialExpressionSine, a)
def cos(a): return one(X.MaterialExpressionCosine, a)
def lerp(a, b, t):
    e = E(X.MaterialExpressionLinearInterpolate); C(w(a), e, 'A'); C(w(b), e, 'B'); C(w(t), e, 'Alpha'); return e
def pw(a, b):
    e = E(X.MaterialExpressionPower); C(w(a), e, 'Base'); C(w(b), e, 'Exp'); return e
def mask(a, ch):
    e = E(X.MaterialExpressionComponentMask)
    for c in 'rgba': e.set_editor_property(c, c in ch)
    C(a, e, ''); return e
def noise(p, scale, lo=0.0, hi=1.0, turb=False, levels=2):
    e = E(X.MaterialExpressionNoise)
    for kk, v in (('scale', scale), ('output_min', lo), ('output_max', hi), ('turbulence', turb), ('levels', levels)): e.set_editor_property(kk, v)
    C(w(p), e, 'Position'); return e
def fres(ex):
    e = E(X.MaterialExpressionFresnel); e.set_editor_property('exponent', ex); return e
def time(): return E(X.MaterialExpressionTime)
def vec3(a, b, c):
    ab = E(X.MaterialExpressionAppendVector); C(w(a), ab, 'A'); C(w(b), ab, 'B')
    e = E(X.MaterialExpressionAppendVector); C(ab, e, 'A'); C(w(c), e, 'B'); return e
def hash1(a):  # cheap 0..1 hash of a scalar
    return frac(mul(sin(mul(a, 12.9898)), 43758.5453))
def sparam(n, v):
    e = E(X.MaterialExpressionScalarParameter); e.set_editor_property('parameter_name', n); e.set_editor_property('default_value', v); return e
def vparam(n, c):
    e = E(X.MaterialExpressionVectorParameter); e.set_editor_property('parameter_name', n); e.set_editor_property('default_value', X.LinearColor(c[0], c[1], c[2], 1)); return e

def start(name, translucent=False, folder='/Materials', tex='/Grinbat_Meshy/T_GrinbatMeshy'):
    """New (or wiped) skeletal-mesh material with Color/Normal texture params. Returns (col, grey, pos)."""
    path = ROOT + folder + '/' + name
    if X.EditorAssetLibrary.does_asset_exist(path):
        m = X.load_asset(path); mel.delete_all_material_expressions(m)
    else:
        m = at.create_asset(name, ROOT + folder, X.Material, X.MaterialFactoryNew())
    G['m'] = m
    m.set_editor_property('used_with_skeletal_mesh', True)
    m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT if translucent else X.BlendMode.BLEND_OPAQUE)
    col = E(X.MaterialExpressionTextureSampleParameter2D); col.set_editor_property('parameter_name', 'Color'); col.set_editor_property('texture', X.load_asset(ROOT + tex + '_Color'))
    nrm = E(X.MaterialExpressionTextureSampleParameter2D); nrm.set_editor_property('parameter_name', 'Normal')
    nrm.set_editor_property('sampler_type', X.MaterialSamplerType.SAMPLERTYPE_NORMAL); nrm.set_editor_property('texture', X.load_asset(ROOT + tex + '_Normal'))
    mel.connect_material_property(nrm, 'RGB', X.MaterialProperty.MP_NORMAL)
    grey = one(X.MaterialExpressionDesaturation, mask(col, 'rgb'))
    raw = E(X.MaterialExpressionPreSkinnedPosition); vi = E(X.MaterialExpressionVertexInterpolator); C(raw, vi, 'VS')
    return col, grey, vi

def out(base, emis, metal=0.0, rough=0.6, opacity=None):
    P = X.MaterialProperty
    mel.connect_material_property(w(base), '', P.MP_BASE_COLOR); mel.connect_material_property(w(emis), '', P.MP_EMISSIVE_COLOR)
    mel.connect_material_property(w(metal), '', P.MP_METALLIC); mel.connect_material_property(w(rough), '', P.MP_ROUGHNESS)
    if opacity is not None: mel.connect_material_property(w(opacity), '', P.MP_OPACITY)
    mel.recompile_material(G['m'])
    X.EditorAssetLibrary.save_loaded_asset(G['m'])

# --- test-scene helpers (temporary ST_* actors, always deleted after) ---
V = X.Vector
B = V(100000, 100000, 3000)
GRIN_SC = 0.75 * 285 / 230
def eas(): return X.get_editor_subsystem(X.EditorActorSubsystem)
def test_scene(n):
    s = eas(); R = lambda y=0, p=0: X.Rotator(roll=0, pitch=p, yaw=y)
    sun = s.spawn_actor_from_class(X.DirectionalLight, V(B.x, B.y, B.z + 800), R(60, -50)); sun.set_actor_label('ST_Sun_TEST')
    sun.get_component_by_class(X.DirectionalLightComponent).set_intensity(3.0)
    pp = s.spawn_actor_from_class(X.PostProcessVolume, B); pp.set_actor_label('ST_PP_TEST'); pp.set_editor_property('unbound', True); pp.set_editor_property('priority', 10000.0)
    st = pp.get_editor_property('settings')
    for k_, v_ in (('auto_exposure_method', X.AutoExposureMethod.AEM_MANUAL), ('auto_exposure_bias', 0.0), ('auto_exposure_apply_physical_camera_exposure', False)):
        try: st.set_editor_property('override_' + k_, True); st.set_editor_property(k_, v_)
        except Exception: pass
    pp.set_editor_property('settings', st)
    fl = s.spawn_actor_from_object(X.load_asset('/Engine/BasicShapes/Plane'), V(B.x + n * 300, B.y, B.z)); fl.set_actor_label('ST_Floor_TEST'); fl.set_actor_scale3d(V(n * 8 + 20, 30, 1))
    for i in range(n):
        pl = s.spawn_actor_from_class(X.PointLight, V(B.x + i * 600, B.y + 500, B.z + 300)); pl.set_actor_label('ST_L%d_TEST' % i)
        c = pl.get_component_by_class(X.PointLightComponent); c.set_intensity(120); c.set_attenuation_radius(1200)
    X.get_editor_subsystem(X.LevelEditorSubsystem).editor_set_game_view(True)
def place_grinbat(i, mat=None, scale=1.0):
    a = eas().spawn_actor_from_object(X.load_asset(ROOT + '/Grinbat_Meshy/SK_GrinbatMeshy'), V(B.x + i * 600, B.y, B.z), X.Rotator(0, 0, 0))
    a.set_actor_label('ST_Bat%d_TEST' % i); s = GRIN_SC * scale; a.set_actor_scale3d(V(s, s, s))
    if mat: a.get_component_by_class(X.SkeletalMeshComponent).set_material(0, X.load_asset(mat) if isinstance(mat, str) else mat)
    return a
def clear_test():
    s = eas(); t = [a for a in s.get_all_level_actors() if a.get_actor_label().startswith('ST_')]
    for a in t: s.destroy_actor(a)
    X.get_editor_subsystem(X.LevelEditorSubsystem).editor_set_game_view(False)
    return len(t)
SHOT_DIR = 'C:/Users/isaia/AppData/Local/UnrealEditorFortnite/Saved/Screenshots/WindowsEditor/'
async def shots(idx, dy=520, dz=170, res=560):
    """Viewport HighResShot of each test slot (particles + time-based materials show; RenderLevelPOVs does not)."""
    import os
    ues = X.get_editor_subsystem(X.UnrealEditorSubsystem); wd = ues.get_editor_world(); before = set(os.listdir(SHOT_DIR))
    for i in idx:
        ues.set_level_viewport_camera_info(V(B.x + i * 600, B.y + dy, B.z + dz), X.Rotator(roll=0, pitch=-6, yaw=270))
        await asyncio.sleep(2.5); X.SystemLibrary.execute_console_command(wd, 'HighResShot %dx%d' % (res, res)); await asyncio.sleep(3)
    return sorted(set(os.listdir(SHOT_DIR)) - before)
