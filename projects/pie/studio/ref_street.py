"""Our lane beside Old Souls' daytime street shots, with the numbers that differ.   ref_street.py <our still.png> [out name]"""
import cv2,sys,numpy as np
v=cv2.VideoCapture('reference videos/old-souls.mp4'); T=[]
def m(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(float); h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); b,gg,r=[f[...,i].astype(float) for i in range(3)]
    top=f[:f.shape[0]//3]; th=cv2.cvtColor(top,cv2.COLOR_BGR2HSV); sky=((th[...,0]>85)&(th[...,0]<125)&(th[...,2]>150)).mean()*100
    return dict(dark5=np.percentile(g,5)/2.55,mid=np.median(g)/2.55,bright95=np.percentile(g,95)/2.55,black=(g<26).mean()*100,warm=(r-b).mean()/2.55,sat=h[...,1].mean()/2.55,sky_in_top_third=sky)
for t in (41.8,43.3,53.3,58.4,60.2): v.set(0,t*1000); ok,f=v.read(); T.append((str(t),cv2.resize(f,(405,720),interpolation=cv2.INTER_AREA)))
T.append(('ours',cv2.resize(cv2.imread(sys.argv[1]),(405,720),interpolation=cv2.INTER_AREA))); R=[m(f) for _,f in T]
print(f"{'':18}"+''.join(f'{n:>8}' for n,_ in T)); [print(f'{k:18}'+''.join(f'{r[k]:8.1f}' for r in R)) for k in R[0]]
cv2.imwrite(f"out/pie/look/{(sys.argv+['street'])[2]}.jpg",np.hstack([f for _,f in T]))
