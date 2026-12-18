"""Step 3: decorates the station (labels STD_*). Safe to rerun: builds new, then removes the old."""
import json, time
from ue import *
D=json.load(open("decor.json")); XD,BACK,SIDE,ZF=-8704,-11264,2048,100
n=[0]; SZ={}
def put(kind,path,x,y,z,yaw=0,s=1):
    n[0]+=1
    for k in range(8):
        try: a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":path,"name":f"STD_{kind}_{n[0]}","xform":xf(x,y,z,yaw,s)}); break
        except RuntimeError as e:
            if k==7 or not any(w in str(e) for w in ("Could not load","slow task")): print("SKIP",kind,path.split(".")[-1][5:60],str(e)[:60],flush=True); return None
            time.sleep(1)
    t(LEVEL,"SetActorFolder",{"actor":a,"folderPath":"Station/Decor/"+kind}); return a
def probe(key,yaw):                                     # measure a piece once, high above the hall
    k=(key,yaw)
    if k in SZ: return True
    a=put("probe",D[key],-9984,0,5000,yaw)
    if not a: return False
    PROBES.append(a); b=t(ACTOR,"GetActorBounds",{"actor":a})[0]; mn,mx=b["min"],b["max"]
    SZ[k]=((mn["x"]+mx["x"])/2+9984,(mn["y"]+mx["y"])/2,mn["z"]-5000,mx["z"]-mn["z"],mx["x"]-mn["x"],mx["y"]-mn["y"]); return True
def fit(kind,key,cx,cy,bottom,h,yaw=0):
    """place so the piece is h tall, centred on cx,cy, standing on `bottom`, whatever its pivot and size"""
    if not probe(key,yaw): return None
    ox,oy,oz,H,_,_=SZ[(key,yaw)]; s=h/H
    return put(kind,D[key],cx-ox*s,cy-oy*s,bottom-oz*s,yaw,s)
PROBES=[]
def word(kind,txt,x,y0,mid,h,gap,yaw):                # plain white block letters, h tall, centred on height mid, evenly spaced
    for ch in txt.replace(" ",""): probe("W_"+ch,yaw)
    W=[h*.45 if ch==" " else SZ[("W_"+ch,yaw)][5]*h/SZ[("W_"+ch,yaw)][2+1] for ch in txt]; y=y0-(sum(W)+gap*(len(txt)-1))/2
    for ch,w in zip(txt,W):
        if ch!=" ": fit(kind,"W_"+ch,x,y+w/2,mid-h/2,h,yaw)
        y+=w+gap
def build(LY=90):
    word("Title","BEAST",XD-80,-960,1125,190,60,LY); word("Title","TRAIN",XD-80,960,1125,190,60,LY)
    for txt,y in (("DAY TRAIN",-1024),("NIGHT TRAIN",0),("LAST TRAIN",1024)): word("DoorSign",txt,XD-60,y,935,78,24,LY)   # zaiyh 2026-12-18
    word("DoorSign","TOUR",XD-60,-1792,700,70,22,LY)                                           # small no-beast door
    fit("Skull","jaw",-9950,0,800,430,180)
    for k in (1,2,3,4):
        for y in (-1480,1480): fit("Pillars","pillar",BACK+512*k,y,ZF,1150,0)
    for y in (-1536,-512,512,1536): fit("Fire","torch",XD-120,y,ZF,170,0)
    for y in (-1536,-560,464): fit("Boards","board",XD-260,y,ZF,260,90)
    for i in range(4): fit("Rug","rug",BACK+512+512*i,0,ZF-33,37,0)
    for i in range(5):
        for y in (-330,330): fit("Rope","rope",BACK+760+400*i,y,ZF,110,0)
    for r in range(2):                                   # trophy wall on the left, 6 x 2 plaques
        for c in range(6): fit("Trophies","Apollo_Suburban_Picture_Frame_04",BACK+420+320*c,-SIDE+40,ZF+60+155*r,140,0)
    fit("Trophies","case",BACK+200,-SIDE+120,ZF,230,0)
    for i in range(3): fit("Stats","board",BACK+620+640*i,SIDE-90,ZF,340,180)   # stats screens on the right
    for x,y,yaw in ((BACK+620,SIDE-420,180),(BACK+1260,SIDE-420,180),(BACK+620,-SIDE+420,0),(BACK+1260,-SIDE+420,0)): fit("Seats","BP_Outdoor_Bench_A",x,y,ZF,110,yaw)
    fit("Bags","BP_Commerce_Luggage_B_B",BACK+900,SIDE-430,ZF,150,20); fit("Bags","BP_Commerce_Luggage_B_C",BACK+900,-SIDE+430,ZF,165,200)
    for y in (-900,900): fit("Desk","BP_Commerce_ReceptionDesk_C",BACK+170,y,ZF,120,0); fit("Desk","kiosk",BACK+120,y+330,ZF,200,0)
    for x,y in ((BACK+110,-SIDE+640),(BACK+110,SIDE-130),(XD-150,SIDE-130)): fit("Plants","plant",x,y,ZF,230,0)   # the 4th stood in the TOUR door
    fit("Clock","towerclock",BACK+60,0,880,330,-90); fit("Clock","vend",BACK+90,SIDE-560,ZF,230,-90)
    for y in (-1500,-500,500,1500): put("Fog",D["fog"],XD+820,y,ZF)
    for a in PROBES: t(LEVEL,"RemoveFromScene",{"actor":a})
    print("placed",n[0]-len(PROBES),flush=True)
if __name__=="__main__":
    L=t(LEVEL,"FindActors",{"filter":{"name":"STD_"}})[0]; build()
    for a in L: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
    print("removed old",len(L))
