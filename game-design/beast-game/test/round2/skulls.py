import json
from PIL import Image
from ue import *
P={o["name"]:o["path"] for o in json.load(open("palette.json"))}
p=next(v for k,v in P.items() if "Skag_Jaw" in k); A=[]
for i,y in enumerate((0,90,180,270)):
    a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":p,"name":f"TEMP_palette_s{i}","xform":xf(0,60000+i*3000,0,y,.3)}); A.append(a)
tr=[]
for i,a in enumerate(A):
    b=t(ACTOR,"GetActorBounds",{"actor":a})[0]; c=[(b["min"][k]+b["max"][k])/2 for k in "xyz"]
    tr.append({"translation":{"x":c[0]-1700,"y":c[1],"z":c[2]-350},"rotation":{"pitch":12,"yaw":0,"roll":0},"scale3D":{"x":1,"y":1,"z":1}})
_,im=t(RENDER,"RenderLevelPOVs",{"transforms":tr,"render":{"resolution":500,"fOV":60,"bDisableShadows":False}})
sh=Image.new("RGB",(2000,500)); [sh.paste(x,(i*500,0)) for i,x in enumerate(im)]; sh.save("skulls.png")
for a in A[1:]: t(LEVEL,"RemoveFromScene",{"actor":a})
