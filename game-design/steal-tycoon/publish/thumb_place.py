X=unreal
import math
B='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/Monsters/'
acts=X.EditorLevelLibrary.get_all_level_actors()
for a in acts:
    if a.get_actor_label().startswith('THUMB_'): a.destroy_actor()
    else:
        try: bb=a.get_class().get_name()=='Device_Billboard_V2_C'
        except Exception: bb=False
        if bb: a.set_is_temporarily_hidden_in_editor(True)
cam=(3200,-850)
mons=[('PB_Mon_Pyrowyrm',3200,80,2.0),('PB_Mon_Gloop',2720,-20,1.3),('PB_Mon_Plasmaray',3700,-120,2.2),('PB_Mon_Pogoblin',2520,420,1.35),('PB_Mon_ReactorRex',3900,420,1.7)]
for n,x,y,s in mons:
    yw=math.degrees(math.atan2(cam[1]-y,cam[0]-x))-90
    c=X.EditorAssetLibrary.load_blueprint_class(B+n+'.'+n)
    a=X.EditorLevelLibrary.spawn_actor_from_class(c,X.Vector(x,y,1182),X.Rotator(roll=0.0,pitch=0.0,yaw=yw))
    a.set_actor_label('THUMB_'+n); a.set_actor_scale3d(X.Vector(s,s,s))
