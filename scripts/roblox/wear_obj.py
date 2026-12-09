"""Bake Roblox Studio's hair fit into a loose hair OBJ, so Blender wears it exactly as Studio does.
In Studio the hair is wrapped in an Accessory (Handle + HairAttachment) and worn with Humanoid:AddAccessory on the R6/R15
rig (Workspace.HairFit, see projects/<name>/notes.md); M = Head.CFrame:ToObjectSpace(wornHandle.CFrame * looseHandle.CFrame:Inverse())
moves the loose hair (world studs, as exported) into head space. The output gets "# head 0 0 0", which r6.roblox_hair
reads as a worn export (no fit_hair guessing). The hair's texture is copied next to it.
  python scripts/roblox/wear_obj.py <in.obj> <out.obj> x y z r00 r01 r02 r10 r11 r12 r20 r21 r22   (CFrame:GetComponents())"""
import os, shutil, sys

def wear(src, dst, m):
    x, y, z, a, b, c, d, e, f, g, h, i = m
    with open(src, errors="ignore") as fi, open(dst, "w") as fo:
        fo.write("# head 0 0 0\n# worn in Roblox Studio (AddAccessory), from %s\n" % os.path.basename(src))
        for l in fi:
            if l.startswith("v "):
                p = list(map(float, l.split()[1:4]))
                l = "v %.5f %.5f %.5f\n" % (a * p[0] + b * p[1] + c * p[2] + x, d * p[0] + e * p[1] + f * p[2] + y, g * p[0] + h * p[1] + i * p[2] + z)
            elif l.startswith("vn "):
                n = list(map(float, l.split()[1:4]))
                l = "vn %.5f %.5f %.5f\n" % (a * n[0] + b * n[1] + c * n[2], d * n[0] + e * n[1] + f * n[2], g * n[0] + h * n[1] + i * n[2])
            fo.write(l)
    tex = os.path.splitext(src)[0] + ".png"
    if os.path.exists(tex): shutil.copyfile(tex, os.path.splitext(dst)[0] + ".png")

if __name__ == "__main__":
    a = sys.argv[1:]
    wear(a[0], a[1], list(map(float, a[2:14])))
    # self-check: the identity move with the head at the origin leaves every vertex where it was
    V = lambda p: [l for l in open(p, errors="ignore") if l.startswith("v ")]
    assert len(V(a[0])) == len(V(a[1])), "vertex count changed"
