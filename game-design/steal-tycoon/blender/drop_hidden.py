"""Takes the faces nobody can ever see out of a model made of blocks (buried in walls, inside frames), so it looks the same with fewer triangles.
zaiyh 2026-12-24: "yes, slim down the lab glass". Nothing on flat surfaces could go (342 of 73,798): the triangles are rounded corners.
blender.exe -b -P drop_hidden.py -- find <in.fbx> <work> <k> <n>     k = 0..n-1 at the same time: faces whose every line of sight ends in a solid part
                                 -- aim  <in.fbx> <work> <k> <n>     40 s of cameras aiming at those faces; what shows stays in. Repeat until almost nothing is new
                                 -- cut  <in.fbx> <work> <out.fbx>   removes the rest, checks that every other face is unchanged
                                 -- pix  <in.fbx> <work> <out.fbx> <k> <n>   the same pictures of old and new, counts pixels that differ
The lab (it has an Interior material) gets cameras inside too; any other prop gets cameras around its box. The work folder starts empty.
Not for Meshy models: they are one skin, nothing is buried (six machines measured 2026-12-24: 0 to 2%)."""
import bpy,bmesh,sys,math,time,random,glob
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
MODE,f,out,*A=sys.argv[sys.argv.index('--')+1:]
if MODE in ('find','aim'):
    k,n=map(int,A)
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
    o=[o for o in bpy.data.objects if o.type=='MESH'][0]; me=o.data; M=o.matrix_world
    V=[M@v.co for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]
    # touching parts share exact planes, which rays skip: move every separate part by its own random 0.1-0.2 mm (only in this test)
    par=list(range(len(V))); 
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    at={}
    for j,v in enumerate(V):
        q=at.setdefault((round(v.x,5),round(v.y,5),round(v.z,5)),j); par[find(j)]=find(q)
    for fc in F:
        r0=find(fc[0]); par[find(fc[1])]=r0; par[find(fc[2])]=r0
    J={}; rj=random.Random(7)
    for j in range(len(V)):
        r0=find(j)
        if r0 not in J: J[r0]=Vector((rj.gauss(0,1),rj.gauss(0,1),rj.gauss(0,1))).normalized()*rj.uniform(1e-4,2e-4)
        V[j]=V[j]+J[r0]
    glass=[i for i,m in enumerate(me.materials) if m.name.startswith('Glass')]
    P=[f for f,p in zip(F,me.polygons) if p.material_index not in glass]     # glass is see-through: never hides anything
    T=BVHTree.FromPolygons(V,P,all_triangles=True)
    D=[]                                                                     # 96 even directions on a sphere
    for i in range(96):
        z=1-2*(i+.5)/96; a=math.pi*(1+5**.5)*i; r=(1-z*z)**.5; D.append(Vector((r*math.cos(a),r*math.sin(a),z)))
    FREE=0.12; EPS=0.0004                                                    # a camera has to be at least 12 cm away in open air
    TESTS=[Vector((.31,.52,.795)).normalized(),Vector((-.61,.23,.758)).normalized(),Vector((.17,-.71,.683)).normalized()]
    PF=[find(f[0]) for f in P]; E={}; at2={}                                 # which part each face belongs to; parts with loose edges (sign letters) are not solids
    for v,r in zip(P,PF):
        w=[at2.setdefault((r,round(V[j].x,5),round(V[j].y,5),round(V[j].z,5)),j) for j in v]
        for x,y in ((0,1),(1,2),(2,0)): e=(min(w[x],w[y]),max(w[x],w[y]),r); E[e]=E.get(e,0)+1
    OPEN={e[2] for e,c in E.items() if c%2}
    def inside(p):                                                           # in a solid: leaves some closed part more often than it enters it, 2 of 3 directions
        yes=0
        for d in TESTS:
            q=p.copy(); n={}
            for _ in range(200):
                h=T.ray_cast(q,d)
                if h[0] is None: break
                r=PF[h[2]]; n[r]=n.get(r,0)+(1 if h[1].dot(d)>0 else -1); q=h[0]+d*2e-5
            yes+=any(c>0 and r not in OPEN for r,c in n.items())
        return yes>=2
    def sees(p,d):
        h=T.ray_cast(p,d)
        if h[0] is None: return True
        return h[3]>FREE and h[1].dot(d)<0                                   # front of something; its back = we started inside a solid
    if MODE=='find':
        hid=[];t0=time.time();rays=0
        for i in range(k,len(F),n):
            a,b,c=(V[j] for j in F[i]); nr=(b-a).cross(c-a)
            if nr.length<1e-12: continue
            nr.normalize(); L=max((b-a).length,(c-b).length,(a-c).length); m=max(2,min(24,int(L/0.08)+1))
            dirs=[d for d in D if d.dot(nr)>0.03]; dirs.sort(key=lambda d:-d.dot(nr))
            pts=[]
            for u in range(m+1):
                for v in range(m+1-u):
                    w=m-u-v; q=(a*(u+.02)+b*(v+.02)+c*(w+.02))/(m+.06); pts.append(q+nr*EPS)
            pts=[q for q in pts if not inside(q)]; random.Random(i).shuffle(pts); vis=False
            for d in dirs:
                for q in pts:
                    if sees(q,d): vis=True; break
                if vis: break
            if not vis: hid.append(i)
        np.save(f'{out}/hid_{k}.npy',np.array(hid)); print('part',k,'hidden',len(hid),'of',len(range(k,len(F),n)),round(time.time()-t0),'s')

    else:
        T_id=[i for i,p in enumerate(me.polygons) if p.material_index not in glass]; LAB=any(m.name.startswith('Interior') for m in me.materials)
        lo=Vector([min(v[t] for v in V) for t in range(3)]); hi=Vector([max(v[t] for v in V) for t in range(3)])
        H=np.unique(np.concatenate([np.load(g) for g in glob.glob(out+'/hid_*.npy')])); R=random.Random(int(time.time())+k); t0=time.time()
        cams=[]
        while len(cams)<700:                                                     # around it, inside both floors, on the stairs, and close to the walls
            t=R.random()
            q=Vector((R.uniform(-9.8,9.8),R.uniform(.4,15.6),R.choice((R.uniform(.4,3.9),R.uniform(4.4,8.1))))) if t<.4 else Vector((R.uniform(-17,20),R.uniform(-8,23),R.uniform(.1,14))) if t<.7 else Vector((R.uniform(-11.2,14),R.uniform(-1.6,17),R.uniform(.1,11)))
            if not LAB: g=.05 if t<.3 else .6 if t<.6 else 5; q=Vector((R.uniform(lo.x-g,hi.x+g),R.uniform(lo.y-g,hi.y+g),R.uniform(lo.z+.02,hi.z+g)))
            if not inside(q): cams.append(q)
        bad={}; rays=0; done=set(int(i) for g in glob.glob(out+'/seen_*.npy') for i in np.load(g)); todo=[int(i) for i in H if int(i) not in done][k::n]; rounds=0
        def shot(q,p,i):
            global rays
            d=p-q; L=d.length; d.normalize(); rays+=1
            for _ in range(20):
                h=T.ray_cast(q,d)
                if h[0] is None or h[3]>L+3e-4 or (abs(h[3]-L)<=3e-4 and T_id[h[2]]==i): return True
                if h[1].dot(d)<=0 or h[3]>L-3e-4: return False
                q=h[0]+d*1e-5; L=(p-q).length                                     # the back of a surface is invisible in the game: look on through it
            return False
        def real(q,p,i):                                                         # a lone ray can slip through a hairline crack: nudge the camera 1 mm, 10 times
            j=lambda r: Vector((R.uniform(-r,r),R.uniform(-r,r),R.uniform(-r,r)))
            return sum(shot(q+j(1e-3),p+j(5e-5),i) for _ in range(10))>=5
        G={}
        for i in todo:
            a,b,c=(V[j] for j in F[i]); nr=(b-a).cross(c-a).normalized(); G[i]=(a,b,c,nr,(a+b+c)/3)
        while time.time()-t0<40:                                                 # every round: 12 far cameras and 12 close ones per face, always new spots
            rounds+=1; some=R.sample(cams,180)
            for i in todo:
                if i in bad: continue
                a,b,c,nr,ce=G[i]; m=0
                for q in R.sample(some,40):
                    if (q-ce).dot(nr)<=0: continue
                    u,v=sorted((R.random(),R.random())); m+=1
                    p=a*u+b*(v-u)+c*(1-v)
                    if shot(q,p,i) and real(q,p,i): bad[i]=1; break
                    if m==12: break
                if i in bad: continue
                for _ in range(12):
                    u,v=sorted((R.random(),R.random())); p=a*u+b*(v-u)+c*(1-v)
                    d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()
                    if d.dot(nr)<0: d=-d
                    q=p+d*R.uniform(.12,1.2)
                    if q.z>lo.z+.02 and shot(q,p,i) and real(q,p,i) and not inside(q): bad[i]=2; break
        np.save(f'{out}/seen_{int(time.time())}_{k}.npy',np.array(sorted(bad)))
        print('part',k,'rounds',rounds,'rays',rays,'faces that show',len(bad),'of',len(todo),round(time.time()-t0),'s')

elif MODE=='cut':
    fo=A[0]
    def load(p):
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=p); return [o for o in bpy.data.objects if o.type=='MESH'][0]
    def table(o):
        me=o.data; n=len(me.polygons); co=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',co); li=np.empty(n*3,'i'); me.loops.foreach_get('vertex_index',li)
        uv=np.empty(n*6,'f'); me.uv_layers[0].data.foreach_get('uv',uv); nr=np.empty(n*9,'f'); me.corner_normals.foreach_get('vector',nr); mi=np.empty(n,'i'); me.polygons.foreach_get('material_index',mi)
        vc=np.zeros(n*12,'f'); ca=me.color_attributes[0] if me.color_attributes else None
        if ca: assert ca.domain=='CORNER'; ca.data.foreach_get('color',vc)
        nm=[m.name for m in me.materials]; return co.reshape(-1,3)[li].reshape(n,9),uv.reshape(n,6),nr.reshape(n,9),[nm[i] for i in mi],nm,vc.reshape(n,12)
    H=np.unique(np.concatenate([np.load(g) for g in glob.glob(out+'/hid_*.npy')])); W=np.unique(np.concatenate([np.load(g) for g in glob.glob(out+'/seen_*.npy')])); go=np.setdiff1d(H,W).astype(int)
    o=load(f); A=table(o); keep=np.ones(len(A[0]),bool); keep[go]=False
    # lab_pod.py leaves the shell's own ground floor and upstairs doorstep in exactly the same plane as the real floor on top: they flickered through it
    co=A[0].reshape(-1,3,3); mt=np.array(A[3]); up=np.cross(co[:,1]-co[:,0],co[:,2]-co[:,0])[:,2]>0; flat=lambda z:(abs(co[:,:,2]-z)<1e-3).all(1)&up
    twin=((flat(.30)&(mt=='Interior'))|(flat(4.30)&(mt=='Shell')))&('Interior' in A[4]); print('CUT doubled floor faces',(twin&keep).sum()); keep&=~twin; go=np.flatnonzero(~keep)
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in go],context='FACES'); bm.to_mesh(o.data); bm.free(); o.data.normals_split_custom_set(A[2][keep].reshape(-1,3).tolist())   # Blender moves the normals when neighbours go
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.export_scene.fbx(filepath=fo,use_selection=True,apply_unit_scale=True,bake_space_transform=False,mesh_smooth_type='FACE',add_leaf_bones=False)
    B=table(load(fo)); print('CUT',len(A[0]),'->',len(B[0]),'removed',len(go),'order of slots same',A[4]==B[4],B[4])
    ok=len(B[0])==keep.sum()
    if ok: print('CUT biggest change: corners',abs(A[0][keep]-B[0]).max(),'pictures',abs(A[1][keep]-B[1]).max(),'normals',abs(A[2][keep]-B[2]).max(),'painted shadow',abs(A[5][keep]-B[5]).max(),'materials same',[m for m,k in zip(A[3],keep) if k]==B[3])
    from collections import Counter
    print('CUT removed by material',Counter(m for m,k in zip(A[3],keep) if not k).most_common())
elif MODE=='pix':
    a,b=f,A[0]; k,n=map(int,A[1:])
    R=random.Random(11); cams=[]
    for i in range(20): t=R.uniform(0,2*math.pi); r=R.uniform(13,22); cams.append((Vector((r*math.cos(t),8+r*math.sin(t),R.uniform(1.6,12))),Vector((R.uniform(-6,6),8,R.uniform(1,7)))))   # around it
    for i in range(20): z=R.choice((2.0,6.0)); cams.append((Vector((R.uniform(-8.5,8.5),R.uniform(1.5,14),z)),Vector((R.uniform(-10,10),R.choice((0,16)),z+R.uniform(-1,1.4)))))                # inside
    for x in (-7.3,-4.7,7.3): cams+= [(Vector((x+d,-1.3,z)),Vector((x,0,z+.4))) for d in (-1.2,.9) for z in (1.7,)]                                                                        # nose to the windows
    for y in (3.2,6.4): cams+= [(Vector((-11.6,y+d,1.7)),Vector((-10.2,y,2.4))) for d in (-1.2,.9)]
    cams+=[(Vector((-5.2,.9,1.8)),Vector((-7.6,.1,2.6))),(Vector((-9.4,5,2)),Vector((-10.2,7.5,3.2))),(Vector((12,2,4)),Vector((11,9,5))),(Vector((13.5,9.6,6)),Vector((9,9.6,6))),(Vector((0,-3,2)),Vector((0,0,4))),(Vector((0,-6,2)),Vector((0,0,9)))]
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=a); o=[o for o in bpy.data.objects if o.type=='MESH'][0]; LAB=any(m.name.startswith('Interior') for m in o.data.materials)
    if not LAB:                                                                  # a prop: 20 walking around it, 20 close, 16 with the nose on it
        X=np.array([o.matrix_world@v.co for v in o.data.vertices]); lo,hi=X.min(0),X.max(0); mid=(lo+hi)/2; r0=float(np.hypot(*(hi-lo)[:2]))/2; top=float(hi[2]-lo[2]); cams=[]
        for j in range(56):
            t=2*math.pi*(j*.618%1); r=r0+(R.uniform(2,7) if j<20 else R.uniform(.5,1.6) if j<40 else R.uniform(.1,.4)); q=Vector((mid[0]+r*math.cos(t),mid[1]+r*math.sin(t),lo[2]+(R.uniform(.5,top+3) if j<40 else R.uniform(.3,top))))
            cams.append((q,Vector((mid[0]+R.uniform(-.3,.3)*(hi-lo)[0],mid[1]+R.uniform(-.3,.3)*(hi-lo)[1],lo[2]+top*R.uniform(.15,.85)))))
    def scene(f):
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; d=s.display; d.shading.light='STUDIO'; d.shading.color_type='MATERIAL'
        d.shading.show_backface_culling=True; d.shading.show_cavity=False; d.shading.show_shadows=False; d.render_aa='OFF'; s.render.resolution_x,s.render.resolution_y=1920,1080; s.render.film_transparent=True; s.view_settings.view_transform='Standard'
        C={'Shell':(.9,.9,.9,1),'Trim':(.9,.1,.1,1),'Accent':(.1,.9,.1,1),'Glow':(.1,.9,.9,1),'Hazard':(.9,.9,.1,1),'Floor':(.3,.3,.9,1),'Lamp':(1,.5,0,1),'Interior':(.7,.2,.9,1),'Glass':(.5,.8,1,.25)}
        for j,m in enumerate(sorted(bpy.data.materials,key=lambda m:m.name)): q=j*.618%1*6.283; m.diffuse_color=C[m.name.split('.')[0]] if LAB or m.name.startswith('Glass') else (.5+.4*math.cos(q),.5+.4*math.cos(q+2.1),.5+.4*math.cos(q+4.2),1)
        # lab_pod.py leaves two ground floors in the same plane (Floor and Interior): which one shows is a coin toss, so one goes in both pictures
        me=[o for o in bpy.data.objects if o.type=='MESH'][0].data; bm=bmesh.new(); bm.from_mesh(me); nm=[m.name.split('.')[0] for m in me.materials]
        bmesh.ops.delete(bm,geom=[q for q in bm.faces if LAB and nm[q.material_index]=='Interior' and q.normal.z>.99 and abs(q.calc_center_median().z-.3)<1e-3],context='FACES'); bm.to_mesh(me); bm.free()
        c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c; c.data.sensor_width=36; c.data.lens=18/math.tan(math.radians(40)); c.data.clip_start=.05; return s,c
    def shoot(f,tag):
        s,c=scene(f); r=[]
        for i,(p,t) in list(enumerate(cams))[k::n]:
            c.location=p; c.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler(); s.render.filepath=f'{out}/{tag}_{i:02d}.png'; bpy.ops.render.render(write_still=True)
            im=bpy.data.images.load(s.render.filepath); px=np.empty(len(im.pixels),'f'); im.pixels.foreach_get(px); r.append((i,px)); bpy.data.images.remove(im)
        return r
    for (i,x),(_,y) in zip(shoot(a,'old'),shoot(b,'new')):
        d=abs(x-y).reshape(-1,4).max(1); w=int((d>.02).sum()); print('part cam',i,'pixels that differ',w,'biggest',round(float(d.max()),3))
