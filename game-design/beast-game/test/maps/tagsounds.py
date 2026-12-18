from ue import *
VT="VerseTagsEditor.VerseTagsEditorSubsystem"
M={"Door":"door","Scream":"scream","Growl1":"growl1","Growl2":"growl2","Breath":"breath","Step":"step","Glass":"glass","SeedIn":"seedin","Jumpscare":"jumpscare","SeedPick":"pick","Whistle":"whistle","Music_Spotted":"spotted","Heart":"heart","TrainLoop":"train","Music_Suspense":"suspense","Music_Chase":"chase"}
n=0
for a in t(LEVEL,"FindActors",{"filter":{"name":"SND_BT_"}})[0]:
    k=M.get(a["label"][7:]); p=a["actorPath"]; p=p if isinstance(p,dict) else {"refPath":p}
    if k: t(VT,"AddActorTags",{"actor":p,"tags":[f"/InvalidDomain/MyProjectBeastTrainTest/snd_{k}_tag"]}); n+=1
print("tagged",n)
