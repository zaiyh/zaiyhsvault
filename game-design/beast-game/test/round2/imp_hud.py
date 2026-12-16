from ue import *
B="C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/"
for d,L in (("out_hud",("T_Heart","T_HeartOff","T_Seed","T_Bottle","T_Ear","T_EyeRed","T_EyeAmber","T_Plate")),("out_scare",("T_Scare_1","T_Scare_2","T_Scare_3","T_Scare_4"))):
    for n in L: r=t("EditorToolset.TextureToolset","ImportFile",{"folderPath":"/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/HudArt","assetName":n,"sourceFile":B+d+"/"+n+".png","bReplaceExisting":True,"bSave":True})[0]; print(n,"ok" if r else r,flush=True)
