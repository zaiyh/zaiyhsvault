# The 12 special versions keep each monster's own picture (zaiyh 2026-12-22: "make sure ... it doesn't make their textures lower
# resolution"). Before this every version of every monster was painted with the GRINBAT's picture on the wrong layout. Now each
# material tints and lights the monster's own colour + bump (Color / Normal), and uefn/variant_skins.py makes one instance per
# monster and version. Needs mat_helpers.py exec'd first (it does that itself). Run via MCP python; safe to run again.
exec(open('C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/mat_helpers.py').read())
# Playtest 5 (2026-12-23, "loses detail", Toxic Fangrave): the glowing edge lit up every small fold and hid the monster. RIM keeps it thin and weak on dark folds,
# cracks are bigger and thinner, slime sits in patches.
_fres = fres
def fres(ex): return mul(_fres(ex + 1.6), .55)
# The Sine / Cosine nodes count in whole turns (period 1), so speeds below are turns a second.
def go(n, tr=False):
    c, g, p = start('M_Mut_' + n, tr); c = mask(c, 'rgb'); t = lambda tc, k, gain: lerp(c, mul(add(mul(g, gain), .05), tc), k); return c, g, p, t
def pulse(sp, lo, hi, ph=None): x = mul(time(), sp * .16); return add((lo + hi) / 2, mul(sin(add(x, ph) if ph is not None else x), (hi - lo) / 2))
def glint(p, sc, cut, sp): s = noise(p, sc, 0.0, 1.0, False, 1); return mul(sat(mul(sub(s, cut + .05), 12.0)), add(.4, mul(sin(add(mul(time(), sp * .16), mul(s, 12.0))), .6)))
def cracks(p, sc, w): return pw(sat(sub(1.0, mul(absv(noise(p, sc, -1.0, 1.0, False, 2)), w))), 2.5)
def up(): e = E(X.MaterialExpressionPixelNormalWS); return mask(e, 'b')

c, g, p, t = go('Radiant'); out(t((1.0, .66, .16), .66, 2.1), add(mul(fres(3.0), (1.5, .95, .2)), mul(glint(p, .12, .78, 6.0), (9.0, 7.0, 2.6))), .72, .24)
c, g, p, t = go('Toxic'); o = sat(mul(sub(noise(p, .016, 0.0, 1.0, True, 2), .60), 7.0))
out(lerp(t((.42, 1.0, .16), .60, 1.7), mul((.16, .9, .05), add(.35, mul(g, 1.6))), mul(o, .5)), add(mul(mul(mul(o, add(.03, mul(g, 1.1))), pulse(2.2, .5, .8)), (.2, 1.3, .06)), mul(fres(3.0), (.15, 1.0, .1))), 0.0, .28)
c, g, p, t = go('Frozen'); f = sat(mul(sub(add(up(), mul(noise(p, .07, -1.0, 1.0, False, 2), .35)), .25), 1.6))
out(lerp(t((.45, .82, 1.2), .62, 1.9), (.82, .93, 1.0), mul(f, .6)), add(mul(fres(2.4), (.22, .62, 1.2)), mul(glint(p, .14, .8, 3.0), (3.0, 5.0, 7.0))), 0.0, lerp(.14, .6, f))
c, g, p, t = go('Molten'); k_ = cracks(p, .013, 13.0)
out(mul(mul(c, .8), sub(1.0, k_)), add(mul(mul(k_, pulse(2.0, .6, 1.1, mul(mask(p, 'b'), .03))), (9.0, 2.0, .2)), mul(fres(3.0), (1.3, .28, .03))), 0.0, .7)
c, g, p, t = go('Shadow'); s = noise(add(p, mul(time(), (0.0, 0.0, -18.0))), .02, 0.0, 1.0, True, 3)
out(mul(t((.5, .4, .8), .6, 1.5), .42), add(mul(pw(s, 5.0), (.10, .015, .30)), mul(fres(2.6), (.42, .08, 1.3))), 0.0, .5)
c, g, p, t = go('Ghost', True); fr = fres(2.0)
out(t((.62, .95, 1.2), .5, 1.8), add(mul(t((.62, .95, 1.2), .5, 1.8), .45), mul(fr, (.3, .85, 1.2))), 0.0, .35, add(.55, mul(fr, .4)))
c, g, p, t = go('Cosmic'); neb = noise(p, .014, 0.0, 1.0, True, 3); dk = add(.3, mul(sat(sub(1.0, mul(g, 2.4))), .7))
out(mul(t((.22, .30, 1.0), .6, 1.7), .75), add(add(mul(glint(p, .09, .8, 5.0), (12.0, 12.0, 16.0)), mul(mul(mul(pw(neb, 2.0), dk), .45), lerp((.05, .22, 1.1), (1.0, .08, .75), noise(p, .02, 0.0, 1.0, False, 1)))), mul(fres(3.0), (.12, .4, 1.6))), 0.0, .25)
c, g, p, t = go('Glitch'); st = floor(mul(time(), 8.0)); bd = floor(add(mul(mask(p, 'b'), .035), mul(st, .37))); r = hash1(add(bd, mul(st, 3.1))); on = sat(mul(sub(r, .66), 20.0))
bc = lerp((0.0, 1.0, .85), (1.0, .05, .9), sat(mul(sub(hash1(add(bd, 7.0)), .5), 20.0))); sc = sat(mul(sub(frac(add(mul(mask(p, 'b'), .25), mul(time(), 3.0))), .85), 6.0))
out(lerp(t((.35, 1.0, .6), .25, 1.7), mul(mul(g, 2.0), bc), mul(on, .8)), add(mul(on, mul(bc, add(.25, mul(g, 6.0)))), mul(sc, (.1, .7, .4))), 0.0, .4)
c, g, p, t = go('Prism'); h = add(add(mul(mask(p, 'b'), .016), mul(time(), .12)), mul(fres(1.5), .5)); rb = add(.5, mul(cos(add(h, (0.0, .33, .67))), .5))
out(lerp(c, mul(mul(g, 2.6), rb), .62), add(mul(fres(2.4), mul(rb, 1.6)), mul(glint(p, .13, .8, 5.0), mul(rb, 7.0))), .25, .14)
c, g, p, t = go('Candy'); d = add(mul(add(mask(p, 'r'), mul(mask(p, 'b'), .6)), .03), mul(time(), .15)); s = sat(mul(sub(absv(sub(frac(d), .5)), .25), 14.0)); pal = lerp((1.0, .22, .55), (.22, .66, 1.0), s)
out(lerp(c, mul(add(mul(g, 1.7), .12), pal), .64), add(mul(fres(4.0), (.55, .3, .55)), mul(pal, .05)), 0.0, .12)
c, g, p, t = go('Crystal'); n = E(X.MaterialExpressionPixelNormalWS); q = floor(mul(mask(n, 'rgb'), 2.5)); fa = hash1(add(add(mask(q, 'r'), mul(mask(q, 'g'), 3.7)), mul(mask(q, 'b'), 7.3)))
out(mul(t((1.25, .42, .95), .66, 1.9), add(.65, mul(fa, .8))), add(add(mul(fres(1.8), (1.4, .35, 1.1)), mul(pw(fa, 3.0), (.24, .05, .18))), mul(glint(p, .15, .8, 4.0), (7.0, 5.0, 9.0))), .3, .08)
c, g, p, t = go('Crimson'); v = cracks(p, .013, 14.0)
out(lerp(mul(t((1.0, .13, .12), .62, 1.9), .75), (.5, 0.0, .02), v), add(mul(mul(v, pulse(4.0, .15, 1.0, mul(mask(p, 'b'), -.03))), (6.0, .2, .3)), mul(fres(3.2), (1.6, .05, .1))), 0.0, .42)
print('12 built')
