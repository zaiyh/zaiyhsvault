"""Decode a Roblox KTX2 texture from Studio's cache (BC1/BC3, Zstandard supercompressed) to PNG: a catalog hair's texture
when Studio won't let a script read it (see assets/roblox/hair/README.md). Needs zstandard + numpy, so run it with
Blender's bundled Python (no Blender run):
  "<blender>/5.3/python/bin/python.exe" scripts/roblox/ktx2_png.py <cache file> <out.png>"""
import struct, sys, zlib
import numpy as np, zstandard

def bc_colors(blk):   # blk: (n, 8) uint8 BC1 colour blocks -> (n, 16, 3) RGB, 4-colour mode (BC3 always; BC1 opaque)
    c0 = blk[:, 0].astype(np.uint32) | blk[:, 1].astype(np.uint32) << 8; c1 = blk[:, 2].astype(np.uint32) | blk[:, 3].astype(np.uint32) << 8
    def rgb(c): return np.stack([(c >> 11 & 31) * 255 // 31, (c >> 5 & 63) * 255 // 63, (c & 31) * 255 // 31], -1).astype(np.float32)
    a, b = rgb(c0), rgb(c1)
    three = (c0 <= c1)[:, None]   # BC1 3-colour mode: c2 = average, c3 = black
    pal = np.stack([a, b, np.where(three, (a + b) / 2, (2 * a + b) / 3), np.where(three, 0, (a + 2 * b) / 3)], 1)
    bits = blk[:, 4].astype(np.uint32) | blk[:, 5].astype(np.uint32) << 8 | blk[:, 6].astype(np.uint32) << 16 | blk[:, 7].astype(np.uint32) << 24
    idx = (bits[:, None] >> (2 * np.arange(16, dtype=np.uint32))) & 3
    return np.take_along_axis(pal, idx[:, :, None].astype(np.int64), 1)

def bc3_alpha(blk):   # (n, 8) -> (n, 16)
    a0, a1 = blk[:, 0].astype(np.float32), blk[:, 1].astype(np.float32)
    six = (a0 > a1)[:, None]
    p8 = [a0, a1] + [((7 - k) * a0 + k * a1) / 7 for k in range(1, 7)]
    p6 = [a0, a1] + [((5 - k) * a0 + k * a1) / 5 for k in range(1, 5)] + [a0 * 0, a0 * 0 + 255]
    pal = np.where(six, np.stack(p8, 1), np.stack(p6, 1))
    bits = sum(blk[:, 2 + j].astype(np.uint64) << np.uint64(8 * j) for j in range(6))
    idx = (bits[:, None] >> (np.uint64(3) * np.arange(16, dtype=np.uint64))) & np.uint64(7)
    return np.take_along_axis(pal, idx.astype(np.int64), 1)

def decode(path):
    d = open(path, "rb").read(); k = d.index(b"\xabKTX 20")
    vk, ts, w, h, _, _, _, levels, sc = struct.unpack_from("<9I", d, k + 12)
    off, ln, _ = struct.unpack_from("<3Q", d, k + 80)   # level 0 = largest
    data = d[k + off:k + off + ln]
    if sc == 2: data = zstandard.ZstdDecompressor().decompress(data, max_output_size=w * h * 2)
    assert vk in (131, 132, 133, 134, 137, 138), "unsupported vkFormat %d" % vk
    bs = 16 if vk in (137, 138) else 8; bw, bh = (w + 3) // 4, (h + 3) // 4
    blk = np.frombuffer(data, np.uint8)[:bw * bh * bs].reshape(-1, bs)
    rgb = bc_colors(blk[:, -8:]); a = bc3_alpha(blk[:, :8]) if bs == 16 else np.full(rgb.shape[:2], 255, np.float32)
    px = np.concatenate([rgb, a[:, :, None]], -1).reshape(bh, bw, 4, 4, 4).transpose(0, 2, 1, 3, 4).reshape(bh * 4, bw * 4, 4)
    return np.clip(px[:h, :w], 0, 255).astype(np.uint8)

def png(path, px):
    h, w, _ = px.shape; raw = b"".join(b"\0" + px[y].tobytes() for y in range(h))
    chunk = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

if __name__ == "__main__":
    px = decode(sys.argv[1]); png(sys.argv[2], px)
    # self-check: a real texture is not one flat colour (a wrong block layout tends to give noise or a single value)
    assert px[:, :, :3].std() > 1, "decoded image is flat"
    print(sys.argv[2], px.shape)
