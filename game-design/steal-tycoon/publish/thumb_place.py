# Thumbnail set-up: hero monsters on the hub belt, each in its rarity aura (SM_Aura + MI_Aura_*), facing the camera.
# Billboards ("Sample Text" in the editor) hidden for the capture. Undo with thumb_clean.py.
X=unreal
import math
VAR=''        # 'Crimson' / 'Frozen' = same monsters in that look: extra captures so the cut-out has no holes (make_thumb.py)
AURA=False   # True = in-game SM_Aura columns (they hide the monsters in a still; the thumbnail draws glows instead)
R='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/'
acts=X.EditorLevelLibrary.get_all_level_actors()
for a in acts:
    if a.get_actor_label().startswith('THUMB_'): a.destroy_actor()
    else:
        try: bb=a.get_class().get_name()=='Device_Billboard_V2_C'
        except Exception: bb=False
        if bb: a.set_is_temporarily_hidden_in_editor(True)
aura=X.EditorAssetLibrary.load_asset(R+'Props/SM_Aura')
ab=aura.get_bounding_box(); aw=ab.max.x-ab.min.x; ah=ab.max.z-ab.min.z
cam=(3200,-900)
mons=[('PB_Mon_Spiralord',3200,80,2.0,'Secret',2.0),('PB_Mon_Pyrowyrm',2640,0,1.6,'Extraordinary',2.0),
      ('PB_Mon_Plasmaray',3760,-20,2.0,'Mythic',1.8),('PB_Mon_ReactorRex',2900,380,1.5,'Legendary',1.4),('PB_Mon_Gloop',3520,380,1.3,'Mythic',1.8)]
for n,x,y,s,tier,hm in mons:
    yw=math.degrees(math.atan2(cam[1]-y,cam[0]-x))-90
    n2=n+'_'+VAR if VAR else n; c=X.EditorAssetLibrary.load_blueprint_class(R+'Props/Monsters/'+('Variants/' if VAR else '')+n2+'.'+n2)
    a=X.EditorLevelLibrary.spawn_actor_from_class(c,X.Vector(x,y,1182),X.Rotator(roll=0.0,pitch=0.0,yaw=yw))
    a.set_actor_label('THUMB_'+n); a.set_actor_scale3d(X.Vector(s,s,s))
    o,e=a.get_actor_bounds(False)   # in-game AuraScale: (0.75*Sz, 0.75*Sz, H*Sz)
    if not AURA: continue
    g=X.EditorLevelLibrary.spawn_actor_from_class(X.StaticMeshActor,X.Vector(x,y,1183),X.Rotator(roll=0.0,pitch=0.0,yaw=0.0))
    g.set_actor_label('THUMB_Aura_'+n); g.static_mesh_component.set_static_mesh(aura)
    g.static_mesh_component.set_material(0,X.EditorAssetLibrary.load_asset(R+'Materials/MI_Aura_'+tier))
    g.set_actor_scale3d(X.Vector(0.75*s,0.75*s,hm*s))
    P(n,int(e.x*2),int(e.z*2))
