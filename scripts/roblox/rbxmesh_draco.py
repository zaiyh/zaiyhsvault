"""Turn a Roblox v6/v7 mesh (Draco COREMESH) from Studio's cache into an OBJ, with Blender's bundled Draco decoder.
For a catalog hair Studio will not export by script (no permission to load the asset): LoadAsset + AddAccessory in
Studio downloads it into %LOCALAPPDATA%/Roblox/rbx-storage; the newest file with "version 7.00" is the mesh.
  python scripts/roblox/rbxmesh_draco.py <cache file> <out.obj> [<blender dir>]
Vertices come out in the mesh's own space (centred on the Handle), studs; wear it with wear_obj.py."""
import ctypes as C, os, sys

BLENDER = r"C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64"

def decode(buf, bdir):
    shared = os.path.join(bdir, "blender.shared"); os.add_dll_directory(shared)
    d = C.cdll.LoadLibrary(os.path.join(shared, "bf_intern_draco_bridge.dll"))
    d.decoderCreate.restype = C.c_void_p
    d.decoderDecode.argtypes = [C.c_void_p, C.c_char_p, C.c_size_t]; d.decoderDecode.restype = C.c_bool
    d.decoderGetVertexCount.argtypes = d.decoderGetIndexCount.argtypes = [C.c_void_p]
    d.decoderGetVertexCount.restype = d.decoderGetIndexCount.restype = C.c_uint32
    d.decoderReadAttribute.argtypes = [C.c_void_p, C.c_uint32, C.c_size_t, C.c_char_p]; d.decoderReadAttribute.restype = C.c_bool
    d.decoderGetAttributeByteLength.argtypes = [C.c_void_p, C.c_uint32]; d.decoderGetAttributeByteLength.restype = C.c_size_t
    d.decoderCopyAttribute.argtypes = [C.c_void_p, C.c_uint32, C.c_char_p]
    d.decoderReadIndices.argtypes = [C.c_void_p, C.c_size_t]; d.decoderReadIndices.restype = C.c_bool
    d.decoderGetIndicesByteLength.argtypes = [C.c_void_p]; d.decoderGetIndicesByteLength.restype = C.c_size_t
    d.decoderCopyIndices.argtypes = [C.c_void_p, C.c_char_p]
    def fresh():
        dec = d.decoderCreate(); assert d.decoderDecode(dec, buf, len(buf)), "Draco decode failed"; return dec
    dec = fresh(); nv = d.decoderGetVertexCount(dec)
    assert d.decoderReadIndices(dec, 5125)
    ib = C.create_string_buffer(d.decoderGetIndicesByteLength(dec)); d.decoderCopyIndices(dec, ib)
    idx = list(memoryview(ib.raw).cast("I"))
    attrs = {}
    # Roblox v7 attribute ids (seen 2026-12-11): 0 position, 1 normal, 2 uv (VEC3, z=0), 3 tangent bytes, 4 colour.
    # One attribute per fresh decoder: reading a second one on the same decoder returned zeros.
    for uid, n in ((0, 3), (1, 3), (2, 2)):
        dec = fresh()
        assert d.decoderReadAttribute(dec, uid, 5126, b"VEC3") and d.decoderGetAttributeByteLength(dec, uid) == nv * 12
        b = C.create_string_buffer(nv * 12); d.decoderCopyAttribute(dec, uid, b)
        f = list(memoryview(b.raw).cast("f")); attrs[uid] = [f[i:i + n] for i in range(0, len(f), 3)]
    return nv, idx, attrs

def main(src, dst, bdir=BLENDER):
    raw = open(src, "rb").read()
    k = raw.index(b"DRACO"); size = int.from_bytes(raw[k - 4:k], "little")
    nv, idx, attrs = decode(raw[k:k + size], bdir)
    P, N, T = attrs[0], attrs[1], attrs[2]
    with open(dst, "w") as o:
        o.write("# decoded from Roblox mesh cache %s\n" % os.path.basename(src))
        for p in P: o.write("v %.5f %.5f %.5f\n" % tuple(p))
        for t in T: o.write("vt %.5f %.5f\n" % (t[0], 1 - t[1]))   # Roblox UV origin is top-left
        for n in N: o.write("vn %.5f %.5f %.5f\n" % tuple(n))
        for i in range(0, len(idx), 3):
            o.write("f " + " ".join("%d/%d/%d" % (j + 1, j + 1, j + 1) for j in idx[i:i + 3]) + "\n")
    lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]
    print("%d verts, %d tris, size %s" % (nv, len(idx) // 3, ["%.3f" % (h - l) for l, h in zip(lo, hi)]))
    assert len(idx) % 3 == 0 and max(idx) < nv, "bad index buffer"

if __name__ == "__main__":
    main(*sys.argv[1:])
