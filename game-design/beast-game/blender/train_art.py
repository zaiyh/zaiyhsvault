# Trim-sheet atlases for the haunted train. python train_art.py <out_dir>  -> T_Train_{BC,N,E}.png, T_Tunnel_{BC,N,E}.png, regions.json, skull.npy
# Every region is painted as colour + height; cavity dirt, edge wear and the normal map all come from the height.
import os, sys, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); F="C:/Windows/Fonts/"; rng=np.random.default_rng(11)
font=lambda n,s: ImageFont.truetype(F+n,s)
C=lambda *c: np.array(c,float)
blur=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s,borderType=cv2.BORDER_REFLECT).astype(float)
def noise(w,h,cx,cy=None,amp=1.0):                        # smooth noise -amp..amp
    cy=cy or cx; a=rng.random((int(h/cy)+3,int(w/cx)+3)).astype(np.float32); return (cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC).astype(float)*2-1)*amp
def fbm(w,h,c,amp=1.0): return amp*(noise(w,h,c)*.55+noise(w,h,max(2,c/3))*.3+noise(w,h,max(2,c/9))*.2)
yx=lambda w,h: np.mgrid[0:h,0:w].astype(float)
def flat(w,h,c): return np.zeros((h,w,3))+C(*c)
def shade(c,k): return c*np.clip(1+k,0,3)[...,None]
def streaks(w,h,amt,tint=(30,20,12)):                     # grime running down
    n=np.clip(noise(w,h,9,h*.9)+noise(w,h,23,h*.6)-.35,0,1.2); y=np.linspace(1,.35,h)[:,None]; return np.clip(n*y*amt,0,.85),C(*tint)
def mix(a,b,m): m=np.clip(m,0,1)[...,None]; return a*(1-m)+np.asarray(b,float)*m
def rust(c,w,h,amt,cell=40):
    m=np.clip(fbm(w,h,cell)*2.2-1.25+amt,0,1); return mix(c,C(96,48,22)*(1+.35*noise(w,h,5))[...,None],m*.85)
def text(w,h,items):                                      # mask 0..1 of drawn text/shapes
    im=Image.new("L",(w,h),0); d=ImageDraw.Draw(im)
    for x,y,s,f,size in items: d.text((x,y),s,font=font(f,size),fill=255,anchor="mm")
    return np.asarray(im,float)/255
def rivs(w,h,pts,r=5,k=5.0):
    H=np.zeros((h,w)); Y,X=yx(w,h)
    for x,y in pts: H=np.maximum(H,k*np.sqrt(np.clip(1-((X-x)**2+(Y-y)**2)/r**2,0,1)))
    return H
# ---------------------------------------------------------------- our skull: a height field used by the art AND the modelled faces
def skull(n=512):
    y,x=np.mgrid[1:-1:n*1j,-1:1:n*1j]; ax=np.abs(x)
    e=lambda cx,cy,rx,ry: np.sqrt(((ax-cx)/rx)**2+((y-cy)/ry)**2)-1
    s=lambda d,w: 1/(1+np.exp(np.clip(d/w,-40,40)))
    sm=lambda a,b,k=.12: -k*np.log(np.exp(-a/k)+np.exp(-b/k))
    head=sm(sm(e(0,.28,.80,.66),e(.46,-.10,.34,.28)),np.maximum(ax-.46-.10*y,np.abs(y+.55)-.36)/.45)
    H=np.clip(-head,0,1)**.5*.8*s(head,.02)
    H+=.22*np.exp(-((ax-.40)**2/.05+(y-.36-.35*(ax-.35))**2/.006))                     # angry brow ridge
    H+=.16*np.exp(-((ax-.52)**2/.02+(y+.16)**2/.012))                                  # cheek bone
    eye=np.sqrt(((ax-.37)/.25)**2+((y-.12-.25*(ax-.37))/.21)**2)-1; H-=.75*s(eye,.07)
    nose=np.maximum((ax-.02)-.12*(.02-y)/.25,np.abs(y+.10)-.12)*6; H-=.5*s(nose,.12)
    mid=-.46+.42*ax**2; band=np.abs(y-mid)-.17*np.clip(1-(ax/.62)**4,0,1)               # wide grin
    ins=s(band,.012)*(ax<.60); tooth=np.abs(np.sin(ax*np.pi/.125+np.pi/2)); gap=np.abs(y-mid+.015*np.sign(np.sin(ax*50)))
    H=H*(1-ins)+ins*(.50*np.clip(tooth*1.8,0,1)*np.clip(gap/.025,0,1)*(1-.5*ax)+.02)
    crack=np.abs(x-.22-.06*np.sin(y*17)-.04*np.sin(y*41)); H-=.10*np.exp(-(crack/.014)**2)*(y>.38)
    return np.clip(H,0,1.1),s(head,.015),s(eye,.07)
SK,SKM,SKE=skull(); np.save(f"{OUT}/skull.npy",np.stack([SK,SKM]))
def skull_img(w,h,bone=(214,198,158)):
    r=lambda a: cv2.resize(a.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA).astype(float)
    H,M,E=r(SK),r(SKM),r(SKE); c=flat(w,h,bone)*np.clip(.16+1.25*np.clip(H,0,.8),.1,1.15)[...,None]; return mix(c,(24,14,10),E*.8),H,M
# ---------------------------------------------------------------- train regions
def green_plate(w,h):
    Y,X=yx(w,h); c=shade(flat(w,h,(26,74,50)),fbm(w,h,120,.28)+noise(w,h,3,3,.05)); H=np.zeros((h,w))
    m=26; H[(X<m)|(X>w-m)|(Y<m)|(Y>h-m)]=3.5; p=[(13,y) for y in range(16,h,44)]+[(w-13,y) for y in range(16,h,44)]+[(x,13) for x in range(56,w-30,44)]+[(x,h-13) for x in range(56,w-30,44)]
    H+=rivs(w,h,p,7,6); ln=(np.abs(np.abs(X-w/2)-(w/2-58))<2.5)&(np.abs(Y-h/2)<h/2-56)|(np.abs(np.abs(Y-h/2)-(h/2-58))<2.5)&(np.abs(X-w/2)<w/2-56)
    c=mix(c,(188,146,58),ln*np.clip(.9+fbm(w,h,20,.8),0,1)); s,t=streaks(w,h,.75); c=mix(c,t,s); c=mix(c,(14,14,12),np.clip((Y/h-.72)*2.3+fbm(w,h,60,.3),0,.75)); return rust(c,w,h,.18),H
def green_plain(w,h):
    c=shade(flat(w,h,(28,80,54)),fbm(w,h,90,.3)+noise(w,h,3,3,.06)); s,t=streaks(w,h,.5); return rust(mix(c,t,s),w,h,.12),fbm(w,h,30,.5)
def black_plate(w,h):
    Y,X=yx(w,h); c=shade(flat(w,h,(44,46,50)),fbm(w,h,80,.35)+noise(w,h,3,3,.08)); m=22; H=np.where((X<m)|(Y<m),3.0,0)
    H+=rivs(w,h,[(11,y) for y in range(11,h,36)]+[(x,11) for x in range(47,w,36)],7,6); s,t=streaks(w,h,.6,(70,44,26)); return rust(mix(c,t,s),w,h,.2),H
def iron(w,h): return rust(shade(flat(w,h,(40,41,44)),fbm(w,h,40,.35)+noise(w,h,3,3,.1)),w,h,.15,24),noise(w,h,4,4,.6)
def steel(w,h): return shade(flat(w,h,(150,150,148)),noise(w,h,w,2,.18)+fbm(w,h,30,.25)),noise(w,h,w,3,.5)
def brass(w,h): c=shade(flat(w,h,(196,142,52)),noise(w,h,60,4,.16)+fbm(w,h,40,.35)); return mix(c,(52,40,22),np.clip(fbm(w,h,22)*1.6-.45,0,.75)),noise(w,h,6,6,.5)
def planks(n,col,var,nail=True,gapd=5.0,wear=0.0):
    def f(w,h):                                            # boards run along u
        Y,X=yx(w,h); b=h/n; k=(Y//b).astype(int); tone=rng.random(n)[k]; g=np.zeros((h,w))
        for i in range(n): a,z=int(i*b),int((i+1)*b); g[a:z]=noise(w,z-a,w/2.5,3)*.5+noise(w,z-a,w/6,7)*.5
        c=shade(flat(w,h,col),(tone-.5)*var+g*.30); d=np.minimum(Y%b,b-Y%b); H=-gapd*np.exp(-(d/2.6)**2)+g*1.2
        for i in range(n):
            x=rng.integers(w//6,w*5//6); s=(k==i); dd=np.abs(X-x)*s+99*(~s); H-=gapd*np.exp(-(dd/2.2)**2)
            if nail: H-=rivs(w,h,[(x-10,i*b+b*.28),(x-10,i*b+b*.72),(x+10,i*b+b*.28),(x+10,i*b+b*.72)],4,3)
        if wear: c=mix(c,C(*col)*1.45,np.clip(fbm(w,h,150)*1.3,0,1)*wear)
        return mix(c,(18,12,8),np.clip(fbm(w,h,70)*1.5-.5,0,.6)),H
    return f
def wain(w,h):                                             # varnished panelling with a raised field
    c,H=planks(1,(96,44,24),.0,False,0)(w,h); Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); m=.13*w
    H=H*.6+6*np.clip((m-d)/8,0,1)+7*np.clip((d-m-18)/22,0,1); c=shade(c,-.30*np.exp(-((d-m-6)/8)**2)); gl=np.abs(d-m-9)<2.2; return mix(c,(190,142,60),gl*.75),H
def wallpaper(w,h):
    Y,X=yx(w,h); c=shade(flat(w,h,(96,34,34)),fbm(w,h,80,.3)); u=(X/64)%1-.5; v=((Y/96)+.5*((X//64)%2))%1-.5
    p=(np.abs(u)*1.6+np.abs(v)*1.1<.42)&~(np.abs(u)*1.6+np.abs(v)*1.1<.30)|(np.hypot(u*64,v*96)<8)|(np.abs(np.hypot(u*64,(np.abs(v)-.33)*96)-9)<2.5)
    c=mix(c,(176,120,66),p*.7); s,t=streaks(w,h,.8,(26,16,12)); c=mix(c,t,s); tear=np.clip(fbm(w,h,60)*6-3.3,0,1); return mix(c,(150,126,92),tear),-2.5*tear
def velvet(w,h):                                           # tufted seat
    Y,X=yx(w,h); s=64; u=(X/s)%1-.5; v=((Y/s)+.5*((X//s)%2))%1-.5; r=np.minimum(np.hypot(u,v),1); H=9*np.clip(r*1.6,0,1)**.7; c=shade(flat(w,h,(126,22,28)),fbm(w,h,40,.35)+noise(w,h,2,2,.08)-.35*(1-np.clip(r*1.9,0,1)))
    return mix(c,(190,146,66),r<.075),H
def curtain(w,h):
    Y,X=yx(w,h); f=np.sin(X/w*2*np.pi*6+.6*np.sin(Y/h*5)); c=shade(flat(w,h,(146,20,24)),f*.28+fbm(w,h,60,.2)); b=(Y>h*.90)&(Y<h*.94); c=mix(c,(206,160,70),b*.9); fr=(Y>h*.94)&(np.sin(X*.8)>0); return mix(c,(190,140,56),fr*.9),f*7
def ceiling(w,h):
    Y,X=yx(w,h); b=w/6; d=np.minimum(X%b,b-X%b); c=shade(flat(w,h,(176,158,120)),fbm(w,h,90,.22)+noise(w,h,4,60,.06)); H=-5*np.exp(-(d/3)**2); return mix(c,(54,38,24),np.clip(fbm(w,h,80)*1.8-.5,0,.8)),H
def frame_art(w,h,bg,rows,icon=None):
    c=shade(flat(w,h,bg),fbm(w,h,60,.2)); Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); ink=(34,22,18); c=mix(c,ink,((d>7)&(d<11))|((d>14)&(d<16)))
    if icon=="skull":
        s=int(w*.56); k,H,M=skull_img(s,s); x0,y0=(w-s)//2,int(h*.22); c[y0:y0+s,x0:x0+s]=mix(c[y0:y0+s,x0:x0+s],k,M)
    for y,t,size,col,f in rows:
        while font(f,size).getlength(t)>w-38: size-=1
        c=mix(c,col,text(w,h,[(w/2,y*h,t,f,size)]))
    edge=np.clip((9-d+fbm(w,h,14,7))/6,0,1); return mix(mix(c,(40,28,18),edge*.8),(70,50,30),np.clip(fbm(w,h,46)*2-.6,0,.6)),-1.5*edge
CR,IK,RD=(230,208,160),(30,20,18),(150,24,20)
posterA=lambda w,h: frame_art(w,h,(40,58,74),[(.10,"NIGHT",44,CR,"impact.ttf"),(.80,"LINE",44,CR,"impact.ttf"),(.91,"sleep tight",20,CR,"georgiab.ttf")],"skull")
posterB=lambda w,h: frame_art(w,h,CR,[(.13,"LOST",60,RD,"impact.ttf"),(.30,"one conductor",20,IK,"georgiab.ttf"),(.50,"\u263a",92,IK,"seguisym.ttf"),(.74,"last seen",20,IK,"georgiab.ttf"),(.83,"going outside",20,IK,"georgiab.ttf"),(.92,"TO LOOK",24,RD,"impact.ttf")])
posterC=lambda w,h: frame_art(w,h,(138,30,24),[(.14,"SHHH!",58,CR,"impact.ttf"),(.46,"\u266a",120,CR,"seguisym.ttf"),(.46,"\u2715",150,IK,"seguisym.ttf"),(.79,"HE HEARS",34,CR,"impact.ttf"),(.90,"running feet",20,CR,"georgiab.ttf")])
posterD=lambda w,h: frame_art(w,h,(206,186,132),[(.11,"FEED THE FIRE",30,IK,"impact.ttf"),(.42,"\u2740",130,(206,96,20),"seguisym.ttf"),(.72,"bring seeds",24,IK,"georgiab.ttf"),(.82,"or we stay",24,IK,"georgiab.ttf"),(.92,"HERE",34,RD,"impact.ttf")])
def name(txt,f,size):
    def g(w,h):
        c=shade(flat(w,h,(20,44,32)),fbm(w,h,60,.25)); m=text(w,h,[(w/2,h/2,txt,f,size)]); sh=np.roll(m,(5,5),(0,1)); c=mix(c,(6,8,6),sh); gold=shade(flat(w,h,(224,172,70)),np.linspace(.25,-.3,h)[:,None]+fbm(w,h,18,.35)); c=mix(c,gold,m)
        Y,X=yx(w,h); c=mix(c,(196,146,58),(np.abs(np.abs(Y-h/2)-(h/2-9))<2.5)*.9); chip=np.clip(fbm(w,h,16)*4-2,0,1); return mix(c,(26,30,24),chip*.8),m*2
    return g
def emblem(w,h):
    Y,X=yx(w,h); r=np.hypot(X-w/2,Y-h/2)/(w/2); c=shade(flat(w,h,(24,58,42)),fbm(w,h,40,.25)); H=np.zeros((h,w)); ring=(r>.84)&(r<.99); c=mix(c,(206,154,62),ring); H+=6*ring; c=mix(c,(20,20,20),r>=.99)
    s=int(w*.74); k,hh,M=skull_img(s,s); o=(w-s)//2; c[o:o+s,o:o+s]=mix(c[o:o+s,o:o+s],k,M); H[o:o+s,o:o+s]+=hh*M*14; return c,H
def bone(w,h): return skull_img(w,h,(222,206,166))[0]*(1+fbm(w,h,40,.22))[...,None],np.zeros((h,w))
def boneplain(w,h): c=shade(flat(w,h,(208,190,148)),fbm(w,h,40,.3)); return mix(c,(60,40,24),np.clip(fbm(w,h,24)*2-.8,0,.6)),fbm(w,h,16,1.5)
def glow(col,core=(255,244,214)):
    def f(w,h): Y,X=yx(w,h); r=np.clip(np.hypot(X-w/2,Y-h/2)/(w/2),0,1); c=mix(flat(w,h,col),core,np.clip(1-r*1.25,0,1)**.8); return c,np.zeros((h,w)),c*.98
    return f
def seed(w,h):                                             # u around (one lobe), v bottom->tip
    Y,X=yx(w,h); u=np.abs(X/w*2-1); t=1-Y/h; c=mix(flat(w,h,(255,128,14)),(255,206,60),np.clip(1-u*1.3,0,1)); c=mix(c,(206,52,6),np.clip(u*2-1.1,0,1)); vein=np.abs(u-.45-.12*np.sin(t*19+X/w*5))<.035; c=mix(c,(150,255,70),vein*.95); c=mix(c,(150,255,70),np.clip((t-.80)*6,0,1)); return c,-6*u**3,c*np.clip(.62+.38*(1-u),0,1)[...,None]
def leaf(w,h): Y,X=yx(w,h); u=np.abs(X/w*2-1); c=mix(flat(w,h,(64,190,52)),(190,255,110),(u<.07)|((np.sin((Y/h*9-u*1.6)*np.pi*2)>.93))); return c,-3*u,c*.5
def gauge(w,h):
    Y,X=yx(w,h); dx,dy=X-w/2,h/2-Y; r=np.hypot(dx,dy)/(w/2); a=np.degrees(np.arctan2(dx,dy)); c=flat(w,h,(236,224,190)); arc=(r>.62)&(r<.78); g=np.clip((a+130)/260,0,1); c=mix(c,(70,170,60),arc&(g>.66)); c=mix(c,(226,160,40),arc&(g<=.66)&(g>.33)); c=mix(c,(190,34,24),arc&(g<=.33)&(a>-130)); c=mix(c,flat(w,h,(236,224,190)),arc&(np.abs(a)>130))
    c=mix(c,(26,20,18),(r>.55)&(r<.85)&(np.abs((a+130)%32.5-0)<2.6)&(np.abs(a)<134)); c=mix(c,(26,20,18),text(w,h,[(w/2,h*.76,"SEEDS","impact.ttf",int(h*.13))])); c=mix(c,(186,136,54),r>.88); return c,6.0*(r>.88),c*.30*(r<.88)[...,None]
def plate(txt,bg,fg):
    def f(w,h): Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); c=flat(w,h,bg); size=int(h*.62)
    def f(w,h):
        Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); size=int(h*.60)
        while font("impact.ttf",size).getlength(txt)>w-44: size-=1
        c=mix(shade(flat(w,h,bg),fbm(w,h,40,.2)),fg,text(w,h,[(w/2,h/2,txt,"impact.ttf",size)])); c=mix(c,fg,(d>6)&(d<10)); c=mix(c,(50,36,24),np.clip(fbm(w,h,20)*3-1.3,0,.8)); return c,3*(d<5)+rivs(w,h,[(14,14),(w-14,14),(14,h-14),(w-14,h-14)],5,4)
    return f
def suitcase(w,h):
    Y,X=yx(w,h); c=shade(flat(w,h,(128,78,40)),fbm(w,h,40,.35)); st=(np.abs(np.abs(X-w/2)-w*.27)<11); c=mix(c,(58,32,18),st); H=4.0*st; d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); c=mix(c,(214,180,120),(np.abs(d-8)<1.4)&((X+Y)%12<7)); b=st&(np.abs(Y-h*.35)<9); return mix(c,(204,156,62),b),H+3*b
def burlap(w,h): Y,X=yx(w,h); t=np.sin(X*1.05)*np.sin(Y*1.05); c=shade(flat(w,h,(168,128,76)),t*.22+fbm(w,h,50,.3)); return mix(c,(70,46,24),np.clip(fbm(w,h,40)*2-.8,0,.7)),t*2
def patch(w,h): c,H=burlap(w,h); Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); c=c*C(.55,.75,.6); return mix(c,(226,190,120),(np.abs(d-9)<2.5)&((X+Y)%18<10)),H
def rug(w,h):                                              # runner along u
    Y,X=yx(w,h); d=np.minimum(Y,h-1-Y); c=shade(flat(w,h,(112,20,24)),fbm(w,h,60,.3)+noise(w,h,2,2,.1)); c=mix(c,(200,150,66),((d>12)&(d<19))|((d>34)&(d<38))); c=mix(c,(26,34,40),(d>19)&(d<34)); u=(X/96)%1-.5; v=(Y-h/2)/96; k=np.abs(u)+np.abs(v); c=mix(c,(206,160,80),(k<.36)&(k>.28)|(k<.12)); worn=np.clip(fbm(w,h,60)*2.4-1,0,.75); return mix(c,(92,70,50),worn),noise(w,h,3,3,1.0)
def bottle(w,h): Y,X=yx(w,h); t=1-Y/h; c=mix(flat(w,h,(28,120,58)),(130,236,120),np.clip(np.exp(-((X/w-.3)/.06)**2)+.5*np.exp(-((X/w-.72)/.03)**2),0,1)*.75); c=shade(c,fbm(w,h,30,.2)-.25*(t<.06)); return c,np.zeros((h,w)),c*.34
def label(w,h): c,H=frame_art(w,h,(222,204,156),[(.86,"DO NOT SHAKE",26,RD,"impact.ttf")]); s=int(h*.66); k,_,M=skull_img(s,s,(70,50,40)); x=(w-s)//2; c[8:8+s,x:x+s]=mix(c[8:8+s,x:x+s],k,M); return c,H,c*.16
def cork(w,h): return shade(flat(w,h,(184,132,78)),noise(w,h,5,5,.35)),noise(w,h,6,6,2)
def coal(w,h):
    Y,X=yx(w,h); p=rng.random((70,2))*[w,h]; d=np.stack([np.hypot((X-a+w/2)%w-w/2,(Y-b+h/2)%h-h/2) for a,b in p]); s=np.sort(d,0); e=s[1]-s[0]; i=d.argmin(0); return shade(flat(w,h,(30,30,34)),(rng.random(70)[i]-.4)*1.0),np.clip(e,0,10)*.9
def embers(w,h): c,H=coal(w,h); m=np.clip(1-H/6,0,1); g=mix(flat(w,h,(255,84,10)),(255,220,90),m**3); return mix(c*1.2,g,m),H,g*(m**1.2)[...,None]+C(60,10,0)
def soot(w,h): return shade(flat(w,h,(20,19,19)),fbm(w,h,30,.5)),noise(w,h,5,5,1)
def gash(w,h): Y,X=yx(w,h); return shade(flat(w,h,(176,170,160)),noise(w,h,w,3,.4)),noise(w,h,w,3,2)
# ---------------------------------------------------------------- tunnel regions
def brick(w,h):
    bh,bw=32,80; Y,X=yx(w,h); r=(Y//bh).astype(int); Xo=(X+(r%2)*bw/2)%w; k=(Xo//bw).astype(int); nx=np.minimum(Xo%bw,bw-Xo%bw); ny=np.minimum(Y%bh,bh-Y%bh); d=np.minimum(nx,ny)+noise(w,h,9,9,1.2); t=rng.random((h//bh+1,w//bw+1))
    T=t[r,k]; c=shade(flat(w,h,(98,52,42)),(T-.5)*.75+noise(w,h,5,5,.16)+fbm(w,h,120,.25)); c=mix(c,(58,56,60),(T>.82)*.6); m=np.clip((4.2-d)/2.2,0,1); c=mix(c,(66,62,56),m); H=np.clip(d,0,6)*1.2+(T-.5)*2.5+noise(w,h,6,6,.8); miss=(T<.045); c=mix(c,(26,20,18),miss*.85); H-=7*miss
    c=mix(c,(16,14,16),np.clip(fbm(w,h,260)*1.5-.2,0,.72)); s,_=streaks(w,h,.5); c=mix(c,(150,146,130),s*.35); return mix(c,(44,66,34),np.clip(fbm(w,h,90)*2.4-1.2,0,.6)),H
def rock(w,h): H=fbm(w,h,150,16)+np.abs(fbm(w,h,70,14))+noise(w,h,5,5,.8); H=H-H.min(); c=shade(flat(w,h,(78,74,78)),(H/H.max()-.5)*.8+noise(w,h,4,4,.12)); return mix(c,(44,62,38),np.clip(fbm(w,h,80)*2.2-.9,0,.6)),H
def gravel(w,h):
    Y,X=yx(w,h); H=np.zeros((h,w)); c=flat(w,h,(34,30,28))
    for q in range(1500):
        x,y,r,a=rng.random()*w,rng.random()*h,rng.uniform(8,17),rng.uniform(.65,1); x0,x1,y0,y1=int(max(0,x-18)),int(min(w,x+18)),int(max(0,y-18)),int(min(h,y+18)); u=((X[y0:y1,x0:x1]-x)/r)**2+((Y[y0:y1,x0:x1]-y)/(r*a))**2; z=np.sqrt(np.clip(1-u,0,1))*9+q*.004; m=(u<1)&(z>H[y0:y1,x0:x1]-2)
        col=C(112,104,98)*rng.uniform(.55,1.2)*C(1,rng.uniform(.92,1),rng.uniform(.85,1.02)); c[y0:y1,x0:x1][m]=(col*np.clip(1.1-.5*u,.4,1.1)[...,None])[m]; H[y0:y1,x0:x1][m]=z[m]
    return mix(c,(30,22,16),np.clip(fbm(w,h,160)*1.6-.4,0,.6)),H*.8
def rustrail(w,h): return shade(flat(w,h,(104,60,36)),fbm(w,h,40,.5)+noise(w,h,3,3,.15)),noise(w,h,4,4,1)
def ribiron(w,h):
    Y,X=yx(w,h); c=shade(flat(w,h,(62,58,58)),fbm(w,h,60,.4)); H=rivs(w,h,[(x,28) for x in range(24,w,48)]+[(x,h-28) for x in range(24,w,48)],11,10)+4*((Y<52)|(Y>h-52)); s,t=streaks(w,h,.5,(110,56,26)); return rust(mix(c,t,s),w,h,.45,50),H
def cable(w,h): return shade(flat(w,h,(26,26,28)),noise(w,h,w,4,.3)),noise(w,h,w,5,1)
def wallsign(t1,t2):
    def f(w,h): Y,X=yx(w,h); d=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); c=shade(flat(w,h,(222,178,48)),fbm(w,h,50,.2)); c=mix(c,(24,20,18),(d>8)&(d<14)); c=mix(c,(24,20,18),text(w,h,[(w/2,h*.34,t1,"impact.ttf",int(h*.36)),(w/2,h*.71,t2,"impact.ttf",int(h*.22))])); return rust(c,w,h,.42,36),3.0*(d<6),c*.05
    return f
G=dict(amb=.07)
# name: (w px, h px, metres w, metres h, painter, ambient emission)
TRAIN=dict(green_plate=(512,512,1.5,1.5,green_plate),black_plate=(512,512,1.5,1.5,black_plate),floor=(512,512,1.6,1.6,planks(8,(104,66,38),.55,wear=.5)),wain=(256,256,.75,.75,wain),
 green=(256,512,.8,1.6,green_plain),wallpaper=(256,512,.8,1.6,wallpaper),curtain=(256,512,.6,1.2,curtain),ceiling=(512,256,1.6,.8,ceiling),rug=(512,256,1.8,.9,rug),
 posterA=(192,272,.5,.7,posterA),posterB=(192,272,.5,.7,posterB),posterC=(192,272,.5,.7,posterC),posterD=(192,272,.5,.7,posterD),emblem=(256,256,.8,.8,emblem),bone=(256,256,1,1,bone),
 velvet=(256,256,.8,.8,velvet),board=(256,256,.8,.8,planks(3,(132,104,74),.5)),varnish=(256,128,.9,.45,planks(1,(104,48,24),0,False,0)),wood=(256,128,.9,.45,planks(2,(86,56,36),.4)),brass=(256,128,.6,.3,brass),
 name1=(1024,128,5.6,.7,name("BEAST  TRAIN","impact.ttf",104)),name2=(512,96,2.6,.49,name("NIGHT LINE","georgiab.ttf",64)),plate1=(256,80,.8,.25,plate("MIND THE BEAST",(150,24,20),(236,222,186))),plate2=(256,80,.8,.25,plate("FEED ME SEEDS",(28,60,44),(240,200,96))),plate3=(128,96,.4,.3,plate("13",(24,22,22),(236,190,84))),
 iron=(256,256,.8,.8,iron),steel=(128,128,.4,.4,steel),suitcase=(256,160,.75,.47,suitcase),burlap=(256,256,.5,.5,burlap),patch=(96,96,.15,.15,patch),bottle=(192,256,.5,.45,bottle),label=(160,128,.2,.16,label),cork=(64,64,.1,.1,cork),seed=(96,256,.1,.4,seed),leaf=(96,96,.1,.1,leaf),
 gauge=(192,192,.3,.3,gauge),warm=(64,64,.2,.2,glow((255,150,50))),red=(64,64,.2,.2,glow((255,24,10),(255,130,90))),eye=(128,128,.4,.4,glow((255,96,8),(255,250,200))),embers=(160,160,.6,.6,embers),coal=(160,160,.8,.8,coal),soot=(128,128,.6,.6,soot),boneplain=(128,128,.4,.4,boneplain),gash=(128,64,1,.2,gash))
TUN=dict(brick=(1280,1024,3.413,2.73,brick),rock=(512,512,2.4,2.4,rock),gravel=(640,640,2.1,2.1,gravel),sleeper=(768,160,2.6,.54,planks(2,(74,52,38),.3,False,3.0)),rib=(768,192,2.0,.5,ribiron),rust=(256,256,.8,.8,rustrail),steel=(256,64,1.0,.25,steel),cable=(128,64,.6,.3,cable),iron=(192,192,.6,.6,iron),
 sign1=(320,160,1.2,.6,wallsign("QUIET!","HE IS LISTENING")),sign2=(320,160,1.2,.6,wallsign("REFUGE","STAND STILL")),lamp=(64,64,.2,.2,glow((255,60,16),(255,190,110))),gash=(128,64,1,.2,gash),boneplain=(128,128,.4,.4,boneplain))
def pack(regs,name,S=2048):
    BC=np.zeros((S,S,3)); N=np.zeros((S,S,3))+C(127.5,127.5,255); E=np.zeros((S,S,3)); out={}; G=8; free=[(0,0,S,S)]
    for k,(w,h,mw,mh,fn) in sorted(regs.items(),key=lambda i:-max(i[1][0],i[1][1])*4096-i[1][0]*i[1][1]):
        fit=[(min(fw-w-G,fh-h-G),i) for i,(x,y,fw,fh) in enumerate(free) if fw>=w+G and fh>=h+G]
        if not fit: raise SystemExit(f"{name}: no room for {k}")
        x,y,fw,fh=free.pop(min(fit)[1]); W,Hh=w+G,h+G                      # guillotine split
        free+= [(x+W,y,fw-W,Hh),(x,y+Hh,fw,fh-Hh)] if fw-W<fh-Hh else [(x+W,y,fw-W,fh),(x,y+Hh,W,fh-Hh)]
        r=fn(w,h); c,H=r[0],r[1].astype(float); e=r[2] if len(r)>2 else None
        cav=blur(H,5)-H; c=shade(c,-np.clip(cav*.085,-.22,.6)); c=mix(c,(168,158,138),np.clip((H-blur(H,2.0))*.10-.10,0,.28)) if e is None else c
        gy,gx=np.gradient(blur(H,.6)); n=np.stack([-gx*.55,gy*.55,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
        c=np.clip(c,0,255); em=np.zeros_like(c) if e is None else np.clip(e,0,255)
        em=np.maximum(em,255*(AMB*(c/255)**2.2)**(1/2.2))                  # faint self-light so nothing goes pitch black at night
        pad=lambda a: cv2.copyMakeBorder(a,G//2,G//2,G//2,G//2,cv2.BORDER_REPLICATE); sl=(slice(y,y+h+G),slice(x,x+w+G))
        BC[sl]=pad(c); N[sl]=pad((n*.5+.5)*255); E[sl]=pad(em); x+=G//2; y+=G//2
        out[k]=[(x+1.5)/S,1-(y+h-1.5)/S,(x+w-1.5)/S,1-(y+1.5)/S,mw,mh]
    sv=lambda a,n: Image.fromarray(np.clip(a,0,255).astype("uint8")).save(f"{OUT}/T_{name}_{n}.png")
    sv(BC,"BC"); sv(E,"E"); sv(N,"Ngl"); D=N.copy(); D[...,1]=255-D[...,1]; sv(D,"N"); return out          # N = DirectX green for Unreal, Ngl = Blender preview
AMB=.06
json.dump({"Train":pack(TRAIN,"Train"),"Tunnel":pack(TUN,"Tunnel")},open(f"{OUT}/regions.json","w"))
s=Image.new("RGB",(2048,1024)); s.paste(Image.open(f"{OUT}/T_Train_BC.png").resize((1024,1024)),(0,0)); s.paste(Image.open(f"{OUT}/T_Tunnel_BC.png").resize((1024,1024)),(1024,0)); s.save(f"{OUT}/sheet.png"); print("ok")
