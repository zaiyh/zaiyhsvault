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
    for ch in txt: probe("W_"+ch,yaw)
    W=[SZ[("W_"+ch,yaw)][5]*h/SZ[("W_"+ch,yaw)][2+1] for ch in txt]; y=y0-(sum(W)+gap*(len(txt)-1))/2
    for ch,w in zip(txt,W): fit(kind,"W_"+ch,x,y+w/2,mid-h/2,h,yaw); y+=w+gap
def build(LY=90):
    word("Title","BEAST",XD-80,-960,1125,190,60,LY); word("Title","TRAIN",XD-80,960,1125,190,60,LY)
    for txt,y in (("EASY",-1024),("MEDIUM",0),("HARD",1024)): word("DoorSign",txt,XD-60,y,935,100,32,LY)
    fit("Skull","jaw",-9950,0,800,430,180)
    for k in (1,4):                                      # only the corners, so the side walls stay in view
        for y in (-1,1): fit("Pillars","pillar",BACK+512 if k==1 else XD-260,y*(1480 if k==1 else 1850),ZF,1150,0)
    for x,y in ((XD-620,-430),(XD-620,430),(XD-150,1480),(XD-150,-1300)): fit("Fire","torch",x,y,ZF,170,0)
    for k,y in (("sEasy",-1470),("sMedium",-450),("sHard",575)): put("Posters",D[k],XD-240,y,ZF,180)      # each left of its door
    for y in (-1024,0,1024): put("Start",D["start"],XD+780,y,ZF,180); put("Posters",D["sBoard"],XD+860,y+270,ZF,180,0.8)
    put("Posters",D["sRules"],-9984,SIDE-60,ZF,-90,1.05)                                                 # right wall: how to survive
    for x in (-10620,-9350): fit("Posters","map",x,SIDE-60,ZF+20,330,180)
    put("Trophies",D["trophy"],-9984,-SIDE+44,ZF+40,90,0.88)                                             # left wall
    for i in range(4): fit("Rug","rug",BACK+512+512*i,0,ZF-33,37,0)
    for i in range(5):
        for y in (-330,330): fit("Rope","rope",BACK+760+400*i,y,ZF,110,0)
    for x,y,yaw in ((BACK+150,-380,-90),(BACK+150,380,-90),(-9650,SIDE-300,180),(-10320,SIDE-300,180)): fit("Seats","BP_Outdoor_Bench_A",x,y,ZF,110,yaw)
    fit("Bags","BP_Commerce_Luggage_B_B",BACK+150,640,ZF,150,20); fit("Bags","BP_Commerce_Luggage_B_C",BACK+150,-640,ZF,165,200)
    for y in (-900,900): fit("Desk","BP_Commerce_ReceptionDesk_C",BACK+170,y,ZF,120,0); fit("Desk","kiosk",BACK+120,y+330,ZF,200,0)
    for x,y in ((BACK+110,-SIDE+640),(BACK+110,SIDE-130)): fit("Plants","plant",x,y,ZF,230,0)
    fit("Clock","towerclock",BACK+60,0,880,330,-90); fit("Clock","vend",BACK+90,SIDE-560,ZF,230,-90)
    for a in PROBES: t(LEVEL,"RemoveFromScene",{"actor":a})
    print("placed",n[0]-len(PROBES),flush=True)
if __name__=="__main__":
    L=t(LEVEL,"FindActors",{"filter":{"name":"STD_"}})[0]; build()
    for a in L: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
    print("removed old",len(L))
