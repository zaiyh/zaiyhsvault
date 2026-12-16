"""python shots.py out.png "x,y,z,pitch,yaw" ... """
import sys
from PIL import Image
from ue import *
cams=[list(map(float,a.split(","))) for a in sys.argv[2:]]
tr=[{"translation":{"x":c[0],"y":c[1],"z":c[2]},"rotation":{"pitch":c[3],"yaw":c[4],"roll":0},"scale3D":{"x":1,"y":1,"z":1}} for c in cams]
_,im=t(RENDER,"RenderLevelPOVs",{"transforms":tr,"render":{"resolution":900,"fOV":85,"bDisableShadows":False}})
W=min(2,len(im)); sh=Image.new("RGB",(900*W,900*-(-len(im)//W)))
for k,i in enumerate(im): sh.paste(i.resize((900,900)),(900*(k%W),900*(k//W)))
sh.save(sys.argv[1]); print(sh.size)
