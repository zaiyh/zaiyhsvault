"""One-frame glitches video_check cannot see (Never Eat A Pie, 2026-12-29: rain drops crossing the lens as dark bars, a prop jumping into a hand; video_check said 0 pops).
  .venv\\Scripts\\python.exe scripts/roblox/glitch_scan.py <frames dir from 0000.jpg> <cuts file: "s1 0" per line>
Prints (size % of the frame, shot, frame). Open each frame named beside the ones before and after: a planned flash or a face change is fine, anything else is a fault. It lists, it does not pass or fail."""
import cv2,numpy as np,sys,glob; from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]; CUTS=sys.argv[2]; END=len(glob.glob(f'{D}/[0-9]*.jpg'))
C=[(l.split()[0],int(l.split()[1])) for l in open(CUTS) if int(l.split()[1])<END]+[('end',END)]
R=lambda i:cv2.GaussianBlur(cv2.resize(cv2.imread(f'{D}/{i:04d}.jpg',cv2.IMREAD_REDUCED_COLOR_2),(270,480),interpolation=cv2.INTER_AREA),(0,0),2).astype(np.int16)
with ThreadPoolExecutor(6) as x: F=list(x.map(R,range(END)))
d=lambda a,b:np.abs(F[a]-F[b]).max(2)
def blob(m):
    n,_,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),8); return 100*max([st[i][4] for i in range(1,n)],default=0)/m.size
fl,ju,cr=[],[],{}
for (n,s),(_,e) in zip(C,C[1:]):
    M=[float(d(i,i+1).mean()) for i in range(s,e-1)]
    for i in range(s+1,e-1):
        a=blob((np.minimum(d(i-1,i),d(i,i+1))>22)&(d(i-1,i+1)<12))
        if a>.3: fl.append((round(a,1),n,i))
    for j,m in enumerate(M):
        loc=np.median(M[max(0,j-4):j+5])
        if m>1.9*loc+1.2: ju.append((round(m/loc,1),round(m,1),n,s+j+1,'+%d'%(j+1)))
print('solid one-frame flashes',sorted(fl,reverse=True)[:40]); print('sudden jumps',sorted(ju,reverse=True)[:40])
