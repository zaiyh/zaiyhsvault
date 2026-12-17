"""6 fixed-point cameras the game moves into a locker / under a table while a player hides. Safe to rerun."""
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"; VT="VerseTagsEditor.VerseTagsEditorSubsystem"; ref=lambda p:p if isinstance(p,dict) else {"refPath":p}
old=t(LEVEL,"FindActors",{"filter":{"name":"HideCamera"}})[0]
for b in old: t(LEVEL,"RemoveFromScene",{"actor":ref(b["actorPath"])})
for i in range(6):
    a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":"/CRD_CameraModes/SetupAssets/PID_CP_Devices_FixedPoint.PID_CP_Devices_FixedPoint","name":f"HideCamera{i}","xform":xf(6000+150*i,-2500,400,0)}); t(ACTOR,"SetLabel",{"actor":a,"label":f"HideCamera{i}"})
    for n,v in (("AddToPlayersOnStart","False"),("Priority","20"),("FieldOfView","80"),("TransitionInType","Fade"),("TransitionOutType","Fade"),("TransitionInTime","0.25"),("TransitionOutTime","0.25")): t(CD,"SetClassicDeviceOption",{"devicePath":a,"optionName":n,"value":v})
    t(VT,"AddActorTags",{"actor":a,"tags":["/InvalidDomain/MyProjectBeastTrainTest/hide_camera_tag"]})
print("hide cameras", len(t(LEVEL,"FindActors",{"filter":{"name":"HideCamera"}})[0]))
