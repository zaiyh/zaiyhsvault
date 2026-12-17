"""First person camera, the lobby FIRST PERSON button, the flashlight granter's tag and options, and a stop_light_tag on
every stop light (blackouts). Safe to rerun."""
import json
from ue import *
CD = "CreativeDeviceTools.CreativeDeviceSubsystem"; VT = "VerseTagsEditor.VerseTagsEditorSubsystem"; TG = "/InvalidDomain/MyProjectBeastTrainTest/"
def fresh(name, asset, x):
    for a in t(LEVEL, "FindActors", {"filter": {"name": name}})[0]:
        p = a["actorPath"]; t(LEVEL, "RemoveFromScene", {"actor": p if isinstance(p, dict) else {"refPath": p}})
    a, _ = t(LEVEL, "AddToSceneFromAsset", {"assetPath": asset, "name": name, "xform": x}); t(ACTOR, "SetLabel", {"actor": a, "label": name}); return a
def tag(a, k): t(VT, "AddActorTags", {"actor": a, "tags": [TG + k]})
cam = fresh("FirstPersonCam", "/CRD_CameraModes/SetupAssets/PID_CP_Devices_FirstPerson.PID_CP_Devices_FirstPerson", xf(6000, -3200, 400)); tag(cam, "first_person_tag")
btn = fresh("ViewButton", "/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button", xf(-7924, 1536, 200, 180)); tag(btn, "view_button_tag")
g = t(LEVEL, "FindActors", {"filter": {"name": "FlashGranter"}})[0][0]["actorPath"]; g = g if isinstance(g, dict) else {"refPath": g}; tag(g, "flash_granter_tag")
for o, v in (("OnGrantAction", "Keep All"), ("bEquipGrantedItem", "True"), ("GrantCondition", "Only if Not Owned")):
    t(CD, "SetClassicDeviceOption", {"devicePath": g, "optionName": o, "value": v})
n = 0
for a in t(LEVEL, "FindActors", {"filter": {"name": "_Light_"}})[0]:
    p = a["actorPath"]; p = p if isinstance(p, dict) else {"refPath": p}
    if not any(TG + "stop_light_tag" in str(x) for x in t(VT, "GetActorTags", {"actor": p})[0] or []): tag(p, "stop_light_tag"); n += 1
for a in (cam, btn, g): t(LEVEL, "SaveActor", {"actor": a})
print("view devices placed; lights tagged", n, "; button tags", t(VT, "GetActorTags", {"actor": btn})[0])
