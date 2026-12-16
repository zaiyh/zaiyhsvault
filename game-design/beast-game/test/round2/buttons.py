"""the three START GAME buttons (labels StartButton_1..3), tagged for the Verse code. Safe to rerun."""
import json
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"; VT="VerseTagsEditor.VerseTagsEditorSubsystem"
old=t(LEVEL,"FindActors",{"filter":{"name":"StartButton_"}})[0]
tag=t(VT,"ListTags",{"nameFilter":"start_button"})[0]; print("tag",json.dumps(tag)[:300]); tg=tag[0]
for i,y in enumerate((-1024,0,1024),1):
    a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":"/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button","name":f"StartButton_{i}","xform":xf(-7924,y,200,180)}); t(ACTOR,"SetLabel",{"actor":a,"label":f"StartButton_{i}"})
    if i==1:
        o=t(CD,"ListClassicDeviceOptions",{"devicePath":a,"categoryFilter":""})[0]; print([(x["name"],x.get("currentValue")) for x in (o if isinstance(o,list) else o["options"])][:25]); b=t(ACTOR,"GetActorBounds",{"actor":a})[0]; print("bounds",b)
    for k in (tg, tg.get("tag") if isinstance(tg,dict) else None, tg.get("path") if isinstance(tg,dict) else None, tg.get("versePath") if isinstance(tg,dict) else None):
        if k is None: continue
        try: t(VT,"AddActorTags",{"actor":a,"tags":[k]}); break
        except Exception as e: err=str(e)[:300]
    else: print("TAG FAIL",err)
    print(i,"tags:",json.dumps(t(VT,"GetActorTags",{"actor":a})[0])[:200]); t(LEVEL,"SaveActor",{"actor":a})
for a in old: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
