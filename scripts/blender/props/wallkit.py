"""Shared builder for the modular house kit. Grid: walls are W=10 studs wide, H=10 tall, origin at bottom centre,
front face toward -Y, so pieces snap edge to edge in Studio on a 10-stud grid. Character is about 5 studs."""
import random
from kit import T, R

W, H = 10.0, 10.0
BOARD, GAP, THICK = 0.72, 0.05, 0.36           # board height, gap between boards, board thickness


def plank_wall(k, holes=(), w=W, h=H, brace=False):
    """Horizontal boards with timber posts, sill and top plate. holes: [(x0, x1, z0, z1)] cut through the boards."""
    post = 0.7
    inner = w - 2 * post
    z = 0.5
    while z < h - 0.55:
        z1 = min(z + BOARD, h - 0.55)
        cuts = sorted((x0, x1) for x0, x1, hz0, hz1 in holes if z < hz1 and z1 > hz0)
        x = -inner / 2
        for x0, x1 in cuts + [(inner / 2, inner / 2)]:
            if x0 - x > 0.25:
                k.box((x0 - x, THICK, z1 - z - GAP), "wood",
                      T((x + x0) / 2, random.uniform(-0.03, 0.03), (z + z1) / 2) @ R("Y", random.uniform(-0.4, 0.4)),
                      bevel=0.05, seg=2)
            x = max(x, x1)
        z = z1
    for s in (-1, 1):
        k.box((post, post + 0.1, h), "darkwood", T(s * (w / 2 - post / 2), 0, h / 2), bevel=0.06)
    k.box((w, post, 0.5), "darkwood", T(0, 0, 0.25), bevel=0.06)
    k.box((w, post, 0.55), "darkwood", T(0, 0, h - 0.275), bevel=0.06)
    if brace:
        k.beam((-w / 2 + post, -0.12, 0.5), (-w / 2 + post + 3.2, -0.12, h - 0.55), 0.45, 0.3, "darkwood", bevel=0.05)
        k.beam((w / 2 - post, -0.12, 0.5), (w / 2 - post - 3.2, -0.12, h - 0.55), 0.45, 0.3, "darkwood", bevel=0.05)
    for s in (-1, 1):                          # pegs where the plates meet the posts
        for zz in (0.25, h - 0.275):
            k.nail((s * (w / 2 - post / 2), -(post / 2 + 0.08), zz), 0.07)


def opening_frame(k, x0, x1, z0, z1, depth=0.55, wdt=0.35, sill=True):
    k.box((x1 - x0 + 2 * wdt, depth, wdt), "darkwood", T((x0 + x1) / 2, 0, z1 + wdt / 2), bevel=0.05)      # lintel
    for x in (x0 - wdt / 2, x1 + wdt / 2):
        k.box((wdt, depth, z1 - z0), "darkwood", T(x, 0, (z0 + z1) / 2), bevel=0.05)
    if sill:
        k.box((x1 - x0 + 2 * wdt + 0.4, depth + 0.3, 0.22), "darkwood", T((x0 + x1) / 2, -0.15, z0 - 0.11), bevel=0.05)
