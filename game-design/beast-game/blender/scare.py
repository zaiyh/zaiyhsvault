# Jump-scare frames: the beast's head lunging at the camera. blender.exe -b -P scare.py -- <out_dir>
import bpy, math, os, sys
from mathutils import Vector
OUT=os.path.abspath(sys.argv[sys.argv.index("--")+1]); HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(HERE,"out2"); os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=os.path.join(SRC,"SM_Beast_Head.fbx")); ob=[o for o in bpy.context.selected_objects if o.type=="MESH"][0]
bpy.context.view_layer.update(); cs=[ob.matrix_world@v.co for v in ob.data.vertices]
lo=Vector([min(c[i] for c in cs) for i in range(3)]); hi=Vector([max(c[i] for c in cs) for i in range(3)]); print("BOUNDS",lo,hi)
m=bpy.data.materials.new("H"); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N["Principled BSDF"]
def tex(k,col):
    n=N.new("ShaderNodeTexImage"); n.image=bpy.data.images.load(os.path.join(SRC,f"T_Beast_Head_{k}.png")); n.image.colorspace_settings.name="sRGB" if col else "Non-Color"; return n.outputs[0]
L.new(tex("C",1),b.inputs["Base Color"]); L.new(tex("R",0),b.inputs["Roughness"])
nm=N.new("ShaderNodeNormalMap"); nm.inputs[0].default_value=1.6; L.new(tex("N",0),nm.inputs[1]); L.new(nm.outputs[0],b.inputs["Normal"])
ob.data.materials.clear(); ob.data.materials.append(m)

c=Vector((1.5,0,1.45))  # skull centre, from giant2.head()
A=sys.argv[sys.argv.index("--")+2:]
if A: c=Vector(tuple(float(v) for v in A[0].split(",")))
def glow(p,r,col,s):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p); e=bpy.context.object; g=bpy.data.materials.new("G"); g.use_nodes=True; q=g.node_tree.nodes["Principled BSDF"]
    q.inputs["Emission Color"].default_value=(*col,1); q.inputs["Emission Strength"].default_value=s; q.inputs["Base Color"].default_value=(0,0,0,1); e.data.materials.append(g)
for s in (-1,1): glow(c+Vector((0.6,s*0.26,0.02)),0.032,(1,0.0,0.0),9)
def light(p,col,e,size):
    d=bpy.data.lights.new("L","AREA"); d.energy=e; d.color=col; d.size=size; o=bpy.data.objects.new("L",d); o.location=p; sc.collection.objects.link(o); o.rotation_euler=(c-Vector(p)).to_track_quat("-Z","Y").to_euler()
light(c+Vector((2.2,0,-2.4)),(1,0.5,0.35),70,0.35); light(c+Vector((-1.2,1.8,1.6)),(0.3,0.5,1),120,0.4); light(c+Vector((-1.2,-1.8,1.6)),(1,0.03,0.02),190,0.4)
w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[1].default_value=0
cam=bpy.data.objects.new("C",bpy.data.cameras.new("C")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.lens=22
sc.render.engine="CYCLES"; sc.cycles.samples=48; sc.cycles.use_denoising=True
try:
    p=bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX","CUDA"):
        p.compute_device_type=kind; p.get_devices()
        if any(d.type==kind for d in p.devices):
            for d in p.devices: d.use=True
            sc.cycles.device="GPU"; break
except Exception as e: print(e)
sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.view_settings.view_transform="AgX"; sc.view_settings.exposure=0.2
face=c+Vector((0.35,0,-0.3))
for i,(d,roll,up) in enumerate(((3.0,0,-0.5),(1.95,-12,-0.6),(1.3,10,-0.6),(1.05,-6,-0.55))):
    cam.location=face+Vector((d,0.12*(-1)**i,up)); q=(face-cam.location).to_track_quat("-Z","Y"); cam.rotation_euler=q.to_euler(); cam.rotation_euler.rotate_axis("Z",math.radians(roll))
    sc.render.filepath=os.path.join(OUT,f"T_Scare_{i+1}.png"); bpy.ops.render.render(write_still=True)
