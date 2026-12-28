# Blender: builds every prop in Roblox axes (x right, y up, z toward viewer), exports verts+normals+faces as JSON/base64.
import bpy, math, json, base64, sys, random
import numpy as np
from mathutils import Vector, Matrix, noise
OUT=sys.argv[-1]; PROPS={}; random.seed(3)
def fin(ob,prop,name,mat,col,tr=0,bev=.04,seg=3,smooth=True,refl=0):
    if bev: m=ob.modifiers.new("b","BEVEL"); m.width=bev; m.segments=seg; m.limit_method="ANGLE"; m.angle_limit=math.radians(40)
    if smooth:
        for p in ob.data.polygons: p.use_smooth=True
        w=ob.modifiers.new("w","WEIGHTED_NORMAL"); w.keep_sharp=False
    bpy.context.view_layer.update(); ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=ev.to_mesh(); me.calc_loop_triangles()
    M=ob.matrix_world; N=M.to_3x3().inverted().transposed(); co=[M@v.co for v in me.vertices]; cn=[(N@Vector(c.vector)).normalized() for c in me.corner_normals]
    ix={}; V=[]; F=[]
    for t in me.loop_triangles:
        f=[]
        for vi,li in zip(t.vertices,t.loops):
            k=(vi,tuple(round(x,2) for x in cn[li]))
            if k not in ix: ix[k]=len(V); V.append((*co[vi],*cn[li]))
            f.append(ix[k])
        if len(set(f))==3: F.append(f)
    ev.to_mesh_clear(); V=np.array(V,"f4"); F=np.array(F,"<u2")
    PROPS.setdefault(prop,{}).setdefault((name,mat,tuple(col),tr,refl),[]).append((V,F)); bpy.data.objects.remove(ob)
def ob(me): o=bpy.data.objects.new("o",me); bpy.context.collection.objects.link(o); return o
def box(prop,name,mat,col,c,s,bev=.04,rot=None,**k):
    x,y,z=[a/2 for a in s]; me=bpy.data.meshes.new("m")
    me.from_pydata([(a,b,d) for a in(-x,x) for b in(-y,y) for d in(-z,z)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    o=ob(me); o.matrix_world=Matrix.Translation(c)@(rot or Matrix()); fin(o,prop,name,mat,col,bev=min(bev,min(s)*.45),**k)
def ball(prop,name,mat,col,c,r,s=(1,1,1),seg=28,disp=None,**k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2+2,radius=1); o=bpy.context.object
    for v in o.data.vertices:
        d=disp(v.co) if disp else 1; v.co=Vector((v.co.x*r*s[0]*d,v.co.z*r*s[1]*d,-v.co.y*r*s[2]*d))
    o.matrix_world=Matrix.Translation(c); fin(o,prop,name,mat,col,bev=0,**k)
def lathe(prop,name,mat,col,c,prof,seg=28,axis="y",bev=0,**k):
    V=[];F=[]; n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,h in prof:
            p=(r*math.cos(a),h,-r*math.sin(a)); V.append(p if axis=="y" else ((h,p[0],p[2]) if axis=="x" else (p[0],-p[2],h)))
    for i in range(seg):
        j=(i+1)%seg
        for q in range(n-1): F.append((i*n+q,j*n+q,j*n+q+1,i*n+q+1))
    F.append([i*n+n-1 for i in range(seg)]); F.append([i*n for i in reversed(range(seg))])
    me=bpy.data.meshes.new("m"); me.from_pydata(V,[],F); me.validate(); o=ob(me)
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    o.matrix_world=Matrix.Translation(c); fin(o,prop,name,mat,col,bev=bev or .02,seg=2,**k)
def cyl(prop,name,mat,col,c,r,h,axis="y",**k): lathe(prop,name,mat,col,c,[(r,-h/2),(r,h/2)],axis=axis,**k)
def tube(prop,name,mat,col,pts,r,res=4,taper=False,**k):
    cu=bpy.data.curves.new("c","CURVE"); cu.dimensions="3D"; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True; sp=cu.splines.new("NURBS" if len(pts)>3 else "POLY"); sp.points.add(len(pts)-1)
    for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=(1-.75*abs(2*i/(len(pts)-1)-1)) if taper else 1
    if len(pts)>3: sp.use_endpoint_u=True; sp.order_u=4; sp.resolution_u=5
    o=bpy.data.objects.new("c",cu); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    fin(ob(me),prop,name,mat,col,bev=0,**k)
def rrect(x0,y0,x1,y1,r,n=6):
    r=min(r,(x1-x0)/2-.001,(y1-y0)/2-.001); P=[]
    for cx,cy,a in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)): P+=[(cx+r*math.cos(math.radians(a+90*i/n)),cy+r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return P
def plate(prop,name,mat,col,c,outer,holes,th,bev=.05,plane="xy",**k):   # flat panel with cut-out handles
    cu=bpy.data.curves.new("c","CURVE"); cu.dimensions="2D"; cu.fill_mode="BOTH"; cu.extrude=max(th/2-bev,.005); cu.bevel_depth=bev; cu.bevel_resolution=2; cu.offset=-bev
    for L in [outer]+holes:
        sp=cu.splines.new("POLY"); sp.points.add(len(L)-1); sp.use_cyclic_u=True
        for i,p in enumerate(L): sp.points[i].co=(*p,0,1)
    o=bpy.data.objects.new("c",cu); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    o=ob(me); o.matrix_world=Matrix.Translation(c)@(Matrix.Rotation(math.radians(90),4,"Y") if plane=="zy" else Matrix()); fin(o,prop,name,mat,col,bev=0,**k)
def ribbed(prop,name,col,c,s,pitch=.115,amp=.022):   # knitted cloth: real modelled ribs that catch the light
    X,Y,Z=s; nz=int(Z/pitch)*4; nx=22; V=[];F=[]
    def h(u,x): return amp*math.sin(2*math.pi*u/pitch+1.3*math.sin(x*2.1+u*3)+.9*noise.noise(Vector((x*2.5,u*2.5,1))))
    prof=[(-X/2,-Y/2),(-X/2,-Y/6),(-X/2,Y/6),(-X/2,Y/2-.1),(-X/2+.03,Y/2-.03)]+[(-X/2+.1+(X-.2)*i/nx,Y/2) for i in range(nx+1)]+[(X/2-.03,Y/2-.03),(X/2,Y/2-.1),(X/2,Y/6),(X/2,-Y/6),(X/2,-Y/2)]
    m=len(prof)
    for k in range(nz+1):
        z=-Z/2+Z*k/nz; e=min(1,(Z/2-abs(z))/.1); dn=.09*(1-math.sqrt(max(0,1-(1-e)**2)))
        for x,y in prof:
            g=h(z,x+y); top=y>Y/2-.05; V.append((x+(0 if top else math.copysign(g,x)),y+(g if top else 0)-(dn if top else 0),z))
    for k in range(nz):
        for q in range(m-1): F.append((k*m+q,k*m+q+1,(k+1)*m+q+1,(k+1)*m+q))
    F.append(list(range(m))); F.append([nz*m+q for q in range(m)])
    me=bpy.data.meshes.new("m"); me.from_pydata(V,[],F)
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); o=ob(me); o.matrix_world=Matrix.Translation(c); fin(o,prop,name,"Fabric",col,bev=0)
RY=lambda d:Matrix.Rotation(math.radians(d),4,"Y"); RZ=lambda d:Matrix.Rotation(math.radians(d),4,"Z"); RX=lambda d:Matrix.Rotation(math.radians(d),4,"X")
WH=(246,240,230); ST=(168,166,182); BK=(38,34,38); SP="SmoothPlastic"

# ---- bassinet on a cart. origin = rim centre (rim at y 0, floor at y -6.5)
P="Crib"
plate(P,"Rim",SP,WH,(0,0,0),rrect(-2.02,-3.14,2.02,3.14,.05),[rrect(-1.84,-2.96,1.84,2.96,.03)],.17,bev=.03); 
for k in list(PROPS[P]):  # rim was drawn in xy: lay it flat
    PROPS[P][k]=[(np.c_[v[:,0],v[:,2],-v[:,1],v[:,3],v[:,5],-v[:,4]],f) for v,f in PROPS[P][k]]
for s in(-1,1):
    box(P,"Glass",SP,(226,244,240),(s*1.9,-1.05,0),(.07,2.0,6.0),bev=.02,tr=.78); box(P,"Glass",SP,(226,244,240),(0,-1.05,s*3.02),(3.8,2.0,.07),bev=.02,tr=.78)
ribbed(P,"Mattress",(250,238,214),(0,-1.62,0),(3.62,.84,5.86)); ribbed("PillowRib","Pillow",(178,204,190),(0,0,0),(3.5,.36,2.4))
box(P,"Tray",SP,WH,(0,-2.2,0),(4.05,.3,6.3),bev=.07); box(P,"TrayLip",SP,(222,212,198),(0,-2.42,0),(3.7,.16,5.9),bev=.04)
for z in(-1.95,1.95):
    for x in(-1.35,1.35): box(P,"Post","Metal",ST,(x,-3.75,z),(.4,2.7,.4),bev=.06)
    box(P,"Brace","Metal",ST,(0,-2.62,z),(3.1,.26,.42),bev=.05); box(P,"Foot","Metal",ST,(0,-5.42,z*1.25),(3.9,.34,.42),bev=.07)
    for x in(-1.8,1.8):
        box(P,"Fork","Metal",ST,(x,-5.75,z*1.25),(.3,.5,.36),bev=.06); ball(P,"Wheel",SP,BK,(x,-6.13,z*1.25),.37,refl=.06); cyl(P,"Hub","Metal",(120,118,128),(x,-6.13,z*1.25),.14,.8,axis="x")
box(P,"Shelf",SP,WH,(0,-5.08,0),(3.9,.2,5.7),bev=.06)
box(P,"Linen","Fabric",(214,206,206),(.5,-4.68,1.2),(1.9,.6,1.7),bev=.12); box(P,"Linen","Fabric",(226,218,214),(.5,-4.3,1.2),(1.8,.24,1.6),bev=.1)
P="CardHolder"; box(P,"Holder",SP,(236,232,240),(0,0,0),(1.8,1.35,.07),bev=.03); box(P,"Clip","Metal",ST,(-.35,.72,.03),(.14,.34,.16),bev=.03); box(P,"Clip","Metal",ST,(.35,.72,.03),(.14,.34,.16),bev=.03)
P="Bundle"; box(P,"Blanket","Fabric",(240,184,188),(0,0,.5),(2.2,.62,2.3),bev=.24,seg=5); ball(P,"Head",SP,(247,212,160),(0,.12,-1.2),.62)
# ---- monitor on a stand (origin floor)
P="Stand"; box(P,"Base",SP,BK,(0,.18,0),(1.9,.22,1.3),bev=.06); box(P,"Base2",SP,(52,48,54),(0,.36,0),(1.1,.2,.8),bev=.06); cyl(P,"Pole","Metal",(214,206,206),(0,4.1,0),.1,7.6); cyl(P,"Collar","Metal",(150,146,156),(0,4.4,0),.16,.3)
for x in(-.85,.85):
    for z in(-.55,.55): ball(P,"Foot",SP,BK,(x,.09,z),.13)
box(P,"Case",SP,WH,(0,8.4,0),(2.2,1.75,.42),bev=.1); box(P,"Screen",SP,(12,16,22),(0,8.46,.2),(1.86,1.36,.08),bev=.03); box(P,"Led","Neon",(80,255,190),(-.55,7.66,.22),(.42,.08,.05),bev=.02)
# ---- nursery dressing
P="Stacker"; ball(P,"A",SP,(255,255,255),(0,.62,0),.64,s=(1,.95,1)); ball(P,"B",SP,(255,255,255),(0,1.62,0),.5,s=(1,.95,1))
P="ShelfBoard"; box(P,"Board","Wood",(150,84,48),(0,0,0),(1,.24,1.5),bev=.05)
P="Dresser"; box(P,"Body","Wood",(120,62,36),(0,1.9,0),(5,3.8,2.4),bev=.08); box(P,"Top","Wood",(138,76,44),(0,3.9,0),(5.3,.24,2.7),bev=.07); box(P,"Mat","Fabric",(120,138,140),(0,4.2,0),(4.6,.4,2.2),bev=.16)
for i in range(3):
    for s in(-1,1): box(P,"Drawer","Wood",(132,70,40),(s*1.22,.75+i*1.15,1.22),(2.3,1.02,.12),bev=.05); ball(P,"Knob","Metal",(226,190,120),(s*1.22,.75+i*1.15,1.38),.13)
P="Cloud"
for x,y,r in((-2.6,-.3,1.25),(-1,.45,1.75),(.9,.1,1.5),(2.5,-.35,1.2)): ball(P,"Puff",SP,(240,200,158),(x,y,0),r,s=(1,.86,.34))
P="Hill"; ball(P,"Hill",SP,(66,112,44),(0,0,0),1,s=(1,1,.06),seg=56)
P="BookSet"
for i,(w,h,c) in enumerate(((1.0,1.1,(150,140,96)),(.9,1.0,(176,84,52)),(1.0,1.15,(134,120,64)))): box(P,"Bk%d"%i,SP,c,(-1.1+i*1.08,h/2,0),(w,h,1.0),bev=.07)
P="Tower"
for i,c in enumerate(((150,150,90),(200,92,44))): ball(P,"T%d"%i,SP,c,(0,.45+i*.85,0),.46-.05*i)

# ---- hospital bed. origin = mattress top centre of patient; head at -x, near side +z, floor y -2.9
P="Bed"; CR=(226,204,184); DK=(74,62,66)
box(P,"Mat","Fabric",(74,96,110),(-.75,-.36,0),(7.6,.72,4.5),bev=.16,seg=4); box(P,"Sheet","Fabric",(246,240,228),(-.75,-.02,0),(7.5,.1,4.42),bev=.04)
box(P,"Deck",SP,(120,108,112),(-.75,-.86,0),(7.9,.26,4.7),bev=.07)
for z in(-1.95,1.95): box(P,"Beam","Metal",CR,(-.75,-1.55,z),(7.8,.34,.34),bev=.08)
for x in(-3.7,2.3):
    box(P,"Cross","Metal",CR,(x,-1.55,0),(.34,.3,4),bev=.06)
    for z in(-1.95,1.95): box(P,"Leg",SP,DK,(x,-2.0,z),(.4,.7,.4),bev=.07); cyl(P,"Tyre",SP,(34,30,34),(x,-2.5,z),.42,.3,axis="z",refl=.05); cyl(P,"Cap","Metal",(190,186,190),(x,-2.5,z),.2,.36,axis="z")
box(P,"Lift","Metal",(150,142,148),(-.35,-1.2,0),(3,.5,1.6),bev=.08)
def board(x,h):
    plate(P,"Board",SP,CR,(x,-.95,0),rrect(-2.4,0,2.4,h,.3),[rrect(-1.75,h-.72,-.35,h-.34,.18),rrect(.35,h-.72,1.75,h-.34,.18)],.3,bev=.07,plane="zy")
    for z in(-2.35,2.35): cyl(P,"Bumper",SP,(70,66,96),(x,-.95,z),.2,.42)
board(-4.78,2.75); board(3.28,1.5)
def rail(cx,w,z,h=1.27):   # swept side rail: tall one end, curved shoulder, two grip slots
    pts=[(-w/2,0),(w/2,0)]+[(w/2-.28+.28*math.cos(a),h-.28+.28*math.sin(a)) for a in np.linspace(0,math.pi/2,6)]
    for t in np.linspace(0,1,12)[1:]: pts.append((-w/2+(w-.6)*(1-t)**1.0*.62*(1) if t<1 else -w/2, h*(1-.62*t**2.2)))
    g=[(-w/2+.34+(w*.36)*t,h*(.42+.34*math.sin(t*math.pi/2))) for t in np.linspace(0,1,8)]; g2=[(x+.05,y-.27) for x,y in reversed(g)]
    plate(P,"Rail",SP,(84,66,62) if z>0 else CR,(cx,-.92,z),pts,[rrect(w*.02,h-.72,w/2-.3,h-.34,.18),g+g2],.24,bev=.05)
    for x in(-w*.25,w*.25): box(P,"RailArm","Metal",(120,108,110),(cx+x,-.85,z),(.26,.6,.2),bev=.05)
for z in(-2.62,2.62): rail(-2.2,2.9,z); rail(1.55,2.8,z)
box(P,"Pillow","Fabric",(250,240,214),(-3.45,.22,0),(1.9,.5,3.5),bev=.24,seg=5)
# ---- patient: R6 proportions, softened corners
P="Patient"; SH=(150,170,138); SK=(176,112,80)
box(P,"Torso","Fabric",SH,(-1,.5,0),(2,1,2),bev=.06); 
for s in(-1,1):
    box(P,"Leg","Fabric",SH,(.86,.5,s*.5),(1.72,1,.985),bev=.06); box(P,"Foot",SP,SK,(1.86,.5,s*.5),(.3,1.02,1.0),bev=.1)
    box(P,"Arm","Fabric",SH,(-1.13,.5,s*1.5),(1.74,1,.985),bev=.06); box(P,"Hand",SP,SK,(-.13,.5,s*1.5),(.28,1.02,1.0),bev=.1)
GR=(30,92,62)
def stripes(cx,L,zc,zw,n):
    for q in range(5): box(P,"Stripe","Fabric",GR,(cx,.12+q*.19,zc),(L,.05,zw+.03),bev=.01)
    for q in range(n): box(P,"Stripe","Fabric",GR,(cx,.5,zc-zw/2+(q+.5)*zw/n),(L,1.03,.05),bev=.01)
stripes(-1,1.98,0,2,8)
for s in(-1,1): stripes(.86,1.66,s*.5,.985,4); stripes(-1.13,1.7,s*1.5,.985,4)
for s in(-1,1): box(P,"Fold","Fabric",(36,60,48),(-.02,.5,s*.5),(.05,1.035,1.0),bev=.01)
box(P,"Fold","Fabric",(36,60,48),(.8,1.0,0),(1.7,.05,.045),bev=.01)
ball(P,"Head",SP,SK,(-2.75,.72,0),.66,s=(1.02,.95,.95)); ball(P,"Hair",SP,(150,146,148),(-3.0,.78,0),.68,s=(.9,1,1.04))
# ---- room pieces
P="Cabinet"
box(P,"Body",SP,(226,196,160),(0,0,0),(1.7,3.2,5.9),bev=.05)
for i in range(3): z=-1.95+i*1.95; box(P,"Door",SP,(238,212,178),(.9,0,z),(.12,3.05,1.86),bev=.04); box(P,"Handle","Metal",(96,78,70),(1.02,-.75,z+.7),(.12,.95,.1),bev=.04)
box(P,"Lip",SP,(150,108,82),(.02,-1.68,0),(1.8,.14,6.0),bev=.04)
P="VitalsMonitor"; box(P,"Case",SP,(52,30,26),(0,0,0),(.5,2.35,3.5),bev=.09); box(P,"Glass",SP,(8,12,16),(.24,0,0),(.08,2.0,3.16),bev=.03); box(P,"Mount","Metal",(90,86,92),(-.4,-.2,0),(.5,.6,.6),bev=.06); cyl(P,"Pole","Metal",(130,122,126),(-.15,-4.9,0),.12,7.8); cyl(P,"Base",SP,BK,(-.15,-8.7,0),.9,.16)
P="Sharps"; box(P,"Bin",SP,(196,34,36),(0,0,0),(.7,1.1,1.1),bev=.1); box(P,"Lid",SP,(240,196,64),(0,.6,0),(.76,.16,1.16),bev=.05)
P="Outlets"; box(P,"Plate",SP,(214,196,178),(0,0,0),(.1,.6,1.9),bev=.04)
for i,c in enumerate(((236,232,226),(66,110,190),(120,70,160))): box(P,"Port%d"%i,SP,c,(.08,0,.6-i*.6),(.08,.28,.4),bev=.03)
P="Nightstand"; box(P,"Body","Wood",(150,88,52),(0,-1.55,0),(2.5,2.7,2.0),bev=.07); box(P,"Top","Wood",(176,108,64),(0,-.12,0),(2.8,.22,2.3),bev=.06)
for y in(-.85,-1.95): box(P,"Drawer","Wood",(164,98,58),(0,y,1.02),(2.2,.95,.1),bev=.04); box(P,"Pull","Metal",(214,180,120),(0,y,1.12),(.7,.1,.12),bev=.04)
P="Flowers"; lathe(P,"Vase",SP,(206,228,226),(0,0,0),[(.0,0),(.34,0),(.36,.1),(.3,.55),(.33,1.05),(.38,1.12)],tr=.45); lathe(P,"Water",SP,(180,214,214),(0,.04,0),[(.28,0),(.28,.6)],tr=.5)
for i in range(7):
    a=i*2.4; r=.14+.13*(i%3); t=(math.cos(a)*r*1.7,2.0+.22*(i%3),math.sin(a)*r*1.7); tube(P,"Stem",SP,(84,130,66),[(math.cos(a)*.1,.1,math.sin(a)*.1),(math.cos(a)*.12,.9,math.sin(a)*.12),(t[0]*.7,1.5,t[2]*.7),t],.035,res=2)
    col=((214,62,52),(238,150,58),(226,92,60))[i%3]; q=lambda c,k=i:1+.12*math.cos(5*math.atan2(c.y,c.x)+k)*(1-abs(c.z)); ball(P,"Bloom%d"%(i%3),SP,col,t,.27,s=(1,.92,1),disp=q,seg=20)
P="Hair"; HC=(100,58,38)
def swirl(c,k=11,a=.035): return 1+a*math.cos(k*math.atan2(c.y,c.x)+4*c.z)
ball(P,"Hair",SP,HC,(0,0,0),.86,s=(1,.98,1),disp=lambda c:swirl(c,18,.022),seg=60); ball(P,"Bun",SP,(110,64,42),(-.28,.98,0),.52,s=(1.05,.88,1.05),disp=lambda c:swirl(c,9,.07),seg=48)
for i in range(16):
    a=i*2*math.pi/16; tube(P,"Strand",SP,(136,80,52),[(math.cos(a)*.88,-.12,math.sin(a)*.88),(math.cos(a)*.84,.36,math.sin(a)*.84),(math.cos(a)*.52-.1,.72,math.sin(a)*.52),(-.25+math.cos(a)*.25,.86,math.sin(a)*.25)],.045,res=2,taper=True)
for i in range(3): tube(P,"Wisp",SP,HC,[(.55,.0,.66-.1*i),(.72,-.35,.72-.1*i),(.7,-.75,.66-.1*i),(.62-.05*i,-1.1,.6)],.03,res=2,taper=True)
P="CeilingPanel"; box(P,"Frame",SP,(240,226,200),(0,.02,0),(3.9,.16,5.0),bev=.03); box(P,"Glow","Neon",(255,246,226),(0,-.07,0),(3.55,.08,4.65),bev=.02)

res={}; tri=0
for p,g in PROPS.items():
    L=[]
    for (name,mat,col,tr,refl),ch in g.items():
        V=np.concatenate([c[0] for c in ch]); o=0; F=[]
        for v,f in ch: F.append(f.astype("i8")+o); o+=len(v)
        F=np.concatenate(F); assert len(V)<60000; lo,hi=V[:,:3].min(0),V[:,:3].max(0); k=float((hi-lo).max())/65535; mid=(lo+hi)/2
        r=np.zeros(len(V),dtype=[("p","<u2",3),("n","i1",3)]); r["p"]=np.round((V[:,:3]-lo)/k); r["n"]=np.round(V[:,3:]*127); tri+=len(F)
        L.append(dict(name=name,mat=mat,col=col,tr=tr,refl=refl,vn=len(V),fn=len(F),lo=lo.tolist(),k=k,mid=mid.tolist(),b64=base64.b64encode(r.tobytes()+F.astype("<u2").tobytes()).decode()))
    res[p]=L
json.dump(res,open(OUT,"w")); print("PROPS",len(res),"pieces",sum(map(len,res.values())),"tris",tri)
