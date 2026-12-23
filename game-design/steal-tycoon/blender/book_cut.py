"""Cuts the UEFN photos of uefn/book_shoot.py into Monster Book pictures (128 px, see-through background).
The nine trait pages are the Normal photo with the trait's effect painted around it (in the game those are moving particles).
python book_cut.py <photo dir> <out dir> [Look ...]. Photos: c_<Look>_<half>.png and m_<half>.png (white monsters on black, same camera).
Self-check: every picture must hold a monster (3-90 % covered) that does not touch the edge of its cell."""
import re, sys, os, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
SRC, OUT, LOOKS = sys.argv[1], sys.argv[2], sys.argv[3:]
here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, '..', 'verse', 'jar_roll.verse'), encoding='utf-8').read()
names = re.findall(r'"([^"]+)"', re.search(r'MonsterNames:\[\]string = array\{(.*?)\}', src, re.S).group(1)); os.makedirs(OUT, exist_ok=True); bad = []; n = 0
C = 1920 / 8; dy = C * 1.05   # one cell in pixels (book_shoot.py: 200 cm cells, 8 across, rows 210 cm apart)
Z = 512; TRAITS = ["Crowned", "Sparkly", "Bubbling", "Haunted", "Electrified", "Burning", "Starry", "Giant", "Demon"]
HEAD = {'Crickneck': .33, 'Gravelynx': .24}   # the head is not the highest point: where it is, 0 = left edge
def layer(): return Image.new('RGBA', (Z, Z), (0, 0, 0, 0))
def glow(im, r, k=1.0): b = im.filter(ImageFilter.GaussianBlur(r)); b.putalpha(b.getchannel('A').point(lambda v: min(255, int(v * k)))); return Image.alpha_composite(b, im)
def star(d, x, y, r, c, n=5, inner=.45, rot=0.0): d.polygon([(x + (r if q % 2 == 0 else r * inner) * math.sin(rot + math.pi * q / n), y - (r if q % 2 == 0 else r * inner) * math.cos(rot + math.pi * q / n)) for q in range(2 * n)], fill=c)
def aura(al, col, grow, blur, k): m = al.filter(ImageFilter.GaussianBlur(grow)).point(lambda v: min(255, v * 5)).filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v * k))); im = Image.new('RGBA', (Z, Z), col); im.putalpha(m); return im
def trait(mon, look, seed):
    """mon = the monster cut out at 512 px. Paints behind it and in front of it."""
    rnd = random.Random(f'{seed}{look}'); s = {'Crowned': .84, 'Giant': 1.0}.get(look, .88); off = {'Crowned': .97, 'Giant': .5, 'Burning': .8}.get(look, .6); w = round(Z * s); m = layer(); m.alpha_composite(mon.resize((w, w), Image.LANCZOS), ((Z - w) // 2, round((Z - w) * off)))
    al = m.getchannel('A'); a = np.asarray(al) > 60; ys, xs = np.where(a); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx = (x0 + x1) / 2; W, H = x1 - x0, y1 - y0; back, front = layer(), layer(); b, f = ImageDraw.Draw(back), ImageDraw.Draw(front)
    ring = lambda: (cx + math.cos(q := rnd.uniform(0, math.tau)) * W * rnd.uniform(.34, .56), (y0 + y1) / 2 + math.sin(q) * H * rnd.uniform(.30, .54))
    if look == 'Crowned':
        hx = xs[ys < y0 + max(14, H * .07)].mean(); r = min(74, max(48, W * .19)); y = y0 + r * .22
        if names[seed] in HEAD: hx = x0 + W * HEAD[names[seed]]; y = ys[abs(xs - hx) < r * .5].min() + r * .1
        p = [(-1, 0), (-1.12, -.95), (-.5, -.42), (0, -1.2), (.5, -.42), (1.12, -.95), (1, 0)]; P_ = [(hx + u * r, y + v * r) for u, v in p]
        f.polygon(P_, fill=(255, 196, 40, 255), outline=(120, 66, 0, 255), width=7); f.rectangle((hx - r, y - r * .22, hx + r, y + r * .12), fill=(255, 160, 20, 255), outline=(120, 66, 0, 255), width=6)
        for u, v, c in ((-1.12, -.95, (90, 220, 255, 255)), (0, -1.2, (255, 70, 90, 255)), (1.12, -.95, (90, 220, 255, 255))): f.ellipse((hx + u * r - 11, y + v * r - 11, hx + u * r + 11, y + v * r + 11), fill=c, outline=(120, 66, 0, 255), width=4)
        back = aura(al, (255, 200, 60, 255), 8, 14, .55)
    elif look in ('Sparkly', 'Starry'):
        for q in range(11):
            x, y = ring(); r = rnd.uniform(16, 40); d = f if q % 3 else b
            if look == 'Sparkly': star(d, x, y, r * 1.15, (255, 255, 255, 255), 4, .2)
            else: star(d, x, y, r, (255, 214, 60, 255), 5, .45, rnd.uniform(-.4, .4))
        c = (190, 235, 255, 255) if look == 'Sparkly' else (255, 190, 40, 255); front, back = glow(front, 8, 1.6), Image.alpha_composite(aura(al, c, 8, 16, .5), glow(back, 8, 1.6))
    elif look == 'Bubbling':
        for q in range(15):
            x, y = ring(); y -= H * .12; r = rnd.uniform(12, 36); d = f if q % 2 else b; d.ellipse((x - r, y - r, x + r, y + r), fill=(110, 255, 120, 95), outline=(200, 255, 190, 255), width=5); d.ellipse((x - r * .5, y - r * .55, x - r * .1, y - r * .15), fill=(255, 255, 255, 230))
        back = Image.alpha_composite(aura(al, (90, 255, 90, 255), 8, 14, .45), back)
    elif look == 'Haunted':
        for q in range(7):
            x, y = ring(); r = rnd.uniform(20, 34); d = f if q % 2 else b; L = 1 if x < cx else -1
            d.ellipse((x - r, y - r, x + r, y + r), fill=(205, 190, 255, 215)); d.polygon([(x - r * .97, y + r * .2), (x + r * .97, y + r * .2), (x + L * r * .9, y + r * 3.1)], fill=(205, 190, 255, 170)); d.ellipse((x - r * .5, y - r * .3, x - r * .1, y + r * .25), fill=(50, 20, 90, 255)); d.ellipse((x + r * .1, y - r * .3, x + r * .5, y + r * .25), fill=(50, 20, 90, 255))
        back = Image.alpha_composite(aura(al, (150, 110, 255, 255), 10, 18, .7), back)
    elif look == 'Electrified':
        for q in range(7):
            x, y = ring(); an = math.atan2(y - (y0 + y1) / 2, x - cx) + rnd.uniform(-.5, .5); pt = [(x - math.cos(an) * 60, y - math.sin(an) * 60)]
            for j in range(5): pt.append((pt[-1][0] + math.cos(an) * 26 + (-1) ** j * math.sin(an) * rnd.uniform(14, 30), pt[-1][1] + math.sin(an) * 26 - (-1) ** j * math.cos(an) * rnd.uniform(14, 30)))
            d = f if q % 3 else b; d.line(pt, fill=(70, 170, 255, 255), width=15, joint='curve'); d.line(pt, fill=(235, 250, 255, 255), width=6, joint='curve')
        front, back = glow(front, 9, 1.7), Image.alpha_composite(aura(al, (60, 150, 255, 255), 8, 16, .75), glow(back, 9, 1.7))
    elif look == 'Burning':
        for d, nf, lo, hi in ((b, 9, .5, .95), (f, 8, .16, .34)):
            for q in range(nf):
                x = x0 - 10 + (W + 20) * (q + .5) / nf; h = H * rnd.uniform(lo, hi); r = W / nf * .85; sw = rnd.uniform(-.5, .5) * r
                for k, c in ((1.0, (255, 70, 10, 235)), (.66, (255, 150, 20, 245)), (.34, (255, 235, 110, 255))):
                    pts = [(x + math.sin(math.pi * u) ** .8 * (1 - u * .35) * r * k * sd + sw * u * u, y1 + 8 - u * h * (.35 + .65 * k)) for sd, us in ((-1, np.linspace(0, 1, 12)), (1, np.linspace(1, 0, 12))) for u in us]; d.polygon(pts, fill=c)
        front, back = glow(front.filter(ImageFilter.GaussianBlur(2)), 10, 1.2), Image.alpha_composite(aura(al, (255, 90, 10, 255), 10, 20, .8), glow(back.filter(ImageFilter.GaussianBlur(3)), 12, 1.2))
    elif look == 'Giant':
        for q in range(9): x = x0 + W * (q + .5) / 9; r = rnd.uniform(24, 46); f.ellipse((x - r, min(y1, Z - 22) - r * .5, x + r, min(y1, Z - 22) + r * .7), fill=(214, 200, 178, 205))
        front = front.filter(ImageFilter.GaussianBlur(5))
    elif look == 'Demon': back = Image.alpha_composite(aura(al, (120, 0, 0, 255), 26, 26, .9), aura(al, (255, 20, 10, 255), 9, 12, 1.0))
    return Image.alpha_composite(Image.alpha_composite(back, m), front)
def small(im): p = np.asarray(im).astype(float); p[..., :3] *= p[..., 3:] / 255; r = np.asarray(Image.fromarray(p.astype('u1'), 'RGBA').resize((128, 128), Image.LANCZOS)).astype(float); q = r[..., 3:] / 255; r[..., :3] = np.where(q > .01, r[..., :3] / np.maximum(q, .01), 0); return Image.fromarray(r.clip(0, 255).astype('u1'), 'RGBA')
def plain(pre): p = np.asarray(pre).astype(float); q = p[..., 3:] / 255; p[..., :3] = np.where(q > .01, p[..., :3] / np.maximum(q, .01), 0); return Image.fromarray(p.clip(0, 255).astype('u1'), 'RGBA')
for look in LOOKS:
    for half in range((len(names) + 23) // 24):
        if not os.path.exists(f'{SRC}/c_{look}_{half}.png'): continue   # only some monsters photographed again
        im = np.asarray(Image.open(f'{SRC}/c_{look}_{half}.png').convert('RGB')).astype(float); mk = Image.open(f'{SRC}/m_{half}.png').convert('L').filter(ImageFilter.MinFilter(3)); a = np.clip((np.asarray(mk).astype(float) - 70) / 110, 0, 1)
        for k in range(24):
            i = half * 24 + k
            if i >= len(names): break
            x0 = round(k % 8 * C); y0 = round(540 + (k // 8 - 1) * dy - C / 2); al = a[y0:y0 + 240, x0:x0 + 240]; rgb = im[y0:y0 + 240, x0:x0 + 240]; cov = al.mean()
            if not .03 < cov < .9 or max(al[0].max(), al[-1].max(), al[:, 0].max(), al[:, -1].max()) > .5: bad.append((names[i], look, round(cov, 2)))
            ys, xs = np.where(al > .2); cy, cx = (ys.min() + ys.max()) / 2, (xs.min() + xs.max()) / 2; r = max(np.ptp(ys), np.ptp(xs)) / 2 * 1.06
            big = plain(Image.fromarray(np.dstack([rgb * al[..., None], al * 255]).clip(0, 255).astype('u1'), 'RGBA').transform((Z, Z), Image.EXTENT, (cx - r, cy - r, cx + r, cy + r), Image.BICUBIC)); nm = names[i].replace(' ', '')   # premultiplied while it is scaled, so no backdrop fringe
            small(big).save(f"{OUT}/T_Book_{nm}_{'Diamond' if look == 'Crystal' else look}.png"); n += 1   # the material is called Crystal, the version Diamond
            if look == 'Normal':
                for tr in TRAITS: small(trait(big, tr, i)).save(f'{OUT}/T_Book_{nm}_{tr}.png'); n += 1
print('pictures', n, 'bad', bad[:8], len(bad))
