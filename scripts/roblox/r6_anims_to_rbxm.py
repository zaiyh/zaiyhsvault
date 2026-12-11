# Pack assets/mixamo/r6/*.json (from scripts/blender/mixamo_to_r6.py) into one binary .rbxm: a Folder "MixamoR6"
# of R6 KeyframeSequences. Open Cloud takes .rbxm (not .rbxmx) as a Model upload; insert it in Studio and play with
# KeyframeSequenceProvider:RegisterKeyframeSequence (Studio only, no animation upload needed).
# Run: .venv\Scripts\python scripts/roblox/r6_anims_to_rbxm.py assets/mixamo/r6 assets/mixamo/MixamoR6.rbxm
import glob, json, math, os, struct, sys

# Standard R6 Motor6D C0 rotations (row-major), same on every R6 rig.
C0 = {
    'Torso': (-1, 0, 0, 0, 0, 1, 0, 1, 0), 'Head': (-1, 0, 0, 0, 0, 1, 0, 1, 0),
    'Right Arm': (0, 0, 1, 0, 1, 0, -1, 0, 0), 'Left Arm': (0, 0, -1, 0, 1, 0, 1, 0, 0),
    'Right Leg': (0, 0, 1, 0, 1, 0, -1, 0, 0), 'Left Leg': (0, 0, -1, 0, 1, 0, 1, 0, 0),
}
ORDER = ['Torso', 'Head', 'Left Arm', 'Right Arm', 'Left Leg', 'Right Leg']
IDENT = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def mat(q):
    x, y, z, w = q
    n = math.sqrt(x * x + y * y + z * z + w * w)
    x, y, z, w = x / n, y / n, z / n, w / n
    return (1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w),
            2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w),
            2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y))


def mul(a, b):
    return tuple(sum(a[r * 3 + k] * b[k * 3 + c] for k in range(3)) for r in range(3) for c in range(3))


def tr(a):
    return tuple(a[c * 3 + r] for r in range(3) for c in range(3))


def apply(a, v):
    return tuple(sum(a[r * 3 + k] * v[k] for k in range(3)) for r in range(3))


# ---- tiny binary rbxm writer (uncompressed chunks), enough for Folder/KeyframeSequence/Keyframe/Pose ----
def interleave(words):  # list of 4-byte big-endian words -> byte-interleaved
    return bytes(w[i] for i in range(4) for w in words)


def i32s(vals):
    return interleave([struct.pack('>I', ((v << 1) ^ (v >> 31)) & 0xFFFFFFFF) for v in vals])


def refs(vals):
    out, prev = [], 0
    for v in vals:
        out.append(v - prev)
        prev = v
    return i32s(out)


def floats(vals):
    words = []
    for v in vals:
        b = struct.unpack('<I', struct.pack('<f', v))[0]
        words.append(struct.pack('>I', ((b << 1) | (b >> 31)) & 0xFFFFFFFF))
    return interleave(words)


def chunk(name, data):
    return name + struct.pack('<III', 0, len(data), 0) + data


def string(s):
    b = s.encode()
    return struct.pack('<I', len(b)) + b


def write_rbxm(path, insts):
    """insts: list of (class, props dict, parent index or -1); props values are ('str'|'bool'|'float'|'enum'|'cf', v)."""
    classes = sorted({c for c, _, _ in insts})
    body = b''
    for cid, cls in enumerate(classes):
        ids = [i for i, (c, _, _) in enumerate(insts) if c == cls]
        body += chunk(b'INST', struct.pack('<I', cid) + string(cls) + b'\0' + struct.pack('<I', len(ids)) + refs(ids))
    for cid, cls in enumerate(classes):
        ids = [i for i, (c, _, _) in enumerate(insts) if c == cls]
        for prop, (kind, _) in insts[ids[0]][1].items():
            vals = [insts[i][1][prop][1] for i in ids]
            head = struct.pack('<I', cid) + string(prop)
            if kind == 'str':
                data = b'\x01' + b''.join(string(v) for v in vals)
            elif kind == 'bool':
                data = b'\x02' + bytes(int(v) for v in vals)
            elif kind == 'float':
                data = b'\x04' + floats(vals)
            elif kind == 'enum':
                data = b'\x12' + interleave([struct.pack('>I', v) for v in vals])
            else:  # cf: (pos, rot9)
                data = b'\x10' + b''.join(b'\0' + struct.pack('<9f', *rot) for _, rot in vals)
                data += b''.join(floats([pos[a] for pos, _ in vals]) for a in range(3))
            body += chunk(b'PROP', head + data)
    n = len(insts)
    body += chunk(b'PRNT', b'\0' + struct.pack('<I', n) + refs(list(range(n))) + refs([p for _, _, p in insts]))
    body += chunk(b'END\0', b'</roblox>')
    hdr = b'<roblox!\x89\xff\r\n\x1a\n' + struct.pack('<HII', 0, len(classes), n) + b'\0' * 8
    open(path, 'wb').write(hdr + body)


if __name__ == '__main__':
    SRC, DST = sys.argv[1], sys.argv[2]
    insts = [('Folder', {'Name': ('str', 'MixamoR6')}, -1)]

    def add(cls, props, parent):
        insts.append((cls, props, parent))
        return len(insts) - 1

    def pose(name, pos, rot, parent):
        # EasingStyle 0 = Linear: the data is already sampled densely.
        return add('Pose', {'Name': ('str', name), 'Weight': ('float', 1.0), 'EasingStyle': ('enum', 0),
                            'EasingDirection': ('enum', 0), 'CFrame': ('cf', (pos, rot))}, parent)

    for path in sorted(glob.glob(os.path.join(SRC, '*.json'))):
        d = json.load(open(path))
        seq = add('KeyframeSequence', {'Name': ('str', d['name']), 'Loop': ('bool', d['loop']),
                                       'Priority': ('enum', 2)}, 0)  # 2 = Action
        for k in d['k']:
            kf = add('Keyframe', {'Name': ('str', 'Keyframe'), 'Time': ('float', k[0])}, seq)
            root = pose('HumanoidRootPart', (0, 0, 0), IDENT, kf)
            for i, part in enumerate(ORDER):
                c = C0[part]
                rot = mul(mul(tr(c), mat(k[4 + i * 4: 8 + i * 4])), c)  # torso-space rotation -> Motor6D.Transform
                pos = apply(tr(c), k[1:4]) if part == 'Torso' else (0, 0, 0)
                p = pose(part, pos, rot, root if part == 'Torso' else torso)
                if part == 'Torso':
                    torso = p
        print(d['name'], len(d['k']), 'keys, loop', d['loop'])
    write_rbxm(DST, insts)
    print('wrote', DST, os.path.getsize(DST), 'bytes,', len(insts), 'instances')
