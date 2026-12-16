"""the tunnel cutscene camera: beside the car, looking back at the beast. Safe to rerun."""
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"; VT="VerseTagsEditor.VerseTagsEditorSubsystem"; ref=lambda p:p if isinstance(p,dict) else {"refPath":p}
old=t(LEVEL,"FindActors",{"filter":{"name":"RideCamera"}})[0]
x=xf(6450,310,270,186); x["rotation"]["pitch"]=4
a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":"/CRD_CameraModes/SetupAssets/PID_CP_Devices_FixedPoint.PID_CP_Devices_FixedPoint","name":"RideCamera","xform":x}); t(ACTOR,"SetLabel",{"actor":a,"label":"RideCamera"})
o=t(CD,"ListClassicDeviceOptions",{"devicePath":a,"categoryFilter":""})[0]; o=o if isinstance(o,list) else o["options"]
for n,v in (("AddToPlayersOnStart","False"),("Priority","10"),("FieldOfView","75"),("CameraShake","True"),("TransitionInType","Fade"),("TransitionOutType","Fade"),("TransitionInTime","0.4"),("TransitionOutTime","0.4")): t(CD,"SetClassicDeviceOption",{"devicePath":a,"optionName":n,"value":v})
t(VT,"AddActorTags",{"actor":a,"tags":["/invaliddomain/MyProjectBeastTrainTest/ride_camera_tag"]}); print(t(VT,"GetActorTags",{"actor":a})[0])
for b in old: t(LEVEL,"RemoveFromScene",{"actor":ref(b["actorPath"])})
