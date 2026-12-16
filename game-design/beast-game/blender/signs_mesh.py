# Wooden station signs + trophy wall with the artwork of signs_art.py. blender.exe -b -P signs_mesh.py -- <abs out_signs>
# Metres, Z up, pivot on the floor (signs) or bottom centre of the back (wall); the front faces +X.
import bpy, bmesh, math, os, sys
OUT=sys.argv[sys.argv.index("--")+1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def build(name,tex,fn,glow):
    me=bpy.data.meshes.new(name); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); bm=bmesh.new(); uv=bm.loops.layers.uv.new("UVMap"); fn(bm,uv); bm.normal_update(); bm.to_mesh(me); bm.free()
    m=bpy.data.materials.new("M_"+name[3:]); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(os.path.join(OUT,tex))
    L.new(t.outputs[0],b.inputs["Base Color"]); L.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=glow; b.inputs["Roughness"].default_value=0.75; me.materials.append(m); return ob
def box(bm,uv,x0,x1,y0,y1,z0,z1,front=None,ws=0.10,bev=0.0):
    """box with wood UVs (strip v 0..ws of the texture); front=(u0,v0,u1,v1) puts artwork on the +X face"""
    V=[bm.verts.new(p) for p in ((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))]
    for idx in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
        f=bm.faces.new([V[i] for i in idx]); plus=idx==(1,2,6,5)
        for l in f.loops:
            c=l.vert.co
            if plus and front: l[uv].uv=(front[0]+(front[2]-front[0])*(c.y-y0)/(y1-y0),front[1]+(front[3]-front[1])*(c.z-z0)/(z1-z0))
            else:
                long=(c.y+c.x) if (y1-y0)>(z1-z0) else c.z; short=(c.z+c.x) if (y1-y0)>(z1-z0) else (c.y+c.x)
                l[uv].uv=((long*0.31)%1.0 if False else max(0,min(1,(long+10)*0.05)), 0.004+(ws-0.008)*(abs(short*2.3)%1.0))
WS=208/2048
def sign(bm,uv):
    w,h,b=0.75,2.695,0.42
    box(bm,uv,-0.03,0.03,-w,w,b,b+h,(0,WS+0.002,1,1),WS)
    for s in (-1,1):
        y=s*(w+0.06); box(bm,uv,-0.08,0.08,y-0.07,y+0.07,0,b+h+0.28,None,WS); box(bm,uv,-0.1,0.1,y-0.1,y+0.1,b+h+0.28,b+h+0.36,None,WS); box(bm,uv,-0.3,0.3,y-0.09,y+0.09,0,0.1,None,WS)
    box(bm,uv,-0.07,0.07,-w,w,b-0.1,b,None,WS); box(bm,uv,-0.07,0.07,-w,w,b+h,b+h+0.1,None,WS); box(bm,uv,-0.16,0.16,-w-0.22,w+0.22,b+h+0.36,b+h+0.44,None,WS)
def wall(bm,uv):
    w,h,ws=9.5,3.71,224/1024; v=lambda z: ws+(1-ws)*z/h; u=lambda y:(y+w)/(2*w)
    box(bm,uv,0,0.08,-w,w,0,h,(0,ws,1,1),ws)
    for i in range(12):                                  # raised plaques: same pixel boxes as signs_art.py
        cw=4096/6; x0=(i%6)*cw+34; y0=140+(i//6)*328; U0,U1=x0/4096,(x0+cw-68)/4096; V0,V1=1-(y0+300)/1024,1-y0/1024
        box(bm,uv,0.08,0.15,U0*2*w-w,U1*2*w-w,(V0-ws)/(1-ws)*h,(V1-ws)/(1-ws)*h,(U0,V0,U1,V1),ws)
    z=(1-118/1024-ws)/(1-ws)*h; box(bm,uv,0.08,0.2,-w,w,z,h,(0,1-118/1024,1,1),ws)
    for a in ((-w-0.18,-w,-0.18,h+0.18),(w,w+0.18,-0.18,h+0.18),(-w,w,-0.18,0),(-w,w,h,h+0.18)): box(bm,uv,0,0.24,*a,None,ws)
def start(bm,uv):                                        # button post (0.95 m), START GAME sign above it, arrow pointing down at the button
    ws=224/1024
    box(bm,uv,-0.22,0.22,-0.22,0.22,0,0.95,None,ws); box(bm,uv,-0.3,0.3,-0.3,0.3,0,0.12,None,ws); box(bm,uv,-0.28,0.28,-0.28,0.28,0.95,1.0,None,ws)
    for y in (-1.12,1.12): box(bm,uv,-0.08,0.08,y-0.08,y+0.08,0,3.75,None,ws); box(bm,uv,-0.3,0.3,y-0.12,y+0.12,0,0.12,None,ws)
    box(bm,uv,-0.05,0.05,-1.04,1.04,2.7,3.6,(0,1-440/1024,1,1),ws); box(bm,uv,-0.14,0.14,-1.3,1.3,3.75,3.85,None,ws)
    P=[(-0.16,2.62),(0.16,2.62),(0.16,2.1),(0.38,2.1),(0,1.6),(-0.38,2.1),(-0.16,2.1)]          # arrow, 12 cm thick
    F=[bm.verts.new((0.06,y,z)) for y,z in P]; B=[bm.verts.new((-0.06,y,z)) for y,z in P]
    for vs in (F[::-1],B,*[[F[i],F[(i+1)%7],B[(i+1)%7],B[i]] for i in range(7)]):
        f=bm.faces.new(vs)
        for l in f.loops: l[uv].uv=(0.3+0.4*(l.vert.co.y+0.4),0.3+0.2*(l.vert.co.z-1.6))
obs=[build("SM_Start","T_Start.png",start,0.12)]+[build(f"SM_Sign_{n}",f"T_Sign_{n}.png",sign,0.04) for n in ("Easy","Medium","Hard","Board","Rules")]+[build("SM_TrophyWall","T_TrophyWall.png",wall,0.05)]
for o in obs:
    for x in obs: x.select_set(x is o)
    bpy.context.view_layer.objects.active=o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT,o.name+".fbx"),use_selection=True,apply_unit_scale=True,apply_scale_options="FBX_SCALE_UNITS",axis_forward="X",axis_up="Z",bake_space_transform=True,object_types={"MESH"},mesh_smooth_type="FACE",add_leaf_bones=False,path_mode="COPY",embed_textures=True); print("EXPORTED",o.name,[round(v,2) for v in o.dimensions])
