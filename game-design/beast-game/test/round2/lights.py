"""station lights (labels STL_*). Safe to rerun."""
import json
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"; P=json.load(open("light.json"))["path"]
old=t(LEVEL,"FindActors",{"filter":{"name":"STL_"}})[0]
K=0.6    # brightness: the device bottoms out at 1%, so the colour itself is darkened
WARM,TITLE,COLD="(R=1.0,G=0.72,B=0.42,A=1.0)","(R=1.0,G=0.85,B=0.65,A=1.0)","(R=0.55,G=0.72,B=1.0,A=1.0)"
S=[(-10496,y,760,WARM,55,100,"Constant") for y in (-1024,1024)]+[(-9472,y,760,WARM,55,100,"Constant") for y in (-1024,1024)]+[(-9984,0,620,WARM,50,100,"Constant")]
S+=[(-9150,y,1020,TITLE,60,80,"Constant") for y in (-960,960)]+[(x,-1600,470,TITLE,55,80,"Constant") for x in (-10500,-9984,-9470)]+[(-9984,1600,470,TITLE,55,80,"Constant")]
S+=[(-9150,y,330,TITLE,30,50,"Constant") for y in (-1470,-450,575)]+[(-8250,-1280,480,COLD,55,90,"Constant"),(-8250,0,480,COLD,55,90,"Flicker"),(-8250,1280,480,COLD,55,90,"Constant")]
for i,(x,y,z,col,inten,size,rh) in enumerate(S):
    a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":P,"name":f"STL_{i}","xform":xf(x,y,z)}); t(LEVEL,"SetActorFolder",{"actor":a,"folderPath":"Station/LightDevices"})
    for o,v in (("LightColor","(R=%.3f,G=%.3f,B=%.3f,A=1.0)"%tuple(float(v)*K*inten/55 for v in col.replace("(","").replace(")","").replace("R=","").replace("G=","").replace("B=","").split(",")[:3])),("LightIntensityPercentage","2.0"),("LightSizePercentage",str(size)),("RhythmPreset",rh),("LightReflectionIntensity","20")):
        try: t(CD,"SetClassicDeviceOption",{"devicePath":a,"optionName":o,"value":v})
        except Exception as e: print(i,o,str(e)[:160])
for a in old: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
print("lights",len(S),"removed",len(old))
