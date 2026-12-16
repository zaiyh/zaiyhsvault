# zoom blur, dirt and dark edges on the jump-scare frames. python scare_post.py out_scare
import sys, numpy as np
from PIL import Image
d=sys.argv[1]; rng=np.random.default_rng(3)
for i,amt in enumerate((0.03,0.10,0.09,0.05),1):
    im=Image.open(f"{d}/T_Scare_{i}.png").convert("RGB"); W,H=im.size; acc=np.zeros((H,W,3),float); n=14
    for k in range(n):
        z=1+amt*k/n; w,h=int(W*z),int(H*z); q=im.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H)); acc+=np.asarray(q,float)*(2.2 if k==0 else 1)
    a=acc/(n+1.2); y,x=np.mgrid[0:H,0:W]; r=np.hypot((x-W/2)/(W/2),(y-H/2)/(H/2)); v=np.clip(1.25-0.75*r**1.6,0,1)[...,None]
    a=a*v; a=(np.clip(a/255,0,1)**1.12)*255*1.15+np.array([10,0,0])*np.clip(r,0,1)[...,None]+rng.normal(0,7,(H,W,1))
    Image.fromarray(np.clip(a,0,255).astype("uint8")).save(f"{d}/T_Scare_{i}.png")
