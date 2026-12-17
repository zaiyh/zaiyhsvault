# Haunted night express: car, engine + tender, tunnel, track, seed props. blender.exe -b -P train_mesh.py -- <abs out_train> [render[:car,engine..]] [noexport]
# Metres, +X = travel direction, Z up, rail top = z 0. Run train_art.py first.
import os, sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from train_kit import *
REN=next((a for a in A[1:] if a.startswith("render")),None)
# ================================================================ shared train parts
def wheel(b,x,y,rad,sy,spokes=0,hub="iron"):               # sy = outward side
    with b.at(T(x,y,rad),R(-90*sy,"X")):
        b.lathe([(rad*.80,-.06),(rad,-.06),(rad,.05),(rad*.82,.06),(rad*.80,-.06)],"steel",24 if spokes else 18,tu=6); b.lathe([(rad*1.06,-.085),(rad*1.06,-.06),(rad*.8,-.06),(rad*.8,-.085),(rad*1.06,-.085)],"iron",24 if spokes else 18)
        if spokes:
            for i in range(spokes):
                with b.at(R(360/spokes*i,"Z")): b.box(.06,rad*.82,-.028,.028,-.03,.03,"green",faces="yYzZ")
        else: b.lathe([(.06,-.05),(rad*.82,-.05),(rad*.82,.0),(rad*.45,.03),(.1,.0)],"iron",20)
        b.lathe([(.12,-.08),(.12,.07),(.05,.10),(.0,.10)],hub,12)
def bogie(b,x,wb=1.9,rad=.42):
    for sy in (-1,1):
        for dx in (-wb/2,wb/2):
            wheel(b,x+dx,sy*.78,rad,sy); b.box(x+dx-.12,x+dx+.12,sy*1.0-.10,sy*1.0+.10,rad-.14,rad+.16,"iron",b=.03); b.cyl((x+dx,sy*1.1,rad),(x+dx,sy*1.16,rad),.08,"brass",n=10)
            with b.at(T(x+dx,sy*1.0,rad+.16)): [b.lathe([(.07,z),(.095,z+.02),(.07,z+.04)],"steel",7) for z in (0,.05,.10)]
        P=[(-wb/2-.3,.62),(-wb/2-.1,.42),(-.45,.42),(-.3,.26),(.3,.26),(.45,.42),(wb/2+.1,.42),(wb/2+.3,.62),(wb/2+.3,.74),(-wb/2-.3,.74)]
        with b.at(T(x,1.06 if sy>0 else -1.0,0),R(90,"X")): b.prism(P,.06,"black_plate")
        b.rivets((x-wb/2-.2,sy*1.062,.69),(x+wb/2+.2,sy*1.062,.69),.16,(0,sy,0),"steel",.016)
        for k in range(5): b.box(x-.42+.07*k,x+.42-.07*k,sy*1.11-.05,sy*1.11+.05,.30+.045*k,.335+.045*k,"steel",b=.008)      # leaf spring
        for s in (-1,1): b.box(x+s*(wb/2+.18),x+s*(wb/2+.26),sy*.95-.04,sy*.95+.04,.2,.45,"wood")                        # brake blocks
    for dx in (-wb/2,wb/2): b.cyl((x+dx,-.9,rad),(x+dx,.9,rad),.07,"iron",n=8)
    b.box(x-.2,x+.2,-1.0,1.0,.5,.82,"iron",b=.03)
def coupler(b,x,d):                                        # d=+1 front, -1 rear
    b.box(x,x+d*.28,-.10,.10,.80,.98,"iron",b=.03); b.box(x+d*.2,x+d*.36,-.17,.17,.74,1.04,"steel",b=.05)
    for y in (-.95,.95): b.cyl((x,y,.92),(x+d*.22,y,.92),.07,"iron",n=10); b.cyl((x+d*.22,y,.92),(x+d*.28,y,.92),.19,"steel",n=16)
    b.tube([(x+d*.03,-.40,.80),(x+d*.1,-.38,.62),(x+d*.2,-.36,.52),(x+d*.3,-.34,.60)],.025,"steel",6)
def lampw(b,n=10):                                         # wall lamp, back plate at local origin, sticking out along +X
    b.cyl((0,0,0),(.025,0,0),.075,"brass",n=12); b.tube([(.02,0,0),(.10,0,-.03),(.15,0,.02),(.15,0,.06)],.014,"brass",5)
    with b.at(T(.15,0,.05)): b.lathe([(.03,0),(.055,.02),(.05,.035)],"brass",n); b.lathe([(.04,.03),(.075,.09),(.07,.15),(.035,.20),(.0,.205)],"warm",n,tu=1,tv=1); b.lathe([(.05,.195),(.03,.23),(.012,.26),(0,.27)],"brass",n)
def lantern(b,k=1.0,glow="warm"):                          # standing on local origin
    with b.at(S(k)):
        b.lathe([(0,0),(.10,0),(.10,.03),(.07,.05)],"brass",12); b.lathe([(.07,.05),(.085,.12),(.07,.2),(.06,.21)],glow,12,tu=1,tv=1); b.lathe([(.06,.205),(.08,.205),(.08,.22),(.04,.27),(.03,.30),(0,.30)],"brass",12)
        for a in range(4): q=a*pi/2; b.tube([(.095*math.cos(q),.095*math.sin(q),.03),(.1*math.cos(q),.1*math.sin(q),.12),(.078*math.cos(q),.078*math.sin(q),.21)],.007,"iron",4)
        b.tube([(0,-.09,.2),(0,-.08,.34),(0,0,.40),(0,.08,.34),(0,.09,.2)],.007,"iron",4)
def case(b,w,d,h):
    b.box(-w/2,w/2,-d/2,d/2,0,h,"suitcase",b=.025,fit="yYZ")
    for s in (-1,1): b.tube([(-.09,s*d/2,h*.6),(-.07,s*(d/2+.045),h*.6+.02),(.07,s*(d/2+.045),h*.6+.02),(.09,s*d/2,h*.6)],.012,"wood",5)
# ================================================================ passenger car
DOOR,FL,WI,WO,HT=.8,1.10,1.50,1.60,3.72                    # half door width, floor, inner/outer half width, wall top
WIN=[(-4.95,-3.95),(-3.65,-2.65),(-2.35,-1.35),(1.35,2.35),(2.70,3.70),(4.05,5.05),(5.40,6.40)]; SILL,HEAD=2.02,3.16
X0,XC,X1=-7.0,-5.5,6.85                                    # balcony end, rear cabin wall, front wall
def car_wall(b,sy):
    yo,yi=sy*WO,sy*WI; out,inn=("Y","y") if sy>0 else ("y","Y")
    def seg(x0,x1,z0,z1,ro,ri,fx="",fit=""): b.box(x0,x1,yo,yi,z0,z1,ro,faces=out+inn+fx,alt={inn:ri,"x":"varnish","X":"varnish","z":"varnish","Z":"varnish"},fit=fit)
    trim=lambda x0,x1,y,d,z0,z1,r,bv=.01,**k: b.box(x0,x1,y,y+d,z0,z1,r,b=bv,**k)          # moulding growing from the wall plane y by d
    sides=((XC,-DOOR-.12,WIN[:3]),(DOOR+.12,X1,WIN[3:]))
    for x0,x1,ws in sides:
        n=round((x1-x0)/1.5); w=(x1-x0)/n; seg(x0,x1,FL,SILL-.06,"green_plate","wain",fit=out+inn)
        for i in range(n+1): x=min(x1-.05,max(x0+.05,x0+w*i)); b.box(x-.045,x+.045,yo,yo+sy*.025,FL,SILL-.1,"black_plate"); b.rivets((x,yo+sy*.025,FL+.08),(x,yo+sy*.025,SILL-.2),.12,(0,sy,0),"brass",.015)
        e=[x0]+[q for wn in ws for q in wn]+[x1]
        for i in range(0,len(e),2): seg(e[i],e[i+1],SILL-.06,HEAD+.06,"green","wallpaper",fx=("X" if i<len(e)-2 else "")+("x" if i else ""))
        for p,q in ws: seg(p,q,SILL-.06,SILL,"green","varnish",fx="Z"); seg(p,q,HEAD,HEAD+.06,"green","varnish",fx="z")
        seg(x0,x1,HEAD+.06,HT,"green","varnish")
        a,c=(XC,-DOOR-.14) if x0<0 else (DOOR+.14,X1)
        trim(a,c,yo,sy*.045,SILL-.09,SILL-.03,"brass"); trim(a,c,yo,sy*.04,HEAD+.08,HEAD+.13,"brass"); trim(a,c,yi,-sy*.035,SILL-.11,SILL-.05,"varnish"); trim(a,c,yi,-sy*.03,FL,FL+.14,"varnish")
    seg(-DOOR-.12,-DOOR,FL,HT,"black_plate","varnish",fx="X"); seg(DOOR,DOOR+.12,FL,HT,"black_plate","varnish",fx="x"); seg(-DOOR,DOOR,FL+2.3,HT,"green","varnish",fx="z"); trim(XC,X1,yo,sy*.10,HT-.03,HT+.06,"black_plate")
    for s in (-1,1):                                       # brass door frame, grab rails, lamps
        trim(s*(DOOR+.005),s*(DOOR+.07),yo,sy*.05,FL,FL+2.37,"brass"); trim(s*(DOOR+.005),s*(DOOR+.07),yi,-sy*.04,FL,FL+2.37,"varnish"); b.tube([(s*(DOOR+.17),yo,1.5),(s*(DOOR+.17),yo+sy*.10,1.54),(s*(DOOR+.17),yo+sy*.10,2.65),(s*(DOOR+.17),yo,2.69)],.02,"brass",8)
        with b.at(T(s*1.12,yo,2.9),R(90*sy,"Z")): lampw(b)
    trim(-DOOR-.07,DOOR+.07,yo,sy*.05,FL+2.302,FL+2.37,"brass"); trim(-DOOR-.07,DOOR+.07,yi,-sy*.04,FL+2.302,FL+2.37,"varnish"); trim(-.45,.45,yo,sy*.05,FL+2.385,HT-.04,"plate1",.006,fit=out); trim(-.4,.4,yi,-sy*.03,FL+2.385,HT-.04,"plate1",.006,fit=inn)
    for i,(p,q) in enumerate(WIN):                         # window frames, bars, curtains
        for y,d,r in ((yo-sy*.02,sy*.055,"brass"),(yi+sy*.02,-sy*.05,"varnish")):
            for z0,z1 in ((SILL-.05,SILL+.02),(HEAD-.02,HEAD+.05)): trim(p-.05,q+.05,y,d,z0,z1,r)
            for x0,x1 in ((p-.05,p+.02),(q-.02,q+.05)): trim(x0,x1,y,d,SILL+.02,HEAD-.02,r)
        ym=sy*1.55; b.box(p,q,ym-.015,ym+.015,2.84,2.875,"varnish")
        if i%2: b.box((p+q)/2-.015,(p+q)/2+.015,ym-.015,ym+.015,2.875,HEAD,"varnish")
        if (sy,i)==(1,4):                                  # the boarded-up window
            for z,an in ((2.12,4),(2.40,-6),(2.66,3),(2.95,-9)):
                with b.at(T((p+q)/2,yo+sy*.06,z),R(an,"Y")): b.box(-.68,.68,-.02,.02,-.11,.11,"board",b=.008); [b.dome((x,.021*sy,dz),(0,sy,0),.016,"steel") for x in (-.6,.6) for dz in (-.05,.05)]
            continue
        yc=yi-sy*.09; b.cyl((p-.12,yc,HEAD+.06),(q+.12,yc,HEAD+.06),.016,"brass",n=8)
        for s in (-1,1):
            torn=(i*3+(sy>0)*2+(s>0))%7==0; b.dome((p-.12 if s<0 else q+.12,yc,HEAD+.06),(s,0,0),.03,"brass",8,1.2); z1=SILL-.12+(.45 if torn else 0); x0=p-.10 if s<0 else q+.10; n=9; rows=((z1,.22),(2.28,.18),(2.45,.13),(2.72,.27),(HEAD+.05,.30))
            P=[[(x0-s*k/n*w,yc+.030*math.sin(k*pi/1.5),z-(.14*abs(math.sin(k*1.9)) if torn and z==z1 else 0)) for z,w in rows] for k in range(n+1)]; U,W=[k/n for k in range(n+1)],[0,.16,.32,.6,1]
            b.surf(P,U,W,"curtain",True); b.surf([[(x,y+.002*s,z) for x,y,z in r] for r in P[::-1]],U,W,"curtain",True); b.box(x0+s*.02,x0-s*.14,yc-.04,yc+.04,2.435,2.47,"brass")
    for x in (-5.22,-3.8,-2.5,-1.12,1.12,2.52,3.87,5.22):
        with b.at(T(x,yi,2.72),R(-90*sy,"Z")): lampw(b,8)
    for x0,x1 in ((-5.42,-1.0),(1.0,5.3)):                 # luggage racks
        for k in range(4): b.tube([(x0,yi-sy*(.06+.13*k),3.34),(x1,yi-sy*(.06+.13*k),3.34)],.012,"brass",5)
        b.tube([(x0,yi-sy*.47,3.42),(x1,yi-sy*.47,3.42)],.014,"brass",6)
        for k in range(5): x=x0+.04+(x1-x0-.08)*k/4; b.tube([(x,yi,3.10),(x,yi-sy*.30,3.30),(x,yi-sy*.47,3.34),(x,yi-sy*.47,3.43)],.014,"iron",5)
    yA,yB,dr=1.66,3.70,FL+.20; sl=math.atan2(dr,yB-yA); L=math.hypot(dr,yB-yA)          # ramp down to 20 cm below the rail top: 32.5 degrees, 2.1 m wide, cleats only 1.4 cm high
    with b.at(T(0,sy*yA,FL),R(90*sy,"Z"),R(math.degrees(sl),"Y")):
        b.box(0,L,-1.05,1.05,-.07,0,"floor",b=.01)
        for k in range(1,9): b.box(L*k/9-.025,L*k/9+.025,-.98,.98,0,.014,"steel")
        for s in (-1,1): b.box(0,L,s*1.05,s*1.12,-.14,.05,"black_plate",b=.012); b.rivets((.1,s*1.085,.05),(L-.1,s*1.085,.05),.2,(0,0,1),"brass",.016)
    b.box(-.8,.8,sy*1.48,sy*1.68,FL,FL+.012,"steel")
    for s in (-1,1): b.tube([(s*1.085,sy*1.62,1.95),(s*1.085,sy*2.3,1.55),(s*1.085,sy*2.36,.68)],.02,"brass",8)
    trim(-4.95,-1.5,yo,sy*.03,3.275,3.67,"name1",.006,fit=out); trim(3.0,5.1,yo,sy*.03,3.275,3.67,"name2",.006,fit=out)
def bench(b,x,d,sy,hole):
    with b.at(T(x,sy*1.075,FL),R(0 if d>0 else 180,"Z")):
        for y in (-.36,.36): b.box(.06,.5,y-.02,y+.02,.03,.36,"iron",b=.01); b.box(.04,.54,y-.035,y+.035,0,.03,"iron")
        b.box(.0,.56,-.415,.415,.34,.40,"varnish",b=.012); b.box(.08,.57,-.40,.40,.40,.50,"velvet",b=.035)
        with b.at(T(.05,0,.40),R(-4,"Y")): b.box(-.045,.0,-.415,.415,0,.72,"varnish",b=.012,alt={"x":"wain"},fit="x"); b.box(.0,.07,-.385,.385,.08,.64,"velvet",b=.03); b.cyl((-.02,-.415,.74),(-.02,.415,.74),.04,"brass",n=8)
        s=-1 if (sy>0)==(d>0) else 1; b.box(.03,.50,s*.415-.03,s*.415+.03,.40,.46,"varnish"); b.box(.05,.52,s*.415-.035,s*.415+.035,.62,.67,"varnish",b=.015); b.cyl((.48,s*.415,.45),(.48,s*.415,.63),.018,"brass",n=8,caps="")
        if hole: b.gash((.095,-.2,1.0),(0,.35,-1),(1,0,0),.40,3,.09,.022)
def car():
    b=B("Train")
    b.box(X0,X1,-WO,WO,.86,FL-.03,"black_plate",faces="xXz"); b.box(X0,X1,-WI,WI,FL-.04,FL,"floor",faces="Z"); b.box(XC,X1-.1,-.42,.42,FL,FL+.012,"rug",faces="xXyYZ",fit="Z")
    for sy in (-1,1):
        b.box(X0,X1,sy*1.5,sy*1.66,.84,FL,"black_plate",alt={"Z":"steel"}); [b.rivets((X0+.08,sy*1.661,z),(X1-.08,sy*1.661,z),.30,(0,sy,0)) for z in (1.04,.90)]
        b.tube([(-3.4,sy*1.3,.86),(-2.2,sy*1.3,.42),(2.2,sy*1.3,.42),(3.4,sy*1.3,.86)],.028,"steel",6); [b.box(x-.05,x+.05,sy*1.3-.05,sy*1.3+.05,.40,.86,"iron") for x in (-2.2,2.2)]      # truss rod
    b.box(-2.0,-.95,-1.2,-.35,.34,.84,"black_plate",b=.03); b.box(1.0,2.0,.35,1.2,.34,.84,"wood",b=.03); b.cyl((1.0,-.75,.6),(2.6,-.75,.6),.23,"iron",n=16); b.cyl((-2.6,.75,.6),(-1.0,.75,.6),.2,"green",n=16,lg=True)
    for x in (1.2,2.4): b.cyl((x-.03,-.75,.6),(x+.03,-.75,.6),.245,"brass",n=16)
    bogie(b,-4.75); bogie(b,4.75); coupler(b,X0,-1); coupler(b,X1,1)
    for sy in (1,-1): car_wall(b,sy)
    b.gash((2.6,1.604,1.92),(.55,0,-.8),(0,1,0),.95,4,.14,.04); b.gash((-2.9,-1.604,1.95),(-.5,0,-.8),(0,-1,0),.95,4,.14,.04); b.gash((-4.6,1.604,1.90),(.35,0,-.8),(0,1,0),.8,3,.13,.035); b.gash((4.4,-1.604,1.9),(.3,0,-.8),(0,-1,0),.85,4,.12,.035); b.gash((5.6,-1.465,1.85),(.5,0,-.7),(0,1,0),.6,3,.1,.028)
    for x,y in ((1.66,1),(6.11,1),(-2.45,-1)):
        with b.at(T(x,y*1.605,1.56),R(90*y,"Z"),S(.34)): b.cyl((0,0,0),(.06,0,0),1,"brass",n=28,cr="emblem",cfit=True)
    # ---- arched roof, inside and out, over the balcony too
    N=16; th=[math.radians(-62+124*k/N) for k in range(N+1)]; s62,c62=math.sin(th[-1]),math.cos(th[-1]); arc=lambda w,h: [(w*math.sin(t)/s62,HT-.02+h*(math.cos(t)-c62)/(1-c62)) for t in th]
    ro,ri=arc(1.78,.52),arc(WI,.42); nx=10; xs=[X0-.15+(X1-X0+.30)*i/nx for i in range(nx+1)]; U=[float(i) for i in range(nx+1)]
    b.surf([[(x,*p) for p in ro] for x in xs],U,[k*2/N for k in range(N+1)],"black_plate",True); b.surf([[(x,*p) for p in ri] for x in xs[::-1]],U,[k*4/N for k in range(N+1)],"ceiling",True)
    for x,f in ((xs[0],1),(xs[-1],-1)): [b.poly([(x,*ro[k]),(x,*ro[k+1]),(x,*ri[k+1]),(x,*ri[k])][::f],"brass") for k in range(N)]
    for sy in (-1,1): b.box(xs[0],xs[-1],sy*1.5,sy*1.78,HT-.06,HT-.02,"black_plate",faces="xXyYz")
    for x in (-5.45,-4.1,-2.45,-1.0,1.0,2.5,3.9,5.3,6.8): b.tube([(x,y*.995,z-.015) for y,z in ri[::2]],.035,"varnish",5,False)
    for i in range(1,nx): b.tube([(xs[i],y,z+.004) for y,z in ro],.018,"iron",4,False)
    for x in (-4.2,-1.6,1.6,4.2):                           # roof vents
        with b.at(T(x,0,4.16)): b.lathe([(.16,0),(.14,.08),(.10,.12),(.10,.2)],"iron",8); b.lathe([(.10,.17),(.22,.17),(.22,.21),(.12,.30),(0,.33)],"iron",12)
    with b.at(T(6.1,1.02,3.95)): b.lathe([(.10,0),(.085,.05),(.085,.5),(.12,.5),(.12,.54)],"soot",12); b.lathe([(0,.62),(.17,.62),(.05,.70),(0,.70)],"iron",12); [b.box(-.01,.01,s*.09-.01,s*.09+.01,.5,.64,"iron") for s in (-1,1)]
    for x in (-4.6,-1.8,2.0,4.6):                           # hanging ceiling lamps
        with b.at(T(x,0,3.74)): b.cyl((0,0,0),(0,0,.40),.012,"brass",n=6); b.lathe([(.0,-.07),(.07,-.05),(.085,.0),(.05,.03)],"warm",12,tu=1,tv=1); b.lathe([(.19,.0),(.185,.02),(.06,.09),(.02,.13),(.0,.13)],"brass",14); b.lathe([(.05,.085),(.18,.016),(.185,.0)][::-1],"boneplain",14); b.lathe([(.05,.085),(.18,.016),(.188,.0)],"boneplain",14)
    # ---- rear cabin end (2 m wide opening) and balcony
    for sy in (-1,1):
        b.box(XC-.05,XC+.05,sy*1.02,sy*1.5,FL,HT+.2,"varnish",faces="xXyY",alt={"x":"green"})
        for x,f in ((XC-.07,"x"),(XC+.05,"X")): b.box(x,x+.02,sy*1.12,sy*1.42,FL+.15,FL+.95,"wain",fit=f)
        b.box(XC+.05,XC+.065,sy*1.28-.19,sy*1.28+.19,2.25,2.78,"posterC" if sy>0 else "posterA",fit="X"); b.box(XC-.07,XC+.07,sy*1.0,sy*1.07,FL,FL+2.44,"brass",b=.012)
        with b.at(T(XC-.05,sy*1.27,2.55),R(180,"Z")): lampw(b)
    b.box(XC-.05,XC+.05,-1.02,1.02,FL+2.5,4.12,"varnish",faces="xXz"); b.box(XC-.07,XC+.07,-1.07,1.07,FL+2.44,FL+2.5,"brass",b=.012); b.box(XC-.08,XC-.05,-.62,.62,3.66,3.90,"name2",fit="x"); b.box(XC+.05,XC+.08,-.42,.42,3.66,3.92,"plate1",fit="X")
    Z=FL+1.05; xb=X0+.06; b.tube([(XC-.05,1.52,Z),(xb+.06,1.52,Z),(xb,1.46,Z),(xb,-1.46,Z),(xb+.06,-1.52,Z),(XC-.05,-1.52,Z)],.032,"brass",8); b.tube([(XC-.05,1.52,FL+.14),(xb,1.52,FL+.14),(xb,-1.52,FL+.14),(XC-.05,-1.52,FL+.14)],.02,"iron",6); b.tube([(xb,1.5,Z-.2),(xb,-1.5,Z-.2)],.016,"brass",6)
    for k in range(17):
        y=-1.44+2.88*k/16
        if abs(y)>.33: b.cyl((xb,y,FL),(xb,y,Z),.014 if k%4 else .026,"iron",n=6,caps=""); b.dome((xb,y,Z-.2),(-1,0,0),.03,"brass",6)
    for sy in (-1,1):
        for k in range(6): b.cyl((X0+.2+.24*k,sy*1.52,FL),(X0+.2+.24*k,sy*1.52,Z),.014,"iron",n=6,caps="")
        b.cyl((X0+.1,sy*1.48,FL),(X0+.1,sy*1.48,HT+.02),.04,"iron",n=10,caps="")
        for z in (FL+.02,Z+.05,HT-.25):
            with b.at(T(X0+.1,sy*1.48,z)): b.lathe([(.04,0),(.07,.03),(.07,.06),(.04,.09)],"brass",10)
        b.tube([(X0+.1,sy*1.48,HT-.35),(X0+.1,sy*1.30,HT-.12),(X0+.1,sy*1.0,HT+.02)],.02,"brass",6)
        with b.at(T(X0+.02,sy*1.25,1.78),R(180,"Z")): b.cyl((-.05,0,0),(.05,0,0),.12,"brass",n=16); b.cyl((.05,0,0),(.075,0,0),.10,"brass",n=16,cr="red",cfit=True)
    with b.at(T(X0+.04,0,FL+.56),R(180,"Z")): b.cyl((-.02,0,0),(.03,0,0),.34,"brass",n=28,cr="green"); b.cyl((-.02,0,0),(-.03,0,0),.335,"brass",n=28,cr="emblem",cfit=True)
    with b.at(T(X0,0,FL+.56),R(180,"Z"),S(.16,.29,.29)): b.skull(30,.9)
    with b.at(T(-6.62,-1.12,FL)): b.lathe([(.16,0),(.19,.3),(.2,.42),(.18,.42),(.17,.36),(0,.36)],"wood",14); [b.lathe([(r,z),(r+.008,z+.02),(r,z+.04)],"brass",14) for r,z in ((.172,.07),(.192,.28))]; b.lathe([(.17,.36),(0,.40)],"coal",10)
    with b.at(T(-6.6,1.1,FL)): lantern(b,1.15)
    # ---- front wall with a closed door
    b.box(X1-.1,X1,-WO,WO,FL,HT,"black_plate",faces="xX",alt={"x":"wallpaper"}); b.box(X1-.1,X1,-1.2,1.2,HT,4.02,"varnish",faces="xX"); b.box(X1-.13,X1-.1,-1.5,1.5,FL,FL+.92,"wain",faces="xZ",fit="x")
    for x,d in ((X1-.12,-1),(X1,1)):
        b.box(x,x+d*.04,-.5,.5,FL,FL+2.25,"varnish",b=.01); b.box(x,x+d*.06,-.55,.55,FL+2.2,FL+2.28,"brass",b=.01); [b.box(x,x+d*.06,s*.5,s*.56,FL,FL+2.25,"brass",b=.01) for s in (-1,1)]
    with b.at(T(X1-.16,0,FL+1.5),R(180,"Z")): b.cyl((0,0,0),(.02,0,0),.23,"brass",n=24,cr="emblem",cfit=True); b.dome((.0,.40,-.45),(1,0,0),.045,"brass",8,1.3)
    b.box(X1-.175,X1-.15,-.36,.36,FL+.2,FL+.95,"wain",fit="x"); b.box(X1-.12,X1-.1,-1.28,-.78,2.2,2.9,"posterD",fit="x"); b.box(X1-.12,X1-.1,-.4,.4,3.42,3.66,"plate2",fit="x")
    for sy in (-1,1):
        for i,(x,d) in enumerate(((-5.32,1),(-3.32,-1),(-3.20,1),(-1.12,-1),(1.12,1),(3.12,-1),(3.24,1),(5.2,-1))): bench(b,x,d,sy,(i,sy) in ((2,1),(5,-1)))
        for x0 in (-1.06,1.0):                              # draught screens either side of the door lobby
            b.box(x0,x0+.06,sy*.68,sy*1.5,FL,FL+1.5,"varnish",b=.01,alt={"x":"wain","X":"wain"},fit="xX"); b.box(x0-.01,x0+.07,sy*.66,sy*.72,FL,FL+1.6,"brass",b=.012); b.box(x0-.01,x0+.07,sy*.72,sy*1.5,FL+1.5,FL+1.55,"brass",b=.012)
    for y,p,q in ((.98+.1,"posterB","posterA"),(-1.08,"posterC","posterD")): b.box(.988,1.0,y-.25,y+.25,FL+.62,FL+1.32,p,fit="x"); b.box(-1.0,-.988,y-.25,y+.25,FL+.62,FL+1.32,q,fit="X")
    for x,y in ((-4.3,-1),(4.2,1)):                         # window tables with lantern and cards
        b.box(x-.28,x+.28,y*.95,y*1.5,FL+.70,FL+.745,"varnish",b=.012); b.box(x-.29,x+.29,y*.94,y*.96,FL+.69,FL+.75,"brass"); b.cyl((x,y*1.08,FL),(x,y*1.08,FL+.7),.03,"iron",n=8)
        with b.at(T(x+.1,y*1.3,FL+.745)): lantern(b,.8)
        for k in range(5):
            with b.at(T(x-.12+.05*k,y*(1.05+.04*(k%3)),FL+.747+.002*k),R(37*k,"Z")): b.box(-.03,.03,-.045,.045,0,.002,"posterB",fit="Z")
    with b.at(T(6.1,1.02,FL)):                              # stove corner
        b.box(-.38,.38,-.38,.38,0,.03,"steel"); [b.box(x-.03,x+.03,y-.03,y+.03,.03,.16,"iron") for x in (-.2,.2) for y in (-.2,.2)]
        b.lathe([(.0,.14),(.20,.14),(.28,.18),(.30,.30),(.27,.62),(.30,.70),(.31,.74),(.20,.80),(.09,.84),(.085,1.0)],"iron",18); b.lathe([(.295,.28),(.325,.30),(.295,.32)],"brass",18); b.lathe([(.30,.69),(.335,.715),(.30,.74)],"brass",18); b.cyl((0,0,.95),(0,0,3.0),.085,"soot",n=12,caps=""); [b.cyl((0,0,z),(0,0,z+.05),.1,"iron",n=12) for z in (1.5,2.3)]
        with b.at(R(-135,"Z")): b.box(.22,.315,-.14,.14,.36,.60,"iron",b=.02); b.box(.315,.325,-.10,.10,.40,.56,"embers",fit="X"); [b.box(.325,.34,y-.008,y+.008,.39,.57,"iron") for y in (-.07,-.035,0,.035,.07)]; b.dome((.315,.12,.48),(1,0,0),.025,"brass")
        with b.at(T(-.14,-.1,.80)): b.lathe([(.08,0),(.10,.03),(.09,.12),(.04,.15),(0,.16)],"brass",12)
        with b.at(T(-.48,.28,0)): b.lathe([(.13,0),(.16,.26),(.15,.26),(.13,.2),(0,.24)],"iron",12); b.lathe([(.13,.20),(0,.27)],"coal",10)
    for x,y,z,a,k in ((6.2,-1.05,0,4,(.78,.5,.34)),(6.22,-1.08,.34,-9,(.62,.42,.28)),(6.15,-1.02,.62,12,(.5,.34,.2)),(5.55,-1.22,0,86,(.55,.2,.4))):
        with b.at(T(x,y,FL+z),R(a,"Z")): case(b,*k)
    for x,y,a,k in ((-4.6,1.25,3,(.75,.4,.24)),(-2.9,1.24,-5,(.55,.38,.22)),(-3.9,-1.24,2,(.6,.4,.24)),(-1.6,-1.25,8,(.7,.36,.2)),(1.7,1.24,-4,(.66,.4,.24)),(3.9,1.25,6,(.8,.4,.22)),(2.3,-1.24,3,(.55,.4,.24)),(4.6,-1.25,-7,(.7,.38,.24))):
        with b.at(T(x,y,3.355),R(a,"Z")): case(b,*k)
    for x,y in ((-3.6,1.2),(-2.8,-1.2),(3.1,1.2)):
        with b.at(T(x,y,3.355)): b.lathe([(0,0),(.16,0),(.16,.16),(.17,.16),(.17,.21),(0,.22)],"velvet",14)       # hat boxes
    b.tube([(-5.4,.72,3.92),(-2,.72,3.88),(0,.72,3.91),(3,.72,3.88),(6.6,.72,3.92)],.008,"velvet",4)              # emergency cord
    return b.finish("SM_Train_Car")
# ================================================================ engine + tender
def engine():
    b=B("Train"); cz=2.30; aa=math.radians(-50); cx_,cz_=.36*math.cos(aa),.78+.36*math.sin(aa)
    b.box(-2.1,5.6,-.62,.62,.95,1.2,"iron")
    for sy in (-1,1):
        b.box(-2.1,5.6,sy*.62,sy*.70,.62,1.25,"black_plate"); b.box(.2,4.1,sy*.85,sy*1.5,1.72,1.78,"black_plate",alt={"Z":"steel"}); b.box(.2,4.1,sy*1.48,sy*1.54,1.64,1.80,"green",b=.012); b.box(.2,4.1,sy*1.54,sy*1.555,1.70,1.74,"brass"); b.rivets((.3,sy*1.54,1.67),(4.0,sy*1.54,1.67),.18,(0,sy,0),"brass",.014)
        b.tube([(4.1,sy*1.5,1.74),(4.7,sy*1.5,1.35),(5.5,sy*1.5,1.28)],.045,"brass",6); b.tube([(.3,sy*1.22,2.85),(5.1,sy*1.22,2.85)],.025,"brass",8); [b.tube([(x,sy*.8,2.85),(x,sy*1.22,2.85)],.018,"brass",5) for x in (.6,1.7,2.8,3.9,5.0)]
        for x in (.05,1.75,3.45):                           # drivers: spokes, counterweight, crank pin, splasher
            wheel(b,x,sy*.80,.78,sy,12,"brass"); b.cyl((x,0,.78),(x,sy*.8,.78),.08,"iron",n=8,caps=""); b.cyl((x+cx_,sy*.8,cz_),(x+cx_,sy*1.16,cz_),.07,"steel",n=10)
            with b.at(T(x,.90 if sy>0 else -.85,.78),R(90,"X")): c=lambda r,t:(r*math.cos(math.radians(t)),r*math.sin(math.radians(t))); b.prism([c(.64,t) for t in (95,112,130,148,165)]+[c(.40,t) for t in (165,130,95)],.05,"black_plate")
            b.tube([(x+.86*math.cos(t),sy*.8,.78+.86*math.sin(t)) for t in [math.radians(20+14*k) for k in range(11)]],.035,"black_plate",5)
        b.box(.05+cx_-.12,3.45+cx_+.12,sy*1.0,sy*1.05,cz_-.06,cz_+.06,"steel",b=.015); b.tube([(1.75+cx_,sy*1.11,cz_),(4.35,sy*1.11,.92)],.05,"steel",6); b.tube([(4.2,sy*1.11,.92),(4.75,sy*1.11,.92)],.035,"brass",8)
        b.cyl((4.6,sy*1.12,.92),(5.45,sy*1.12,.92),.30,"black_plate",n=20,lg=True); b.cyl((4.62,sy*1.06,1.34),(5.4,sy*1.06,1.34),.17,"green",n=14,lg=True)
        for x in (4.6,5.40): b.cyl((x-.03,sy*1.12,.92),(x+.05,sy*1.12,.92),.33,"brass",n=20); [b.dome((x+.05,sy*1.12+.27*math.cos(q*pi/4),.92+.27*math.sin(q*pi/4)),(1,0,0),.022,"iron") for q in range(8)]
        b.tube([(4.9,sy*.75,2.0),(4.95,sy*1.05,1.75),(4.95,sy*1.08,1.5)],.09,"iron",10); [wheel(b,x,sy*.74,.40,sy) for x in (4.35,5.2)]
        b.tube([(.35,sy*1.02,2.55),(1.4,sy*1.06,2.5),(1.5,sy*1.07,2.1),(2.9,sy*1.07,2.05),(3.0,sy*1.05,1.8)],.035,"brass",6); b.tube([(3.1,sy*.2,3.4),(3.05,sy*.75,3.02),(3.0,sy*1.02,2.4),(2.65,sy*1.0,1.78)],.028,"steel",6); b.cyl((1.0,sy*1.2,2.02),(2.2,sy*1.2,2.02),.16,"black_plate",n=14,lg=True); [b.cyl((x,sy*1.2,2.02),(x+.05,sy*1.2,2.02),.17,"brass",n=14) for x in (1.15,2.0)]
    b.cyl((.1,0,cz),(4.0,0,cz),.96,"green",n=32,tu=4,caps="",lg=True); b.cyl((4.0,0,cz),(5.42,0,cz),1.02,"black_plate",n=32,tu=4,lg=True)
    for x in (.15,1.1,2.05,3.0,3.95): b.cyl((x,0,cz),(x+.07,0,cz),.985,"brass",n=32,tu=16)
    for x in (4.12,5.30): [b.dome((x,1.02*math.cos(q),cz+1.02*math.sin(q)),(0,math.cos(q),math.sin(q)),.026,"iron") for q in [2*pi*k/28 for k in range(28)]]
    b.box(4.2,5.3,-.75,.75,1.2,1.75,"black_plate")
    # ---- the face: smoke box door with our skull, lamp eyes
    b.cyl((5.42,0,cz),(5.47,0,cz),.98,"brass",n=36); b.cyl((5.47,0,cz),(5.53,0,cz),.92,"black_plate",r1=.86,n=36,cr="iron"); [b.dome((5.47,.95*math.cos(q),cz+.95*math.sin(q)),(1,0,0),.028,"iron") for q in [2*pi*(k+.5)/20 for k in range(20)]]
    with b.at(T(5.52,0,cz-.02),S(.42,.90,.90)): b.skull(72,1.0)
    for sy in (-1,1):
        with b.at(T(5.58,sy*.333,cz+.085)): b.cyl((-.05,0,0),(.24,0,0),.165,"brass",n=24,r1=.20,caps=""); b.cyl((.18,0,0),(.19,0,0),.188,"brass",n=24,cr="eye",cfit=True); b.cyl((.24,0,0),(.15,0,0),.20,"brass",r1=.17,n=24,caps=""); b.box(.225,.245,-.195,.195,-.010,.010,"iron")
        with b.at(T(5.66,sy*.34,cz+.27),R(sy*24,"X")): b.box(0,.24,-.23,.23,-.05,.05,"black_plate",b=.03)                # iron brow, angry slant
    with b.at(T(5.50,0,cz+1.13)): b.box(-.08,.06,-.24,.24,-.17,.17,"plate3",b=.01,fit="X"); b.box(-.1,.04,-.27,.27,-.2,.2,"brass",b=.015)
    # ---- chimney, domes, bell, whistle
    with b.at(T(4.65,0,cz+.95)): b.lathe([(.36,0),(.30,.08),(.26,.16),(.25,.62),(.38,.98),(.40,1.02),(.40,1.14),(.33,1.14),(.28,1.0),(.2,.7)],"black_plate",24,tu=2); b.lathe([(.385,.99),(.425,1.02),(.425,1.08),(.385,1.11)],"brass",24); b.lathe([(.255,.2),(.285,.23),(.255,.26)],"brass",24); b.lathe([(.30,1.02),(0,1.04)],"embers",16)
    for x,r in ((3.35,"green"),(1.65,"brass")):
        with b.at(T(x,0,cz+.90)): b.lathe([(.42,0),(.36,.08),(.34,.16),(.34,.48),(.28,.62),(.14,.70),(0,.72)],r,22); b.lathe([(.335,.18),(.37,.20),(.335,.23)],"brass",22); b.dome((0,0,.71),(0,0,1),.05,"brass",8,1.2)
    with b.at(T(2.5,0,cz+.95)): [b.tube([(0,y*.2,0),(0,y*.2,.34),(0,0,.42)],.022,"iron",6) for y in (-1,1)]; b.lathe([(.0,.12),(.17,.10),(.145,.14),(.11,.28),(.05,.34),(0,.36)],"brass",16); b.dome((0,0,.11),(0,0,-1),.04,"iron")
    with b.at(T(.75,.25,cz+.85)): b.lathe([(.03,0),(.03,.25),(.06,.27),(.06,.42),(.03,.47),(0,.48)],"brass",10)
    # ---- cow catcher of ribs, pilot beam
    b.box(5.5,5.72,-1.5,1.5,.82,1.28,"black_plate",b=.02); b.box(5.72,5.74,-1.12,1.12,.91,1.19,"name1",fit="X"); [b.rivets((5.72,-1.42,z),(5.72,1.42,z),.2,(1,0,0),"brass",.02) for z in (1.235,.865)]
    for k in range(15): y=-1.35+2.7*k/14; tip=6.62-.62*abs(y)/1.35; b.tube([(5.70,y*.86,.86),((5.7+tip)/2+.02,y*.93,.40),(tip,y,.10)],[.045,.05,.035],"boneplain",7)
    b.tube([(5.95,-1.42,.10),(6.66,0,.10),(5.95,1.42,.10)],.05,"iron",6); b.tube([(5.75,-1.28,.52),(6.10,0,.52),(5.75,1.28,.52)],.028,"iron",5)
    for sy in (-1,1):
        with b.at(T(5.62,sy*1.28,1.28)): lantern(b,1.2,"red")
        b.cyl((5.5,sy*1.5,.95),(5.5,sy*1.5,.3),.02,"iron",n=6); b.box(5.36,5.64,sy*1.36,sy*1.62,.30,.33,"steel")
    # ---- cab
    F=1.66; b.box(-2.1,.2,-1.5,1.5,F-.07,F,"black_plate",alt={"Z":"floor"}); b.box(-2.1,.2,-1.45,1.45,.9,F-.07,"black_plate",faces="xXyYz")
    for sy in (-1,1):
        yo=sy*1.5; yn=yo-sy*.06; o,i=("Y","y") if sy>0 else ("y","Y"); al={i:"varnish"}
        for x0,x1,z0,z1,r in ((-1.55,.2,F,2.45,"green_plate"),(-1.55,-1.42,2.45,3.65,"green"),(-.72,-.60,2.45,3.4,"green"),(.08,.2,2.45,3.65,"green"),(-1.42,.08,3.4,3.65,"green")): b.box(x0,x1,yo,yn,z0,z1,r,fit=o if z0==F else "",alt=al)
        for x0,x1 in ((-1.42,-.72),(-.60,.08)):
            for z0,z1 in ((2.43,2.48),(3.37,3.42)): b.box(x0-.03,x1+.03,yo,yo+sy*.03,z0,z1,"brass",b=.008)
            for x in (x0,x1): b.box(x-.025,x+.025,yo,yo+sy*.03,2.45,3.4,"brass",b=.008)
        b.box(-1.45,.1,yo+sy*.1,yo-sy*.04,2.40,2.45,"varnish",b=.015); b.tube([(-1.62,yo,1.35),(-1.66,yo+sy*.06,1.5),(-1.66,yo+sy*.06,3.0),(-1.62,yo,3.1)],.02,"brass",6); b.rivets((-1.5,yo,3.58),(.15,yo,3.58),.15,(0,sy,0),"iron",.018)
        for z in (.45,.85,1.25): b.box(-2.0,-1.6,sy*1.2,sy*1.55,z-.03,z,"steel",b=.008)
        with b.at(T(-.68,yo+sy*.002,1.95),R(90*sy,"Z"),S(.36)): b.cyl((0,0,0),(.06,0,0),1,"brass",n=28,cr="emblem",cfit=True)
        b.box(.14,.2,sy*1.4,sy*1.5,3.0,3.5,"black_plate"); b.box(-1.3,-.85,sy*1.2-.2,sy*1.2+.2,F+.48,F+.56,"velvet",b=.03); b.cyl((-1.07,sy*1.2,F),(-1.07,sy*1.2,F+.48),.04,"iron",n=8)
        b.tube([(.21,sy*.6,3.02),(.21,sy*.6,3.5)],.02,"brass",6)
    b.box(.14,.2,-1.5,1.5,F,3.0,"black_plate",faces="xXZ"); b.box(.14,.2,-1.5,1.5,3.5,3.66,"black_plate",faces="xXz")
    n=10; th=[math.radians(-60+12*k) for k in range(n+1)]; arc=lambda w,z,h:[(w*math.sin(t)/math.sin(th[-1]),z+h*(math.cos(t)-.5)/.5) for t in th]; ro,ri=arc(1.72,3.62,.42),arc(1.66,3.58,.40); W=[k*2/n for k in range(n+1)]
    b.surf([[(x,*p) for p in ro] for x in (-2.2,-.8,.42)],[0.,1.,2.],W,"black_plate",True); b.surf([[(x,*p) for p in ri] for x in (.42,-.8,-2.2)],[0.,1.,2.],W,"varnish",True)
    for x,f in ((.42,-1),(-2.2,1)): [b.poly([(x,*ro[k]),(x,*ro[k+1]),(x,*ri[k+1]),(x,*ri[k])][::f],"brass") for k in range(n)]
    b.poly([(.18,-1.5,3.64)]+[(.18,y,z) for y,z in ri[1:-1]]+[(.18,1.5,3.64)],"black_plate"); b.poly(([(.19,-1.5,3.64)]+[(.19,y,z) for y,z in ri[1:-1]]+[(.19,1.5,3.64)])[::-1],"black_plate"); b.box(-1.0,-.4,-.35,.35,4.02,4.12,"iron",b=.02)
    with b.at(T(.14,0,0),R(180,"Z")):                       # backhead: fire door, gauges, levers
        b.cyl((-.05,0,2.35),(.22,0,2.35),.80,"iron",n=24); b.box(.22,.28,-.28,.28,1.74,2.1,"black_plate",b=.02); b.box(.28,.29,-.2,.2,1.79,2.05,"embers",fit="X"); [b.box(.29,.305,y-.012,y+.012,1.77,2.07,"iron") for y in (-.15,-.075,0,.075,.15)]; b.rivets((.222,-.5,2.16),(.222,.5,2.16),.14,(1,0,0),"brass",.018)
        for y,z,r in ((-.35,2.62,.15),(.35,2.62,.15),(0,2.80,.12),(0,2.42,.12)): b.cyl((.2,y,z),(.28,y,z),r,"brass",n=18,cr="gauge",cfit=True)
        for y in (-.55,-.2,.2,.55): b.tube([(.22,y,2.2),(.40,y,2.22),(.46,y,2.45)],.016,"steel",5); b.dome((.46,y,2.45),(0,0,1),.035,"velvet",8,1.2)
        b.tube([(.22,-.62,2.45),(.3,-.62,2.5),(.3,-.3,3.1),(.25,0,3.25)],.025,"brass",6)
    # ---- tender
    X0,X1=-6.5,-2.35; b.box(X0,X1,-1.45,1.45,.95,1.25,"black_plate"); b.box(X1-.02,-2.1,-.9,.9,1.28,1.34,"steel")
    for sy in (-1,1):
        yo=sy*1.5; o="Y" if sy>0 else "y"; b.box(X0,X1,yo,yo-sy*.07,1.25,2.75,"green_plate",fit=o); b.tube([(X0,yo-sy*.02,2.84),(X1,yo-sy*.02,2.84)],.045,"brass",8); b.box(X0,X1,yo,yo+sy*.04,1.22,1.30,"brass",b=.01); b.box(X0,X1,yo,sy*1.35,2.75,2.82,"black_plate")
        for x in (X0+.05,X0+1.40,X1-1.40,X1-.05): b.box(x-.05,x+.05,yo,yo+sy*.03,1.3,2.74,"black_plate"); b.rivets((x,yo+sy*.03,1.4),(x,yo+sy*.03,2.6),.12,(0,sy,0),"brass",.015)
        b.box(X0+.18,X1-.18,yo,yo+sy*.04,1.80,2.27,"name1",fit=o,b=.006)
    b.gash((-5.0,1.545,2.7),(.5,0,-.85),(0,1,0),1.35,4,.17,.05); b.gash((-3.6,-1.545,2.72),(-.4,0,-.85),(0,-1,0),1.3,4,.17,.05)
    b.box(X0,X0+.07,-1.5,1.5,1.25,2.75,"green_plate",fit="x"); b.box(X1-.07,X1,-1.5,1.5,1.25,2.3,"black_plate"); b.box(X0+.05,X0+1.1,-1.43,1.43,2.5,2.62,"black_plate",faces="XZ"); b.cyl((X0+.55,0,2.62),(X0+.55,0,2.74),.26,"iron",n=16); b.tube([(X0+.55,.3,2.72),(X0+.55,0,2.80),(X0+.55,-.3,2.72)],.02,"brass",6); b.cyl((X0,0,2.1),(X0-.03,0,2.1),.46,"brass",n=28,cr="emblem",cfit=True)
    hill=lambda x,y: 2.42+.50*math.exp(-(((x-X0-1.1)/3-.45)**2+(y/2.86)**2)*5); g=12; gx=lambda i: X0+1.1+(X1-.07-X0-1.1)*i/g; gy=lambda j: -1.43+2.86*j/g
    b.surf([[(gx(i),gy(j),hill(gx(i),gy(j))+rnd.uniform(-.07,.07)) for j in range(g+1)] for i in range(g+1)],[i*4/g for i in range(g+1)],[j*4/g for j in range(g+1)],"coal")
    for k in range(60):
        x,y,r=rnd.uniform(X0+1.3,X1-.3),rnd.uniform(-1.2,1.2),rnd.uniform(.07,.15)
        with b.at(T(x,y,hill(x,y)),R(rnd.uniform(0,360),"Z"),R(rnd.uniform(0,90),"X")): b.box(-r,r,-r*.8,r*.8,-r*.6,r*.7,"embers" if k%8==0 else "coal",b=r*.35)
    with b.at(T(-3.4,.55,2.84),R(35,"X"),R(-12,"Z")): b.cyl((0,0,0),(0,0,1.0),.02,"wood",n=6); b.box(-.14,.14,-.02,.02,-.34,0,"steel",b=.01)
    bogie(b,-5.35,1.5,.40); bogie(b,-3.4,1.5,.40); coupler(b,X0,-1)
    return b.finish("SM_Train_Engine")
# ================================================================ tunnel and track (tile every 10.24 m)
TL=5.12
def tunnel():
    b=B("Tunnel"); rr=random.Random(3); SP,RA=5.0,4.0; NX=12; xs=[-TL+2*TL*i/NX for i in range(NX+1)]
    s=[(4.0,z,z+.4) for z in (-.40,.5,1.1,1.8,2.6,3.4,4.2,SP)]+[(RA*math.cos(q),SP+RA*math.sin(q),SP+.4+RA*q) for q in [pi/2*k/8 for k in range(1,9)]]; nj=len(s); mu,mv=b.reg["brick"][4:]
    for sy in (-1,1):
        dq=[[0 if i in (0,NX) or j==nj-1 else rr.uniform(-.015,.05) for j in range(nj)] for i in range(NX+1)]
        def P(i,j): y,z,_=s[j]; a=math.atan2(max(0,z-SP),y); d=dq[i][j]; return V((xs[i],sy*(y-d*math.cos(a)),z-d*math.sin(a)))
        for i in range(NX):
            for j in range(nj-1):
                if sy>0 and i in (5,6) and j<4: continue   # refuge niche
                c=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; a,z=s[j][2],s[j+1][2]; ku=math.floor(((xs[i]+xs[i+1])/2+TL)/mu); kv=math.floor((a+z)/2/mv); va,vz=a/mv-kv,z/mv-kv
                if va<-.001 or vz>1.001: va,vz=.1,.1+(z-a)/mv
                u0,u1=(xs[i]+TL)/mu-ku,(xs[i+1]+TL)/mu-ku; uv=[(u0,va),(u1,va),(u1,vz),(u0,vz)]; b.face([b.v(p) for p in (c if sy>0 else c[::-1])],uv if sy>0 else uv[::-1],"brick")
                if 0<i<NX-1 and j<10 and rr.random()<.13:  # bricks fallen out: rock bulges through
                    m=(c[0]+c[1]+c[2]+c[3])/4; e1=(c[1]-c[0]).normalized(); e2=(c[3]-c[0]).normalized(); inn=e1.cross(e2)*(1 if sy>0 else -1); e1=e1 if sy>0 else -e1; n=9; ring=[m+(e1*math.cos(t)*.46+e2*math.sin(t)*.36)*rr.uniform(.7,1.15)-inn*.03 for t in [2*pi*k/n for k in range(n)]]; mid=[m+(r-m)*.62+inn*rr.uniform(.05,.15) for r in ring]; tip=m+inn*.09
                    for k in range(n): l=(k+1)%n; b.poly([ring[k],ring[l],mid[l],mid[k]],"rock"); b.poly([mid[k],mid[l],tip],"rock")
        ky=1.28 if sy>0 else 1.14; O=[(y*ky,z if z<=SP else SP+(z-SP)*1.15) for y,z,_ in s]; I=[(y,z) for y,z,_ in s]
        b.surf([[(x,sy*y,z) for y,z in O] for x in ((TL,0,-TL) if sy>0 else (-TL,0,TL))],[0.,1.,2.],[j/3 for j in range(nj)],"rock")          # outside shell
        for x in (-TL,TL):
            for k in range(nj-1): c=[(x,sy*I[k][0],I[k][1]),(x,sy*O[k][0],O[k][1]),(x,sy*O[k+1][0],O[k+1][1]),(x,sy*I[k+1][0],I[k+1][1])]; b.poly(c if (x>0)==(sy>0) else c[::-1],"rock")
        for x0,x1 in (((-TL,-.86),(.86,TL)) if sy>0 else ((-TL,TL),)): b.box(x0,x1,sy*3.72,sy*4.02,-.4,.22,"rock",faces="xXyYZ")
        b.tube([(-TL,sy*3.80,3.1),(-1.706,sy*3.80,3.1),(1.706,sy*3.80,3.1),(TL,sy*3.80,3.1)],.07,"rust",8,False); [b.cyl((x-.05,sy*3.80,3.1),(x+.05,sy*3.80,3.1),.11,"iron",n=8) for x in (-4.3,-1.0,2.4)]
        for k,(z,r) in enumerate(((3.62,.035),(3.78,.028),(3.92,.04))):
            t=lambda x: ((x+TL-1.7067)%3.4133)/3.4133; b.tube([(x,sy*3.84,z-.13*(1+.4*k)*4*t(x)*(1-t(x))) for x in [-TL+2*TL*i/18 for i in range(19)]],r,"cable",5,False)
    x0,x1,z1,y0,y1=xs[5],xs[7],s[4][1],3.98,4.95            # niche 1.7 m wide, 2.6 m high, 0.95 m deep
    b.quad((x0,y1,-.4),(x1-x0,0,0),(0,0,z1+.4),"brick"); b.quad((x0,y0,-.4),(0,y1-y0,0),(0,0,z1+.4),"brick"); b.quad((x1,y1,-.4),(0,y0-y1,0),(0,0,z1+.4),"brick"); b.quad((x0,y1,z1),(x1-x0,0,0),(0,y0-y1,0),"brick")
    b.quad((x0,3.7,.02),(x1-x0,0,0),(0,1.25,0),"gravel"); b.quad((x0,3.7,-.35),(x1-x0,0,0),(0,0,.37),"rock"); b.box(x0-.2,x1+.2,3.86,4.06,z1-.02,z1+.24,"rib",b=.02); [b.box(x-.1,x+.1,3.86,4.06,-.3,z1,"rib",b=.02) for x in (x0-.1,x1+.1)]
    b.box(-.55,.55,3.62,3.66,z1+.36,z1+.91,"sign2",fit="y"); b.box(1.1,2.3,-3.90,-3.86,1.45,2.05,"sign1",fit="Y")
    for x in (-3.4133,0,3.4133):                           # riveted iron ribs, evenly spaced across the joints
        pts=[(4.0,-.35),(4.0,1.3),(4.0,3.1),(4.0,5.0)]+[(RA*math.cos(pi*k/12),SP+RA*math.sin(pi*k/12)) for k in range(1,12)]+[(-4.0,5.0),(-4.0,3.1),(-4.0,1.3),(-4.0,-.35)]
        if x==0: pts=pts[2:]
        def off(p,d): y,z=p; n=V((-y,SP-z)).normalized() if z>SP else V((-1 if y>0 else 1,0)); return (y+n.x*d,z+n.y*d)
        for a,c in zip(pts,pts[1:]):
            for w,d0,d1 in ((.22,.0,.07),(.06,.07,.24),(.17,.24,.29)):
                A0,A1,C0,C1=off(a,d0),off(a,d1),off(c,d0),off(c,d1); L=min(1,math.dist(a,c)/2)
                for sx in (-1,1): q=[(x+sx*w,*A0),(x+sx*w,*C0),(x+sx*w,*C1),(x+sx*w,*A1)]; u=[(0,.35),(L,.35),(L,.5),(0,.5)]; b.face([b.v(p) for p in q[::sx]],u[::sx],"rib")
                b.face([b.v(p) for p in [(x-w,*A1),(x+w,*A1),(x+w,*C1),(x-w,*C1)]],[(0,0),(0,1),(L,1),(L,0)],"rib")
        for sy in (-1,1):
            if sy<0 or x: b.box(x-.32,x+.32,sy*4,sy*3.55,-.4,.42,"rib",b=.03)
    with b.at(T(-1.7067,-3.95,4.45),R(90,"Z")):             # emergency lamp in a cage
        b.box(0,.10,-.2,.2,-.26,.26,"iron",b=.02)
        with b.at(T(.10,0,-.02),R(90,"Y"),S(1.3)): b.lathe([(.11,0),(.115,.08),(.08,.17),(0,.20)],"lamp",12,tu=1,tv=1)
        for a in range(6): q=a*pi/3; b.tube([(.10,.18*math.cos(q),-.02+.18*math.sin(q)),(.28,.18*math.cos(q),-.02+.18*math.sin(q)),(.42,.03*math.cos(q),-.02+.03*math.sin(q))],.011,"steel",4)
        b.tube([(.24,.18*math.cos(k*pi/6),-.02+.18*math.sin(k*pi/6)) for k in range(13)],.011,"steel",4,False); b.tube([(.06,0,-.24),(.05,0,-.55)],.02,"cable",5)
    b.gash((2.75,-3.93,4.9),(-.35,0,-.9),(0,1,0),1.5,4,.30,.07); b.gash((-2.9,3.93,2.9),(.3,0,-.9),(0,-1,0),1.7,4,.28,.06)
    gx,gy=15,16; nz=[[rr.uniform(-.025,.025) for _ in range(gy+1)] for _ in range(gx)]; nz.append(nz[0]); yy=[-4.02+8.04*j/gy for j in range(gy+1)]; base=lambda y: -.20+.07*math.exp(-((abs(y)-3.3)/.7)**2)      # ballast bed, below the rail top
    b.surf([[(-TL+2*TL*i/gx,y,base(y)+nz[i][j]) for j,y in enumerate(yy)] for i in range(gx+1)],[i*5/gx for i in range(gx+1)],[j*4/gy for j in range(gy+1)],"gravel",True); b.quad((-TL,4.5,-.42),(2*TL,0,0),(0,-9,0),"rock")
    for k in range(40):                                    # fallen rocks by the walls
        sy=rr.choice((-1,1)); x=rr.uniform(-4.8,4.8); y=sy*rr.uniform(3.0,3.65); r=rr.uniform(.06,.20)
        if sy>0 and abs(x)<1.1: continue
        with b.at(T(x,y,-.13+r*.4),R(rr.uniform(0,360),"Z"),R(rr.uniform(-30,30),"X")): b.box(-r,r,-r*.8,r*.8,-r*.6,r*.7,"rock",b=r*.45)
    return b.finish("SM_Train_Tunnel")
def track():
    b=B("Tunnel"); rr=random.Random(5); gx=24; prof=[(-2.35,-.23),(-1.75,-.19),(-1.3,-.165),(-.65,-.18),(0,-.165),(.65,-.18),(1.3,-.165),(1.75,-.19),(2.35,-.23)]; nz=[[rr.uniform(-.02,.02) for _ in prof] for _ in range(gx)]; nz.append(nz[0])
    b.surf([[(-TL+2*TL*i/gx,y+nz[i][j],z+nz[i][j]) for j,(y,z) in enumerate(prof)] for i in range(gx+1)],[i*4/gx for i in range(gx+1)],[j*2/8 for j in range(9)],"gravel",True)
    for i in range(16):
        x=-TL+.32+.64*i
        with b.at(T(x,rr.uniform(-.06,.06),0),R(rr.uniform(-2.2,2.2),"Z")): b.box(-.125,.125,-1.3,1.3,-.25,-.135+rr.uniform(-.008,.004),"sleeper",faces="xXyYZ",b=.018)
        for sy in (-1,1): b.box(x-.11,x+.11,sy*.75-.16,sy*.75+.16,-.14,-.122,"rust"); [b.dome((x+dx,sy*.75+d,-.122),(0,0,1),.022,"rust",6,.9) for dx,d in ((-.07,.11),(.07,-.11))]
    P=[(-.07,-.125),(.07,-.125),(.07,-.11),(.012,-.09),(.012,-.04),(.036,-.032),(.036,-.004),(.028,0),(-.028,0),(-.036,-.004),(-.036,-.032),(-.012,-.04),(-.012,-.09),(-.07,-.11)]
    for sy in (-1,1):
        for k in range(1,len(P)): p,q=P[k],P[(k+1)%len(P)]; b.quad((-TL,sy*.75+q[0],q[1]),(2*TL,0,0),(0,p[0]-q[0],p[1]-q[1]),"steel" if k in (6,7,8) else "rust")
        for s in (-1,1): b.box(-.3,.3,sy*.75+s*.018,sy*.75+s*.042,-.10,-.035,"iron",b=.004); [b.dome((x,sy*.75+s*.043,-.068),(0,s,0),.014,"steel") for x in (-.22,-.08,.08,.22)]
    for k in range(70):
        x,y=rr.uniform(-5,5),rr.choice((-1,1))*rr.uniform(.0,2.1); r=rr.uniform(.03,.065)
        if abs(abs(y)-.75)<.15: continue
        with b.at(T(x,y,-.19+r*.2),R(rr.uniform(0,360),"Z"),R(rr.uniform(0,60),"X")): b.box(-r,r,-r*.8,r*.8,-r*.6,r*.6,"rock",b=r*.4)
    return b.finish("SM_Train_Track")
# ================================================================ props
def seedshape(b,n=48):                                     # 8 lobes, pointed top, curly stem, three leaves; 35 cm
    b.lathe([(.0,.018),(.05,.0),(.11,.022),(.155,.07),(.172,.125),(.160,.18),(.125,.225),(.075,.258),(.04,.28),(.022,.30)],"seed",n,tu=8,tv=1,sq=lambda a,z: 1-.15*abs(math.cos(4*a))**4)
    b.tube([(0,0,.285),(.004,0,.315),(.02,.0,.34),(.045,0,.345),(.055,0,.33)],[.022,.018,.014,.010,.004],"leaf",7)
    for a,l in ((35,.15),(170,.13),(285,.11)):
        with b.at(T(0,0,.285),R(a,"Z")):
            P=[[(l*t/4,w*.05*math.sin(pi*min(1,t/4*.93+.07)),.035*math.sin(pi*t/4)-.05*(t/4)**2+abs(w)*.01) for w in (-1,0,1)] for t in range(5)]
            for Q in (P,[[(x,y,z-.002) for x,y,z in r] for r in P[::-1]]): b.surf(Q,[0,.25,.5,.75,1],[0,.5,1],"leaf",True)
def seed(): b=B("Train"); seedshape(b); return b.finish("SM_Seed")
def sack():
    b=B("Train"); f=lambda a,z: 1+.05*math.sin(3*a+z*9)+.035*math.sin(5*a+1)
    b.lathe([(0,.0),(.20,.0),(.28,.05),(.31,.15),(.29,.28),(.22,.39),(.185,.43),(.235,.50),(.265,.52),(.25,.53),(.215,.49),(.15,.45),(0,.45)],"burlap",30,tu=3,tv=1,sq=f)
    with b.at(T(0,0,.425)): b.lathe([(.18,-.018),(.212,0),(.18,.018)],"cork",20,sq=f)
    for s in (-1,1): b.tube([(.2,.02*s,.425),(.25,.05*s,.37),(.275,.04*s,.29)],.011,"cork",5)
    with b.at(T(.335,.0,.17),R(-4,"Y"),S(.07,.12,.12)): b.skull(20,1)
    with b.at(T(-.1,.29,.2),R(96,"Z")): b.box(0,.02,-.07,.07,-.07,.07,"patch",fit="X")
    for x,y,z,k,t in ((.02,.06,.42,.62,10),(-.08,-.07,.42,.55,-25),(.10,-.08,.41,.5,30),(.40,.17,0,.6,0),(.36,-.22,0,.5,0)):
        with b.at(T(x,y,z),R(t,"X"),R(t*3,"Z"),S(k)): seedshape(b,16)
    return b.finish("SM_Seed_Sack")
def hopper():                                              # front faces +X, 1.4 m
    b=B("Train"); b.box(-.36,.36,-.40,.40,0,.05,"steel",b=.012)
    for x in (-.24,.24):
        for y in (-.26,.26): b.tube([(x*1.25,y*1.2,.05),(x*1.1,y*1.1,.12),(x*.8,y*.85,.22)],[.05,.035,.04],"iron",6)
    b.lathe([(0,.18),(.24,.18),(.32,.23),(.34,.36),(.30,.70),(.33,.76),(.33,.80),(.22,.86),(.1,.87)],"iron",24)
    for z,r in ((.35,.342),(.77,.333)):
        with b.at(T(0,0,z)): b.lathe([(r-.01,-.025),(r+.02,0),(r-.01,.025)],"brass",24)
    for k in range(16): q=2*pi*k/16; b.dome((.327*math.cos(q),.327*math.sin(q),.46),(math.cos(q),math.sin(q),.1),.015,"brass")
    b.box(.22,.36,-.17,.17,.30,.56,"iron",b=.025); b.box(.36,.37,-.13,.13,.34,.52,"embers",fit="X")
    for k in range(6): y=-.11+.044*k; b.tube([(.372,y,.525),(.385,y,.46),(.372,y,.345 if k%2 else .39)],[.016,.013,.002],"boneplain",5)          # teeth grate
    b.lathe([(.16,.84),(.15,.92),(.19,1.0),(.36,1.24),(.385,1.25),(.385,1.28),(.35,1.28),(.17,1.02),(.10,.98),(0,.98)],"brass",24); b.lathe([(.38,1.245),(.405,1.262),(.38,1.28)],"iron",24)
    for x,y,z,t,k in ((.06,.06,.99,-15,.85),(-.09,-.08,1.02,20,.7)):
        with b.at(T(x,y,z),R(t,"X"),S(k)): seedshape(b,16)
    with b.at(T(.315,0,.685)): b.cyl((-.05,0,0),(.05,0,0),.115,"brass",n=20,cr="gauge",cfit=True); b.poly([(.054,-.012,-.012),(.054,.012,-.004),(.054,-.052,.072)],"velvet"); b.dome((.05,0,0),(1,0,0),.014,"iron")
    b.tube([(-.18,0,.80),(-.32,0,.90),(-.36,0,1.05),(-.36,0,1.40)],.07,"soot",10); b.cyl((-.36,0,1.34),(-.36,0,1.41),.09,"iron",n=12)
    b.box(.365,.385,-.21,.21,.13,.27,"plate2",fit="X",b=.004); [b.box(.2,.37,y-.012,y+.012,.19,.21,"iron") for y in (-.15,.15)]
    b.tube([(.0,.33,.5),(.0,.42,.55),(.0,.44,.8),(.1,.36,1.18)],.018,"brass",6); b.tube([(0,-.31,.6),(0,-.43,.62),(.0,-.46,.95)],.018,"steel",6); b.dome((0,-.46,.95),(0,0,1),.04,"velvet",10,1.3)
    return b.finish("SM_Seed_Hopper")
def bottle():
    b=B("Train"); b.lathe([(0,.02),(.06,.0),(.085,.006),(.095,.03),(.095,.22),(.085,.26),(.045,.31),(.034,.35),(.034,.395),(.044,.40),(.044,.42),(.034,.425),(0,.425)],"bottle",24,tu=1,tv=1); b.lathe([(.028,.415),(.032,.45),(0,.452)],"cork",12)
    n=8; b.surf([[(.0975*math.cos(a),.0975*math.sin(a),z) for z in (.06,.205)] for a in [math.radians(-62+124*k/n) for k in range(n+1)]],[k/n for k in range(n+1)],[0,1],"label",True)
    with b.at(T(0,0,.335)): b.lathe([(.034,-.012),(.046,0),(.034,.012)],"cork",12)
    b.tube([(.04,.01,.335),(.062,.02,.30),(.066,.015,.27)],.006,"cork",4); return b.finish("SM_Bottle")
def locker():                                              # hiding place: battered double steel locker, door faces +X, 1.0 w x .7 d x 2.05 m
    b=B("Train"); W,D,H=.5,.35,2.0
    # carcass: back, sides with pressed ribs, top hat, plinth
    b.box(-D,-D+.03,-W,W,.10,H,"black_plate"); b.box(-D,D-.04,-.006,.006,.10,H,"black_plate",faces="xX")
    for sy in (-1,1):
        b.box(-D,D,sy*W-.015,sy*W+.015,.10,H,"green_plate",b=.006,faces="xXyYzZ")
        for k in range(4): z=.35+.42*k; b.box(-D+.06,D-.06,sy*(W+.015),sy*(W+.03),z,z+.05,"green",b=.01)                 # pressed ribs
        b.rivets((-D+.03,sy*(W+.016),.18),(-D+.03,sy*(W+.016),H-.06),.22,(0,sy,0),"steel",.011); b.rivets((D-.03,sy*(W+.016),.18),(D-.03,sy*(W+.016),H-.06),.22,(0,sy,0),"steel",.011)
    b.box(-D-.015,D+.035,-W-.035,W+.035,H,H+.05,"black_plate",b=.012); b.box(-D-.01,D+.05,-W-.045,W+.045,H+.05,H+.075,"green",b=.01)        # top hat with lip
    b.box(-D,D-.02,-W,W,.04,.10,"soot",b=.01); [b.box(x-.035,x+.035,y-.035,y+.035,0,.045,"iron",b=.008) for x in (-D+.06,D-.07) for y in (-W+.06,W-.06)]
    b.box(-D+.03,D-.05,-W+.02,W-.02,H-.42,H-.40,"steel")                                                       # inner shelf (seen through the gap)
    b.tube([(D-.12,-.05,H-.55),(D-.10,-.05,H-.62),(D-.13,-.05,H-.66)],.01,"brass",5)                           # coat hook
    # front frame
    for y0,y1 in ((-W,-W+.035),(W-.035,W),(-.02,.02)): b.box(D-.04,D,y0,y1,.10,H,"green",b=.006)
    for z0,z1 in ((.10,.16),(H-.05,H)): b.box(D-.04,D,-W,W,z0,z1,"green",b=.006)
    def door(y0,y1,ajar,plate,lock):
        w=y1-y0; hy=0 if ajar>0 else w                         # hinge on the outer edge
        with b.at(T(D-.02,y0+hy,0),R(ajar,"Z"),T(0,-hy,0)):
            V0,V1,L0,L1=H-.38,H-.12,.26,.50                    # top vent (eye height, you see out through it), bottom vent
            for z0,z1 in ((.17,L0),(L1,V0),(V1,H-.06)): b.box(0,.022,.005,w-.005,z0,z1,"green",b=.004,alt={"x":"black_plate"})
            for z0,z1 in ((V0,V1),(L0,L1)):
                for y0_,y1_ in ((.005,.07),(w-.07,w-.005)): b.box(0,.022,y0_,y1_,z0,z1,"green",alt={"x":"black_plate"})
                for k in range(8): z=z0+.012+(z1-z0-.024)*k/7; b.box(-.004,.03,.07,w-.07,z-.004,z+.004,"black_plate")           # thin slats with gaps
            b.box(.022,.028,.03,w-.03,L1+.03,V0-.03,"green_plate",fit="X",b=.004)                             # pressed panel
            b.box(.028,.036,.10,w-.10,1.36,1.50,plate,fit="X",b=.003); [b.dome((.036,y,1.43),(1,0,0),.007,"brass",6) for y in (.11,w-.11)]
            hx=w-.05 if hy==0 else .05
            b.box(.03,.05,hx-.03,hx+.03,.98,1.20,"steel",b=.006); b.tube([(.05,hx,1.04),(.075,hx,1.06),(.075,hx,1.14),(.05,hx,1.16)],.011,"steel",6)        # handle
            if lock:                                           # hasp with a hanging open padlock
                b.box(.03,.045,hx-.10,hx-.06,1.06,1.12,"iron"); 
                with b.at(T(.06,hx-.08,1.0),R(12,"X")): b.box(-.015,.015,-.03,.03,-.07,0,"brass",b=.008); b.tube([(0,-.02,0),(0,-.025,.04),(0,.02,.05),(0,.022,.0)],.006,"steel",5)
            for z in (.32,H-.32): b.cyl((.01,hy*(1)+(.0 if hy else 0),z-.06),(.01,hy,z+.06),.012,"steel",n=8)                        # hinge pins
            b.rivets((.03,.03,.22),(.03,.03,H-.12),.3,(1,0,0),"steel",.008)
    door(-W+.035,-.022,0,"plate2",True); door(.022,W-.035,-11,"plate3",False)
    # a torn shirt sleeve caught in the open door, a note taped on, scratches and rust
    P=[[(D+.01+.06*k/4+.02*math.sin(k+t), .05+.02*t, 1.55-.32*k/4) for t in (0,1,2)] for k in range(5)]; b.surf(P,[0,.25,.5,.75,1],[0,.5,1],"curtain",True); b.surf([[(x-.004,y,z) for x,y,z in r[::-1]] for r in P],[0,.25,.5,.75,1],[0,.5,1],"curtain",True)
    with b.at(T(D+.04,-.33,1.16),R(4,"X")): b.box(0,.004,-.09,.09,-.12,.12,"posterB",fit="X"); b.box(.004,.006,-.03,.03,.10,.125,"boneplain")
    with b.at(T(-.12,.12,H+.075)): case(b,.46,.30,.20)
    with b.at(T(-.1,-.30,H+.075),R(25,"Z")): b.box(-.12,.12,-.1,.1,0,.18,"wood",b=.012); b.box(-.13,.13,-.11,.11,.18,.2,"wood",b=.006)
    with b.at(T(-.12,.12,H+.275)): lantern(b,.7)
    return b.finish("SM_Locker")
def table():                                               # hiding place: abandoned dinner table, cloth to the floor, faces +X, 1.0 d x 1.7 w x .8 m
    b=B("Train"); D,W,H=.5,.85,.80
    for x in (-D+.09,D-.09):                               # turned legs (only the feet show under the hem)
        for y in (-W+.1,W-.1):
            with b.at(T(x,y,0)): b.lathe([(.035,0),(.05,.02),(.04,.06),(.03,.1),(.045,.3),(.03,.55),(.045,.7),(.045,H-.05)],"varnish",10)
    b.box(-D,D,-W,W,H-.06,H,"wood",b=.014)
    n=14; hem=lambda t,k: (.30+.035*abs(math.sin(t*9))) if k==0 else .09+.045*abs(math.sin(t*9+k*2))
    sides=(((D+.02,-W-.02),(D+.02,W+.02),(1,0)),((D+.02,W+.02),(-D-.02,W+.02),(0,1)),((-D-.02,W+.02),(-D-.02,-W-.02),(-1,0)),((-D-.02,-W-.02),(D+.02,-W-.02),(0,-1)))
    for k,(p0,p1,o) in enumerate(sides):
        P=[]
        for i in range(n+1):
            t=i/n; f=.035*math.sin(t*pi*7+k)*(1 if 0<i<n else 0)            # folds, flat at the corners
            P.append([(p0[0]+(p1[0]-p0[0])*t+o[0]*(f*zz+.004), p0[1]+(p1[1]-p0[1])*t+o[1]*(f*zz+.004), H+.005-(H+.005-hem(t,k))*zz) for zz in (0,.15,.6,1)])
        b.surf(P,[i/n*4 for i in range(n+1)],[0,.15,.6,1],"curtain",True)
        Q=[[(x+o[0]*.006,y+o[1]*.006,z) for x,y,z in (r[2],r[3])] for r in P]; b.surf([[q[0],(q[1][0],q[1][1],q[1][2]+.05)] for q in Q] and [[r[3],(r[3][0]+o[0]*.003,r[3][1]+o[1]*.003,r[3][2]+.05)] for r in P],[i/n*4 for i in range(n+1)],[0,1],"brass",True)    # gold hem braid
    b.box(-D-.02,D+.02,-W-.02,W+.02,H+.005,H+.012,"curtain",faces="Z"); b.box(-.18,.18,-W-.03,W+.03,H+.012,H+.016,"velvet",faces="Z",fit="Z")      # runner
    T0=H+.016
    with b.at(T(0,0,T0)):                                  # candelabra, three dripping candles
        b.lathe([(.0,0),(.09,0),(.07,.03),(.025,.06),(.02,.22),(.03,.24),(.0,.25)],"brass",14)
        for a in (-1,0,1):
            y=a*.13; zt=.30 if a==0 else .26
            if a: b.tube([(0,0,.20),(0,y*.6,.21),(0,y,.24)],.011,"brass",6)
            with b.at(T(0,y,zt-.03)): b.lathe([(0,0),(.035,0),(.04,.02),(.02,.03)],"brass",10); b.lathe([(.016,.02),(.016,.12-.03*abs(a)),(.0,.125-.03*abs(a))],"boneplain",8); b.lathe([(.0,.125-.03*abs(a)),(.006,.135-.03*abs(a)),(.0,.16-.03*abs(a))],"warm",6)
    for x,y,rot,food in ((.3,-.55,0,1),(-.3,-.5,40,0),(.3,.5,10,2),(-.3,.55,0,1)):                # four places: plate, cup, cutlery
        with b.at(T(x,y,T0),R(rot,"Z")):
            b.lathe([(0,0),(.10,.0),(.13,.012),(.14,.02),(.125,.02),(.09,.008),(0,.008)],"boneplain",18)
            if food==1:
                with b.at(T(.0,.0,.01),R(70,"Y"),S(.035,.05,.05)): b.skull(14,.8,"bone")
            elif food==2:
                for q in range(4): b.dome((.03*math.cos(q*1.7),.03*math.sin(q*1.7),.012),(0,0,1),.03,"seed",8,1.4)
            b.box(-.01,.01,.15,.17,.0,.004,"steel"); b.box(-.01,.01,-.17,-.15,.0,.004,"steel")
            with b.at(T(-.16 if x>0 else .16,.12,0)): b.lathe([(0,0),(.035,0),(.04,.01),(.012,.02),(.01,.08),(.04,.1),(.045,.16),(.0,.155)],"brass",12)
    with b.at(T(.05,.22,T0+.045),R(-90,"X"),R(30,"Z")): b.lathe([(0,.02),(.06,.0),(.085,.006),(.095,.03),(.095,.22),(.085,.26),(.045,.31),(.034,.35),(.034,.395),(0,.4)],"bottle",16,tu=1,tv=1)
    with b.at(T(.1,-.15,T0)): b.lathe([(0,0),(.14,0),(.17,.05),(.18,.09),(0,.09)],"wood",16); [b.dome((.06*math.cos(q),.06*math.sin(q),.09),(0,0,1),.04,"seed",8,1.2) for q in (0,2.1,4.2)]      # bowl of seeds
    for x,y in ((.45,.15),(.62,.3),(.7,-.2)): b.dome((x,y,0),(0,0,1),.025,"seed",8,1.0)                   # spilled on the floor
    with b.at(T(-.05,W+.30,0),R(-80,"Z")):                    # a chair pushed back from the end of the table
        for x in (.05,.4):
            for y in (-.18,.18): b.cyl((x,y,0),(x,y,.45),.02,"varnish",n=8)
        b.box(0,.45,-.21,.21,.45,.49,"wood",b=.01); b.box(0,.04,-.21,.21,.49,.95,"wood",b=.01); b.box(.01,.035,-.16,.16,.6,.88,"velvet",fit="x")
    return b.finish("SM_Table")
ALL=dict(car=car,engine=engine,tunnel=tunnel,track=track,seed=seed,sack=sack,hopper=hopper,bottle=bottle,locker=locker,table=table); LIM=dict(car=60000,engine=60000,tunnel=15000,track=15000,locker=8000,table=8000)
pick=REN.split(":")[1].split(",") if REN and ":" in REN else list(ALL); O={k:ALL[k]() for k in pick}
for k,o in O.items():
    if len(o.data.loop_triangles)>LIM.get(k,4000): print("TOO MANY TRIANGLES",k,len(o.data.loop_triangles))
if "noexport" not in A:
    for o in O.values():
        for x in O.values(): x.select_set(x is o)
        bpy.context.view_layer.objects.active=o
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT,o.name+".fbx"),use_selection=True,apply_unit_scale=True,apply_scale_options="FBX_SCALE_UNITS",axis_forward="X",axis_up="Z",bake_space_transform=True,object_types={"MESH"},mesh_smooth_type="FACE",add_leaf_bones=False,path_mode="COPY",embed_textures=True)
if REN:                                                    # night preview
    for t,gl in IMG.values(): t.image=bpy.data.images.load(gl); t.image.colorspace_settings.name="Non-Color"
    sc.render.engine="CYCLES"; bpy.ops.preferences.addon_enable(module="cycles"); p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="OPTIX"; p.get_devices()
    for d in p.devices: d.use=True
    sc.cycles.device="GPU"; sc.cycles.samples=48; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=1100,700; w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True; g=w.node_tree.nodes["Background"]; g.inputs[0].default_value=(.16,.22,.40,1); g.inputs[1].default_value=.55
    cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam
    g=bpy.data.meshes.new("g"); g.from_pydata([(-60,-60,-.45),(60,-60,-.45),(60,60,-.45),(-60,60,-.45)],[],[(0,1,2,3)]); go=bpy.data.objects.new("g",g); sc.collection.objects.link(go)
    def light(kind,loc,e,col,size=.3,rot=(0,0,0)):
        l=bpy.data.lights.new("l",kind); l.energy=e; l.color=col; o=bpy.data.objects.new("l",l); o.location=loc; sc.collection.objects.link(o); o.rotation_euler=rot
        if kind=="AREA": l.size=size
        elif kind=="POINT": l.shadow_soft_size=size
        return o
    def shot(name,need,show,loc,look,lens,lights):
        if any(k not in O for k in need): return
        for k,o in O.items(): o.hide_render=k not in show; o.location=show.get(k,(0,0,0))
        L=[light(*a) for a in lights]; cam.location=loc; cam.rotation_euler=(V(look)-V(loc)).to_track_quat("-Z","Y").to_euler(); cam.data.lens=lens; cam.data.clip_start=.03; sc.render.filepath=os.path.join(OUT,f"r_{name}.png"); bpy.ops.render.render(write_still=True)
        for l in L: bpy.data.objects.remove(l)
    Z=(0,0,0); sun=("SUN",(0,0,10),1.6,(.75,.85,1),.05,(.8,.2,.5)); warm=(1,.66,.34); cabin=[("POINT",(x,0,3.5),45,warm,.12) for x in (-4.6,-1.8,2,4.6)]; cw=[sun,("AREA",(2,9,6),900,(1,.8,.6),5,(-1.0,0,0)),("AREA",(-14,0,5),350,(.6,.75,1),4,(0,-1.2,0))]+cabin; c={"car":Z,"track":Z}; n=["car"]
    shot("car_side",n,c,(5.5,9.5,2.6),(.2,0,2.0),24,cw); shot("car_rear",n,c,(-11.5,4.2,3.0),(-4.5,0,2.2),28,cw); shot("car_in_back",n,c,(3.6,.05,2.75),(-7,0,2.1),20,[sun]+cabin); shot("car_in_front",n,c,(-3.6,-.1,2.8),(6.8,.1,2.2),20,[sun]+cabin); shot("car_bench",n,c,(-1.2,.35,2.7),(-4.4,-1.2,1.9),22,[sun]+cabin)
    ew=[sun,("AREA",(10,6,6),900,(1,.8,.6),4,(-.6,.9,0)),("AREA",(0,10,5),500,(.8,.85,1),5,(-1.1,0,0)),("POINT",(-.9,0,3.3),25,warm,.1)]; c={"engine":Z,"track":Z}; n=["engine"]
    shot("eng_front",n,c,(11.0,3.0,2.4),(4.5,0,2.1),30,ew); shot("eng_side",n,c,(2.5,12.5,3.2),(-.2,0,1.9),24,ew); shot("eng_cab",n,c,(-2.6,.5,3.2),(.2,-.2,2.3),18,ew)
    tw=[("POINT",(-1.7,-3.3,4.3),260,(1,.35,.12),.15),("POINT",(4,0,5),300,(.7,.8,1),.5),("POINT",(-4,1,3),200,(1,.8,.6),.5)]; c={"tunnel":Z,"track":Z}; n=["tunnel"]
    shot("tunnel",n,c,(-5.0,-1.2,1.8),(4,1.0,2.9),17,tw); shot("tunnel2",n,c,(4.6,1.6,1.8),(-3,-2.5,2.4),17,tw)
    shot("hide_close",["locker"],{"locker":Z},(1.6,-.7,1.5),(.2,0,1.2),24,[sun,("AREA",(2,1.5,2.5),80,(1,.85,.7),1.5,(-.3,.9,0)),("POINT",(.8,0,1.9),8,warm,.1)]); shot("table_close",["table"],{"table":Z},(1.6,-1.2,1.5),(0,0,.7),26,[sun,("AREA",(2,1.5,2.5),80,(1,.85,.7),1.5,(-.3,.9,0)),("POINT",(0,0,1.15),12,warm,.05)])
    view=[sun,("AREA",(3,2,3),300,(1,.85,.7),2,(-.3,.9,0)),("AREA",(5,-3,2),200,(.6,.75,1),2,(-.3,-.9,0))]
    shot("in_locker",["locker","table"],{"locker":Z,"table":(3.0,.6,0)},(.24,-.24,1.75),(5,-.24,1.6),20,view); shot("in_table",["locker","table"],{"table":Z,"locker":(3.2,-.5,0)},(0,0,.16),(5,0,.25),20,view)
    shot("hide",["locker","table"],{"locker":(0,-.9,0),"table":(.2,1.1,0)},(4.2,-.6,1.7),(0,.1,.9),30,[sun,("AREA",(3,2,3),120,(1,.85,.7),2,(-.3,.9,0)),("AREA",(3,-3,2),60,(.6,.75,1),2,(-.3,-.9,0))])
    go.location.z=.45; shot("props",["seed","sack","hopper","bottle"],{"seed":(0,-.75,0),"sack":(-.3,0,0),"hopper":(-.6,1.1,0),"bottle":(.15,-.35,0)},(2.6,-.2,1.25),(-.3,.15,.5),32,[sun,("AREA",(3,2,3),60,(1,.85,.7),2,(-.3,.9,0))])
