"""Our still against Old Souls frames of the same kind: numbers first.  ref_score.py ours.png  -> value per measure, and the range the references cover (outside = OFF)"""
import cv2,sys,glob,numpy as np
f=sorted(glob.glob('out/ref/deep/os_30/*.jpg')); REF=[440,453,465,590,600,620,3118,3180,3230,3320,3420,3490]
def m(im):
    h,w=im.shape[:2]; 
    if w/h>.6: c=int(h*9/32)*2; im=im[:,(w-c)//2:(w-c)//2+c]
    im=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA); keep=np.ones((480,270),bool); keep[305:350]=0
    L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); l=L[...,0][keep]/2.55; H=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); hp=np.abs(g-cv2.GaussianBlur(g,(0,0),2))[keep]
    big=cv2.GaussianBlur(g,(0,0),18)[keep]
    return dict(dark5=np.percentile(l,5),mid=np.median(l),bright95=np.percentile(l,95),black_share=(l<12).mean()*100,red_green=L[...,1][keep].mean()-128,warm=L[...,2][keep].mean()-128,colour=H[...,1][keep].mean(),fine_detail=hp.mean(),light_pools=big.std())
R=[m(cv2.imread(f[i])) for i in REF]; O=[m(cv2.imread(p)) for p in sys.argv[1:]]
for k in R[0]:
    v=[r[k] for r in R]; a,b=min(v),max(v); print(f'{k:12} ref {a:6.1f}..{b:6.1f} median {np.median(v):6.1f} | ours '+' '.join(f"{o[k]:6.1f}{'' if a<=o[k]<=b else ' OFF'}" for o in O))
