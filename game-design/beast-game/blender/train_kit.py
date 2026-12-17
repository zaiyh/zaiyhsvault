# Small modelling kit for the haunted train: every face is mapped to a region of the trim sheets (regions.json from train_art.py).
import bpy, bmesh, math, os, sys, json, random
import numpy as np
from mathutils import Vector as V, Matrix as Mx
A=sys.argv[sys.argv.index("--")+1:]; OUT=A[0]; rnd=random.Random(7); pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
REG=json.load(open(os.path.join(OUT,"regions.json"))); SKULL=np.load(os.path.join(OUT,"skull.npy"))
T,R=lambda x,y,z: Mx.Translation((x,y,z)), lambda a,ax: Mx.Rotation(math.radians(a),4,ax)
S=lambda x,y=None,z=None: Mx.Diagonal((x,y or x,z or x,1))
GRAIN={"floor","wood","board","varnish","brass","steel","iron","sleeper","rib","cable","rust"}     # u must follow the long side
MAT={}; IMG={}
for a in ("Train","Tunnel"):
    m=bpy.data.materials.new("M_"+a); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    def tex(k,cs="sRGB"): t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(os.path.join(OUT,f"T_{a}_{k}.png")); t.image.colorspace_settings.name=cs; return t
    nt.links.new(tex("BC").outputs[0],b.inputs["Base Color"]); nt.links.new(tex("E").outputs[0],b.inputs["Emission Color"]); t=tex("N","Non-Color"); nm=nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(t.outputs[0],nm.inputs["Color"]); nt.links.new(nm.outputs[0],b.inputs["Normal"])
    b.inputs["Emission Strength"].default_value=1; b.inputs["Roughness"].default_value=.62; MAT[a]=m; IMG[a]=(t,os.path.join(OUT,f"T_{a}_Ngl.png"))
class B:
    def __init__(s,atlas): s.bm=bmesh.new(); s.uv=s.bm.loops.layers.uv.new("UVMap"); s.reg=REG[atlas]; s.atlas=atlas; s.st=[Mx.Identity(4)]
    def at(s,*m):                                          # with-block: local transform
        class K:
            def __enter__(k):
                q=s.st[-1].copy()
                for x in m: q=q@x
                s.st.append(q)
            def __exit__(k,*a): s.st.pop()
        return K()
    def v(s,p): return s.bm.verts.new(s.st[-1]@V(p))
    def face(s,vs,uvs,r,smooth=False):                     # uvs in 0..1 of the region
        if s.st[-1].determinant()<0: vs,uvs=vs[::-1],uvs[::-1]
        try: f=s.bm.faces.new(vs)
        except ValueError: return
        f.smooth=smooth; q=s.reg[r]
        for l,(a,b) in zip(f.loops,uvs): l[s.uv].uv=(q[0]+(q[2]-q[0])*min(1,max(0,a)),q[1]+(q[3]-q[1])*min(1,max(0,b)))
    def surf(s,P,U,W,r,smooth=False,wrap=False):           # P[i][j] points, normal dI x dJ; U[i],W[j] in tiles, mirrored so long runs have no seam
        n,m=len(U)-1,len(W)-1; vs=[[s.v(P[i][j]) for j in range(m+1)] for i in range(n+(0 if wrap else 1))]
        if wrap: vs.append(vs[0])
        def tc(a,b):
            k=math.floor((a+b)/2); g=lambda t: (1-(t-k)) if k%2 else t-k; return g(a),g(b)
        for i in range(n):
            a,b=tc(U[i],U[i+1])
            for j in range(m): c,d=tc(W[j],W[j+1]); s.face([vs[i][j],vs[i+1][j],vs[i+1][j+1],vs[i][j+1]],[(a,c),(b,c),(b,d),(a,d)],r,smooth)
    def quad(s,o,eu,ev,r,fit=False):                       # rectangle with normal eu x ev
        o,eu,ev=V(o),V(eu),V(ev); lu,lv=eu.length,ev.length
        if lu<1e-5 or lv<1e-5: return
        mu,mv=s.reg[r][4:]
        if r in GRAIN and lv>lu*1.01: o,eu,ev,lu,lv=o+eu,ev,-eu,lv,lu        # turn the picture 90 degrees
        def br(l,m):
            if fit: n=max(1,round(l/m)); return [i/n for i in range(n+1)],[float(i) for i in range(n+1)]
            t=l/m
            if t<=1: a=rnd.random()*(1-t); return [0,1],[a,a+t]
            c=[float(i) for i in range(math.ceil(t-1e-6))]+[t]; return [x/t for x in c],c
        (fu,U),(fv,W)=br(lu,mu),br(lv,mv); s.surf([[o+eu*a+ev*b for b in fv] for a in fu],U,W,r)
    def box(s,x0,x1,y0,y1,z0,z1,r,faces="xXyYzZ",b=0,fit="",alt={}):
        F={"X":((1,0,0),(0,1,0),(0,0,1)),"x":((-1,0,0),(0,-1,0),(0,0,1)),"Y":((0,1,0),(-1,0,0),(0,0,1)),"y":((0,-1,0),(1,0,0),(0,0,1)),"Z":((0,0,1),(1,0,0),(0,1,0)),"z":((0,0,-1),(1,0,0),(0,-1,0))}
        x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); z0,z1=sorted((z0,z1))
        c=V(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); h=V(((x1-x0)/2,(y1-y0)/2,(z1-z0)/2)); d=lambda a: abs(a.x)*h.x+abs(a.y)*h.y+abs(a.z)*h.z; b=min(b,min(h)*.9)
        for k in faces:
            n,u,w=map(V,F[k]); hu,hw=d(u)-b,d(w)-b; s.quad(c+n*d(n)-u*hu-w*hw,u*2*hu,w*2*hw,alt.get(k,r),k in fit)
        if b:                                              # 12 chamfers + 8 corners
            for i in range(3):
                j,k=(i+1)%3,(i+2)%3
                for sj in (-1,1):
                    for sk in (-1,1):
                        p,q,e=V((0,0,0)),V((0,0,0)),V((0,0,0)); p[j],p[k]=sj*h[j],sk*(h[k]-b); q[j],q[k]=sj*(h[j]-b),sk*h[k]; e[i]=h[i]-b
                        L=[c+p-e,c+p+e,c+q+e,c+q-e]; s.poly(L if sj*sk<0 else L[::-1],r)
            for a in range(8):
                g=V([1 if a>>i&1 else -1 for i in range(3)]); L=[c+V([g[i]*(h[i]-(0 if i==m else b)) for i in range(3)]) for m in range(3)]; s.poly(L if g[0]*g[1]*g[2]>0 else L[::-1],r)
    def poly(s,P,r,smooth=False):                          # flat polygon, planar mapping
        P=[V(p) for p in P]; n=(P[1]-P[0]).cross(P[2]-P[1]); n=n.normalized() if n.length>1e-9 else V((0,0,1)); u=max((P[i+1]-P[i] for i in range(len(P)-1)),key=lambda e:e.length).normalized(); w=n.cross(u)
        a,b=[p.dot(u) for p in P],[p.dot(w) for p in P]; mu,mv=s.reg[r][4:]; mu,mv=max(mu,max(a)-min(a)),max(mv,max(b)-min(b)); oa,ob=rnd.random()*(mu-max(a)+min(a)),rnd.random()*(mv-max(b)+min(b))
        s.face([s.v(p) for p in P],[((x-min(a)+oa)/mu,(y-min(b)+ob)/mv) for x,y in zip(a,b)],r,smooth)
    def prism(s,P,h,r):                                    # polygon in local XY (ccw), extruded z 0..h
        s.poly([(x,y,h) for x,y in P],r); s.poly([(x,y,0) for x,y in P[::-1]],r)
        for (a,b),(c,d) in zip(P,P[1:]+P[:1]): s.quad((a,b,0),(c-a,d-b,0),(0,0,h),r)
    def cyl(s,p0,p1,r0,r,r1=None,n=12,caps="01",tu=None,cr=None,cfit=False,lg=None):     # lg: picture's u runs along the axis
        p0,p1=V(p0),V(p1); ax=p1-p0; L=ax.length; ax.normalize(); r1=r0 if r1 is None else r1; x=ax.cross(V((0,0,1))); x=V((1,0,0)) if x.length<1e-3 else x.normalized(); y=ax.cross(x); mu,mv=s.reg[r][4:]
        lg=(r in GRAIN) if lg is None else lg; mu,mv=(mv,mu) if lg else (mu,mv); tu=tu or max(1,round(2*pi*max(r0,r1)/mu)); n=max(tu,round(n/tu)*tu); t=L/mv; W=[0.,t] if t<=1 else [float(i) for i in range(math.ceil(t-1e-6))]+[t]
        pt=lambda i,q: p0+ax*L*q+(x*math.cos(2*pi*i/n)+y*math.sin(2*pi*i/n))*(r0+(r1-r0)*q); U=[i*tu/n for i in range(n+1)]
        vs=[[s.v(pt(i,w/t)) for w in W] for i in range(n)]; tc=lambda a,b: (lambda k: [(1-(z-k)) if k%2 else z-k for z in (a,b)])(math.floor((a+b)/2))
        for i in range(n):
            a,b=tc(U[i],U[i+1]); I=(i+1)%n
            for j in range(len(W)-1): c,d=tc(W[j],W[j+1]); uv=[(a,c),(b,c),(b,d),(a,d)]; s.face([vs[i][j],vs[I][j],vs[I][j+1],vs[i][j+1]],[(q,p) for p,q in uv] if lg else uv,r,True)
        for c,q,rr in (("0",0,r0),("1",1,r1)):
            if c in caps and rr>1e-4:
                ring=[pt(i,q) for i in range(n)]; ring=ring if q else ring[::-1]
                if cfit: o=p0+ax*L*q; up=V((0,0,1)) if abs(ax.z)<.9 else V((1,0,0)); rt=up.cross(ax if q else -ax).normalized(); s.face([s.v(p) for p in ring],[(.5+(p-o).dot(rt)/rr/2,.5+(p-o).dot(up)/rr/2) for p in ring],cr or r)
                else: s.poly(ring,cr or r)
    def lathe(s,prof,r,n=16,tu=None,tv=None,sq=lambda a,z:1):              # (radius,z) profile about local z, bottom to top
        L=[0]
        for a,b in zip(prof,prof[1:]): L.append(L[-1]+math.dist(a,b))
        mu,mv=s.reg[r][4:]; tu=tu or max(1,round(2*pi*max(p[0] for p in prof)/mu)); n=max(tu,round(n/tu)*tu); tv=tv or min(1,L[-1]/mv)
        P=[[(max(q,5e-4)*sq(2*pi*i/n,z)*math.cos(2*pi*i/n),max(q,5e-4)*sq(2*pi*i/n,z)*math.sin(2*pi*i/n),z) for q,z in prof] for i in range(n)]; s.surf(P,[i*tu/n for i in range(n+1)],[l/L[-1]*tv for l in L],r,True,wrap=True)
    def tube(s,pts,rad,r,n=6,caps=True):
        pts=[V(p) for p in pts]; mu,mv=s.reg[r][4:]; ref=None; rings=[]
        for i,p in enumerate(pts):
            d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); ref=ref or (V((0,0,1)) if abs(d.z)<.8 else V((1,0,0))); x=d.cross(ref).normalized(); ref=x.cross(d)
            q=rad[i] if isinstance(rad,list) else rad; rings.append([p+(x*math.cos(2*pi*k/n)+ref*math.sin(2*pi*k/n))*q for k in range(n)])
        vs=[[s.v(p) for p in g] for g in rings]; h=min(1,2*pi*(max(rad) if isinstance(rad,list) else rad)/mv)
        for i in range(len(pts)-1):
            d=min(1,(pts[i+1]-pts[i]).length/mu); a=rnd.random()*(1-d)
            for k in range(n): s.face([vs[i+1][k],vs[i+1][(k+1)%n],vs[i][(k+1)%n],vs[i][k]],[(a+d,h*k/n),(a+d,h*(k+1)/n),(a,h*(k+1)/n),(a,h*k/n)],r,True)
        if caps: s.poly(rings[0],r); s.poly(rings[-1][::-1],r)
    def dome(s,p,n,rad,r,k=6,h=.6):                        # rivet / bolt head / knob
        p,n=V(p),V(n).normalized(); x=n.orthogonal().normalized(); y=n.cross(x); c=lambda q,z:[p+(x*math.cos(2*pi*i/k)+y*math.sin(2*pi*i/k))*rad*q+n*rad*z for i in range(k)]
        a,b=[s.v(q) for q in c(1,0)],[s.v(q) for q in c(.6,h)]
        for i in range(k): j=(i+1)%k; s.face([a[i],a[j],b[j],b[i]],[(.45,.45),(.5,.45),(.5,.5),(.45,.5)],r,True)
        s.face(b,[(.45+.05*math.cos(i),.5+.05*math.sin(i)) for i in range(k)],r,True)
    def rivets(s,p0,p1,step,n,r="iron",rad=.018):
        p0,p1=V(p0),V(p1); k=max(1,round((p1-p0).length/step))
        for i in range(k+1): s.dome(p0.lerp(p1,i/k),n,rad,r,5)
    def skull(s,n,depth,r="bone"):                         # our skull as a relief in the local YZ plane, about -1..1, facing +X
        H,M=SKULL; N=H.shape[0]; g=lambda a,i,j: float(a[min(N-1,int((1-j/n)*(N-1))),min(N-1,int(i/n*(N-1)))]); vs={}
        def pt(i,j):
            if (i,j) not in vs: vs[i,j]=s.v((g(H,i,j)*depth*min(1,g(M,i,j)*2)-.02,i/n*2-1,j/n*2-1))
            return vs[i,j]
        for i in range(n):
            for j in range(n):
                q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
                if sum(g(M,*c)>.35 for c in q)>=2: s.face([pt(*c) for c in q],[(a/n,b/n) for a,b in q],r,True)
    def gash(s,o,u,n,L,k=4,gap=.11,w=.035):                # k claw slashes: bright torn rim, black slit, curled slivers
        o,u,n=V(o),V(u).normalized(),V(n).normalized(); c=n.cross(u); dark,rim=("soot","gash") if "soot" in s.reg else ("cable","rock")
        for i in range(k):
            l=L*(1-.18*abs(i-(k-1)/2)); st=o+c*gap*i+u*rnd.uniform(0,.12); m=7
            def lens(wd,off):
                f=[st+u*l*t/m+c*(gap*.35*math.sin(t*.7+i*.5))+n*off for t in range(m+1)]; W=[wd*math.sin(pi*min(1,(t+.15)/(m+.3)))**.6 for t in range(m+1)]; return [p-c*q for p,q in zip(f,W)],[p+c*q for p,q in zip(f,W)]
            (a,b),(p,q)=lens(w*1.5,.004),lens(w*.8,.010)
            for t in range(m):
                for x,y,r in ((a,b,rim),(p,q,dark)): s.poly([x[t],x[t+1],y[t+1],y[t]],r)
                if t%2 and rim=="gash": e=a[t]+n*.035-c*.02; s.poly([a[t],a[t+1],e],"gash"); s.poly([e,a[t+1],a[t]],"gash")
    def finish(s,name):
        me=bpy.data.meshes.new(name); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); s.bm.normal_update(); me.materials.append(MAT[s.atlas]); s.bm.to_mesh(me); s.bm.free(); me.calc_loop_triangles(); co=[v.co for v in me.vertices]
        print(f"{name}: {len(me.loop_triangles)} tris  "+"  ".join(f"{'xyz'[i]} {min(c[i] for c in co):.2f}..{max(c[i] for c in co):.2f}" for i in range(3)),flush=True); return ob
