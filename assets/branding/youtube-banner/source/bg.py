import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, zoom
rng=np.random.default_rng(11);W,H=2560,1440
def fbm(sx,sy,o=6,seed=0):
    r=np.random.default_rng(seed);a=np.zeros((H,W));amp=1
    for i in range(o):
        gx,gy=int(sx*2**i)+3,int(sy*2**i)+3
        n=zoom(r.random((gy,gx)),(H/(gy-2),W/(gx-2)),order=3)[:H,:W];a+=amp*n;amp*=.52
    a-=a.min();return a/a.max()
y,x=np.mgrid[0:H,0:W].astype(float)
cx,cy=1790,700
n1=fbm(5,3,7,1);n2=fbm(7,4,7,2);n3=fbm(4,2,7,3)
# tilted disc coords
t=np.deg2rad(-14);dx,dy=x-cx+90*(n1-.5),y-cy+90*(n2-.5)
u=dx*np.cos(t)+dy*np.sin(t);v=(-dx*np.sin(t)+dy*np.cos(t))/.36
r=np.hypot(u,v)+1;a=np.arctan2(v,u)
arm=.5+.5*np.cos(2*(a-np.log(r/60)*2.1));arm=arm**1.6
fall=np.exp(-r/720)
im=np.zeros((H,W,3));base=np.array([.012,.010,.045]);im+=base
add=lambda m,c:np.add(im,m[...,None]*np.array(c),out=im)
add(np.clip(n3-.35,0,1)**1.5*.55,[.16,.10,.62])
add(np.clip(n1*n2*1.9-.45,0,1)*.5,[.75,.08,.55])
add(np.clip(n2*(1-n3)*2-.55,0,1)*.45,[.02,.45,.62])
det=fbm(26,16,6,8);d=arm*fall*(.35+1.1*n2)*(.25+1.7*det**1.5)
add(d*np.clip(r/500,0,1)*.95,[.42,.22,1.0]);add(d*np.exp(-r/380)*1.0,[1.0,.25,.62])
add(d**2*np.exp(-((r-620)/300)**2)*1.5,[.05,.55,.8])
add(np.exp(-r/150)*.95,[1.0,.62,.30]);add(np.exp(-r/55)*.8,[1.,.9,.7])
dust=np.clip(fbm(9,6,7,5)-.42,0,1)*2*np.clip(1-arm,0,1)*np.exp(-((r-330)/330)**2);im*=(1-.75*np.clip(dust,0,1))[...,None]
# disc stars
N=260000;rr=rng.exponential(430,N)+15;k=rng.integers(0,2,N);aa=np.log(rr/60)*2.1+k*np.pi+rng.normal(0,.36,N)
uu=rr*np.cos(aa);vv=rr*np.sin(aa)*.36;px=(cx+uu*np.cos(t)-vv*np.sin(t)).astype(int);py=(cy+uu*np.sin(t)+vv*np.cos(t)).astype(int)
ok=(px>=0)&(px<W)&(py>=0)&(py<H);s=np.zeros((H,W));np.add.at(s,(py[ok],px[ok]),rng.pareto(2.4,ok.sum())*.05+.02);s=np.minimum(s,1.2)
im+=(gf(s,.6)*1.3)[...,None]*np.array([.9,.85,1.])
# field stars
for cnt,sg,am in[(5200,.7,1.6),(800,1.2,5),(130,2.0,16)]:
    f=np.zeros((H,W,3));q=rng.integers(0,H,cnt),rng.integers(0,W,cnt);c=np.array([[1,1,1],[.65,.8,1],[1,.82,.65],[1,.7,.95]])[rng.integers(0,4,cnt)];f[q]=c*rng.uniform(.25,1,cnt)[:,None]
    im+=np.stack([gf(f[...,i],sg)for i in range(3)],-1)*am
for _ in range(26):
    X,Y=rng.integers(30,W-30),rng.integers(30,H-30)
    if 480<X<2100 and 480<Y<960: continue
    L=rng.uniform(9,30);dx,dy=abs(x-X),abs(y-Y)
    g=np.exp(-dx/L)*np.exp(-(dy/1.1)**2)+np.exp(-dy/L)*np.exp(-(dx/1.1)**2)+.5*np.exp(-(dx**2+dy**2)/(L*L*.2));im+=g[...,None]*np.array([.85,.92,1.])*.8
# darken the title zone
im*=(1-.5*np.exp(-((x-1000)/560)**4-((y-720)/250)**4))[...,None]
# rocket trail: sweeps under the title to the boots
def bez(P,n=1600):
    s=np.linspace(0,1,n)[:,None];P=np.array(P,float);return (1-s)**3*P[0]+3*(1-s)**2*s*P[1]+3*(1-s)*s*s*P[2]+s**3*P[3]
for off,w,c,am in[(0,20,[.12,.75,1.],1.1),(0,6,[.9,1,1],1.0),(16,9,[1,.25,.75],.9),(-13,5,[1,.7,.25],.7)]:
    p=bez([(-60,1010+off*2),(560,905+off),(1150,985+off),(1600,838+off*.4)]);f=np.zeros((H,W));s=np.linspace(0,1,len(p))
    # variable width: accumulate in slices
    for lo in np.arange(0,1,.1):
        m=(s>=lo)&(s<lo+.1);g=np.zeros((H,W));qx,qy=p[m,0].astype(int),p[m,1].astype(int);o=(qx>=0)&(qx<W);np.add.at(g,(qy[o],qx[o]),s[m][o]**1.4);sg=max(1.2,w*(.25+.75*lo));f+=gf(g,sg)*sg*2.5
    im+=(np.minimum(f,1.6)*am)[...,None]*np.array(c)
im+=np.stack([gf(np.clip(im[...,i]-.6,0,2),22)for i in range(3)],-1)*.6
out=1-np.exp(-1.45*im);out=np.clip(out,0,1)**(1/1.5)
out+=rng.normal(0,.006,out.shape[:2])[...,None]
Image.fromarray((np.clip(out,0,1)*255).astype('uint8')).save('bg.png')
Image.open('bg.png').convert('RGB').save('bg.jpg',quality=93)
