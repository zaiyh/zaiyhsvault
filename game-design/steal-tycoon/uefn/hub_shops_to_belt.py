# 2026-12-21: hub shops moved from behind the dispenser to the first belt stretch, buttons on each model at 1 m (not the floor). Applied once; then fix4: store yaw 180, signs yaw 0, wheel disc (3800,955,1480) yaw 180.
X=unreal; S=X.get_editor_subsystem(X.EditorActorSubsystem)
A={}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()]=a
    except Exception: pass
F=1152.0
def put(l,x,y,z,yaw):
    a=A[l]; a.set_actor_location_and_rotation(X.Vector(x,y,z), X.Rotator(0,0,yaw), False, False)  # Rotator(roll,pitch,yaw)
def bb(l):
    o,e=A[l].get_actor_bounds(False); return o.x-e.x,o.x+e.x,o.y-e.y,o.y+e.y,o.z+e.z
# model, x, y, yaw, button, sign(s)  side +1 = right (front -Y), -1 = left (front +Y)
G=[('ML2_LabStoreStall',2000,1250,0,'ML2_Shop0',['ML2_ShopSign0'],1),
   ('ML2_StandShopHub',2900,1150,180,'ML2_StandShopHubBtn',['ML2_StandShopHubText'],1),
   ('ML2_WheelStand',3800,1300,0,'ML2_Spin0',['ML2_SpinSign'],1),
   ('ML2_Hub_Fuse',2000,-1250,180,'ML2_Hub_FuseBtn',['ML2_Hub_FuseText'],-1),
   ('ML2_Hub_Wave',2900,-1250,180,'ML2_Hub_WaveBtn',['ML2_Hub_WaveText'],-1),
   ('ML2_Hub_Gear',3800,-1300,180,'ML2_Luck0',['ML2_LuckSign'],-1)]
for m,x,y,yaw,btn,signs,side in G:
    put(m,x,y,F,yaw)
    x0,x1,y0,y1,top=bb(m)
    fy=(y0-25) if side>0 else (y1+25)
    put(btn,x,fy,F+100,0)
    for s in signs: put(s,x,fy+side*40,top+90,90)
    P(m,'box',[round(x0),round(x1),round(y0),round(y1),round(top)],'btn y',round(fy))
# Rebirth shop screen stays on its stand (same offset as before: 18 cm in front, 171 up)
put('ML2_ScreenShopHub',2900,1150-18,F+171,180)
# wheel disc sits in the ring, facing the belt
put('ML2_WheelDisc',3800,1300-40,1480,0)
