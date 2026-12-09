"""A detailed blueberry body for a liar who puffs up (liars-blue, the rule's example).
build() makes, around a torso centre:
  body   - a lumpy, slightly flattened berry with a sunken crown crater on top (the head sits in it), fine pitting,
           a deep indigo skin under a dusty waxy bloom (stronger at grazing angles, patchy like a real berry) and a thin
           clear coat where the bloom is rubbed off;
  crown  - five dried, curled sepals around the crater rim and a dark rim ring;
  burst  - shirt scraps and buttons that fly off and land, and a ring of cloud puffs (keyed by animate_burst)."""
import bpy, bmesh, math, random
from mathutils import Vector as V
import wkit as W

def _nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; return m, nt, nt.nodes["Principled BSDF"]

def _inp(b, *names):
    for n in names:
        if n in b.inputs: return b.inputs[n]

def berry_mat():
    m, nt, b = _nodes("berry_skin"); N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord")
    big = N.new("ShaderNodeTexNoise"); big.inputs["Scale"].default_value = 3.0; big.inputs["Detail"].default_value = 6
    ramp = N.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.35, (0.045, 0.055, 0.20, 1); e[1].position, e[1].color = 0.7, (0.10, 0.18, 0.72, 1)
    L.new(tc.outputs["Object"], big.inputs["Vector"]); L.new(big.outputs["Fac"], ramp.inputs["Fac"])
    # the bloom: a powdery blue-grey, patchy (noise) and stronger toward the edges (facing)
    patch = N.new("ShaderNodeTexNoise"); patch.inputs["Scale"].default_value = 4.0; patch.inputs["Detail"].default_value = 4
    L.new(tc.outputs["Object"], patch.inputs["Vector"])
    pr = N.new("ShaderNodeMapRange"); pr.inputs["From Min"].default_value = 0.3; pr.inputs["From Max"].default_value = 0.8
    L.new(patch.outputs["Fac"], pr.inputs["Value"])
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.45
    fac = N.new("ShaderNodeMath"); fac.operation = "MULTIPLY"; L.new(pr.outputs["Result"], fac.inputs[0]); L.new(lw.outputs["Facing"], fac.inputs[1])
    base = N.new("ShaderNodeMath"); base.operation = "MULTIPLY_ADD"; L.new(pr.outputs["Result"], base.inputs[0])
    base.inputs[1].default_value = 0.12; fac2 = N.new("ShaderNodeMath"); fac2.operation = "MULTIPLY"; fac2.inputs[1].default_value = 0.35; L.new(fac.outputs[0], fac2.inputs[0]); L.new(fac2.outputs[0], base.inputs[2])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; L.new(base.outputs[0], mix.inputs[0])
    L.new(ramp.outputs["Color"], mix.inputs[6]); mix.inputs[7].default_value = (0.30, 0.34, 0.52, 1)
    L.new(mix.outputs[2], b.inputs["Base Color"])
    rough = N.new("ShaderNodeMapRange"); rough.inputs["To Min"].default_value = 0.3; rough.inputs["To Max"].default_value = 0.75
    L.new(base.outputs[0], rough.inputs["Value"]); L.new(rough.outputs["Result"], b.inputs["Roughness"])
    inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 0.45; L.new(base.outputs[0], inv.inputs[1])
    cw = _inp(b, "Coat Weight", "Coat")
    if cw: L.new(inv.outputs[0], cw); _inp(b, "Coat Roughness").default_value = 0.12
    sw = _inp(b, "Subsurface Weight", "Subsurface")
    if sw: sw.default_value = 0.06; _inp(b, "Subsurface Radius").default_value = (0.15, 0.15, 0.5)
    # fine pitting
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 60.0; fine.inputs["Detail"].default_value = 2
    L.new(tc.outputs["Object"], fine.inputs["Vector"])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.12; bump.inputs["Distance"].default_value = 0.02
    L.new(fine.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m

def sepal_mat():
    m, nt, b = _nodes("berry_sepal"); N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (0.06, 0.03, 0.08, 1); e[1].position, e[1].color = 1.0, (0.16, 0.20, 0.07, 1)   # dark base, dried green tips
    L.new(sep.outputs["Z"], ramp.inputs["Fac"]); L.new(ramp.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8
    return m

def _sphere(name, r, seg, ring, loc):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=r, location=loc); o = bpy.context.object; o.name = name; return o

def build(tc, R, parent, seed="berry"):
    """the berry around world point tc with radius R; returns (body, crown objects, crater rim height above tc)"""
    o = _sphere("berry", R, 64, 32, tuple(tc))
    rng = random.Random(seed)
    for v in o.data.vertices:   # flatter, a crown crater on top, a slight lopsided lump
        p = v.co; z = p.z / R
        p.z *= 0.9
        if z > 0.85: p.z -= (z - 0.85) * R * 2.0      # crater: centre ~0.6R, rim ~0.77R
        p.x *= 1 + 0.03 * math.sin(3 * math.atan2(p.y, p.x) + 1.3)
    tex = bpy.data.textures.new("berry_lumps", "CLOUDS"); tex.noise_scale = 0.6 * R
    d = o.modifiers.new("lumps", "DISPLACE"); d.texture = tex; d.strength = 0.035 * R; d.mid_level = 0.5
    s = o.modifiers.new("smooth", "SUBSURF"); s.levels = s.render_levels = 1
    bpy.ops.object.shade_smooth(); o.data.materials.append(berry_mat())
    W._link_parent(o, parent)
    rim = 0.9 * 0.85 * R                                                 # the crater rim's height above the centre
    crown = []
    sm = sepal_mat(); rr = R * math.sqrt(1 - 0.85 ** 2) * 0.95            # rim radius
    bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.03 * R, major_segments=48, minor_segments=10, location=(tc.x, tc.y, tc.z + rim - 0.02 * R))
    ring = bpy.context.object; ring.name = "berry_rim"; bpy.ops.object.shade_smooth(); ring.data.materials.append(sm); crown.append(W._link_parent(ring, parent))
    for k in range(5):
        a = k * 2 * math.pi / 5 + rng.uniform(-0.12, 0.12)
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.22 * R, depth=0.55 * R, location=(0, 0, 0)); c = bpy.context.object
        c.name = "berry_sepal"; c.scale = (1, 0.4, 1)
        sd = c.modifiers.new("curl", "SIMPLE_DEFORM"); sd.deform_method = "BEND"; sd.angle = math.radians(-55); sd.deform_axis = "Y"
        bpy.ops.object.shade_smooth(); c.data.materials.append(sm)
        tilt = math.radians(rng.uniform(88, 100))    # lying out over the berry's shoulder
        c.location = (tc.x + math.cos(a) * rr * 1.02, tc.y + math.sin(a) * rr * 1.02, tc.z + rim + 0.05 * R)
        # point the leaf outward: rotate its tip (+z) toward the rim's outward direction
        c.rotation_mode = "XYZ"; c.rotation_euler = (-tilt * math.sin(a), tilt * math.cos(a), a)
        crown.append(W._link_parent(c, parent))
    return o, crown, rim

def burst(tc, R, shirt_hex, seed="berry"):
    """scraps of shirt, buttons and cloud puffs, unparented (the caller keys them with animate_burst and removes them)"""
    rng = random.Random(seed + "b"); parts = []
    cloth = W.mat("scrap", W.hexc(shirt_hex), 0.8); btn = W.mat("button", W.hexc("#f2ead8"), 0.35); puff = W.mat("puff", W.hexc("#f4f6ff"), 0.9)
    for k in range(7):
        o = W.box(f"scrap{k}", (0.32 * R * rng.uniform(0.6, 1.2), 0.02 * R, 0.2 * R * rng.uniform(0.6, 1.2)), tuple(tc), cloth, bevel=0)
        parts.append(("scrap", o, rng))
    for k in range(3):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.07 * R, depth=0.025 * R, location=tuple(tc)); o = bpy.context.object
        o.name = f"button{k}"; o.data.materials.append(btn); bpy.ops.object.shade_smooth(); parts.append(("button", o, rng))
    for k in range(12):
        o = _sphere(f"puff{k}", 0.16 * R, 16, 8, tuple(tc)); bpy.ops.object.shade_smooth(); o.data.materials.append(puff); parts.append(("puff", o, rng))
    return parts

def animate_burst(parts, tc, R, f0, t0, n, ground):
    """ballistic scraps and buttons from the bursting shirt (they land and rest), puffs that ring out and vanish"""
    g = 0.9 * R / 30                       # gravity per frame^2 in berry units
    for kind, o, rng in parts:
        a = rng.uniform(0, 2 * math.pi); up = rng.uniform(0.05, 0.12) * R; out = rng.uniform(0.06, 0.12) * R
        z0 = tc.z + rng.uniform(-0.3, 0.5) * R; spin = V((rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), rng.uniform(-0.3, 0.3)))
        for lf in range(n):
            t = lf - t0; f = f0 + lf
            if kind == "puff":
                if t < 0 or t > 12: o.scale = (0.001,) * 3
                else:
                    r_ = R * (1.0 + 0.9 * (1 - (1 - t / 12) ** 2)); s = math.sin(math.pi * t / 12) * (0.8 + 0.4 * rng.random())
                    o.location = (tc.x + math.cos(a) * r_, tc.y + math.sin(a) * r_, tc.z - 0.6 * R + 0.25 * R * math.sin(a * 3) + 0.04 * R * t)
                    o.scale = (max(0.001, s),) * 3
                o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f); continue
            if t < 0: o.scale = (0.001,) * 3; o.location = tc; o.keyframe_insert("scale", frame=f); o.keyframe_insert("location", frame=f); continue
            o.scale = (1, 1, 1)
            z = z0 + up * t - 0.5 * g * t * t; land = z <= ground
            if land:   # resting where it fell
                tl = (up + math.sqrt(max(0, up * up + 2 * g * (z0 - ground)))) / g; t_ = tl; z = ground + 0.012 * R
            else: t_ = t
            r_ = R * 1.0 + out * t_
            o.location = (tc.x + math.cos(a) * r_, tc.y + math.sin(a) * r_, z)
            o.rotation_euler = (spin.x * t_, spin.y * t_, spin.z * t_) if not land else (math.pi / 2 if kind == "button" else 0, 0, spin.z * t_)
            o.keyframe_insert("scale", frame=f); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
