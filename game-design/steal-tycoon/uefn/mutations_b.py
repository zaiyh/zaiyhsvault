# Mutation materials batch B (needs mat_helpers.py exec'd first). Batch A (Toxic, Molten, Prism, Frozen, Ghost) was built inline 2026-12-18.

def build_cosmic():
    col, grey, pos = start('M_Mut_Cosmic')
    neb = noise(pos, 0.012, 0.0, 1.0, True, 3)
    base = add(mul(lerp((0.01, 0.006, 0.035), (0.06, 0.015, 0.12), neb), add(mul(grey, 0.6), 0.4)), 0.0)
    sn = noise(pos, 0.09, 0.0, 1.0, False, 1)
    stars = mul(sat(mul(sub(sn, 0.8), 12.0)), add(0.4, mul(sin(add(mul(time(), 5.0), mul(sn, 80.0))), 0.6)))
    emis = add(add(mul(stars, (14.0, 14.0, 18.0)), mul(pw(neb, 2.0), (0.35, 0.06, 0.9))), mul(fres(3.0), (0.4, 0.25, 1.4)))
    out(base, emis, 0.0, 0.25)

def build_glitch():
    # horizontal glitch bands that jump every 1/8 s + faint scanlines, over a dark green-tinted body
    col, grey, pos = start('M_Mut_Glitch')
    stp = floor(mul(time(), 8.0))
    band = floor(add(mul(mask(pos, 'b'), 0.035), mul(stp, 0.37)))
    r = hash1(add(band, mul(stp, 3.1)))
    on = sat(mul(sub(r, 0.62), 20.0))
    bc = lerp((0.0, 1.0, 0.85), (1.0, 0.05, 0.9), sat(mul(sub(hash1(add(band, 7.0)), 0.5), 20.0)))
    scan = sat(mul(sub(frac(add(mul(mask(pos, 'b'), 0.25), mul(time(), 3.0))), 0.85), 6.0))
    base = lerp(mul(grey, (0.18, 0.4, 0.25)), bc, mul(on, 0.7))
    emis = add(mul(on, mul(bc, 5.0)), mul(scan, (0.15, 0.9, 0.5)))
    out(base, emis, 0.0, 0.4)

def build_candy():
    # pastel swirl stripes, glossy
    col, grey, pos = start('M_Mut_Candy')
    d = add(mul(add(mask(pos, 'r'), mul(mask(pos, 'b'), 0.6)), 0.03), mul(time(), 0.15))
    st = sat(mul(sub(frac(d), 0.5), 12.0))
    pal = lerp((1.0, 0.18, 0.5), (0.2, 0.6, 1.0), st)
    base = mul(add(mul(grey, 0.4), 0.2), pal)
    out(base, add(mul(fres(4.0), (0.5, 0.25, 0.5)), mul(pal, 0.06)), 0.0, 0.12)

def build_radiant():
    # white-gold body, warm rim, twinkling sparkles
    col, grey, pos = start('M_Mut_Radiant')
    base = mul(add(mul(grey, 0.6), 0.2), (1.0, 0.7, 0.22))
    sn = noise(pos, 0.12, 0.0, 1.0, False, 1)
    tw = mul(sat(mul(sub(sn, 0.78), 10.0)), add(0.3, mul(sin(add(mul(time(), 6.0), mul(sn, 90.0))), 0.7)))
    emis = add(mul(fres(3.0), (1.6, 1.0, 0.2)), mul(tw, (10.0, 8.0, 3.0)))
    out(base, emis, 0.6, 0.2)

def build_crimson():
    # black-red body with pulsing glowing veins
    col, grey, pos = start('M_Mut_Crimson')
    n = noise(pos, 0.025, -1.0, 1.0, False, 2)
    vein = pw(sat(sub(1.0, mul(absv(n), 10.0))), 3.0)
    pulse = add(0.55, mul(sin(sub(mul(time(), 4.0), mul(mask(pos, 'b'), 0.03))), 0.45))
    base = lerp(mul(grey, (0.12, 0.02, 0.02)), (0.5, 0.0, 0.02), vein)
    emis = add(mul(mul(vein, pulse), (6.0, 0.2, 0.3)), mul(fres(3.5), (1.5, 0.05, 0.1)))
    out(base, emis, 0.0, 0.5)

BUILDS = [build_cosmic, build_glitch, build_candy, build_radiant, build_crimson]
