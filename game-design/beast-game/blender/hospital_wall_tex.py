"""Hospital wall textures from the CC0 sources: waist-high green tile (hospital_tile_*) and stained, dripping painted plaster above (hospital_wall2_*)."""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "indoor_src"); FT = os.path.join(H, "furniture_src"); R = random.Random(7)
N = 1024; T = N // 8                                                      # one repeat = 120 cm = 8 tiles of 15 cm
blot = ImageOps.autocontrast(ImageOps.grayscale(Image.open(os.path.join(FT, "rusty_metal_02_diff.jpg")).resize((N, N))))
def stains(img, k):                                                      # brown blotches multiplied in, strength k
    return ImageChops.multiply(img, ImageOps.colorize(blot, tuple(int(255 - (255 - c) * k) for c in (120, 90, 50)), (255, 255, 255)))
# --- tile
tile = Image.new("RGB", (N, N)); d = ImageDraw.Draw(tile); rough = Image.new("L", (N, N), 60); dr = ImageDraw.Draw(rough)
for i in range(8):
    for j in range(8):
        v = R.uniform(.85, 1.05); dark = R.random() < .06
        c = tuple(int(x * v * (.55 if dark else 1)) for x in (150, 178, 160))
        d.rectangle((i * T, j * T, i * T + T - 1, j * T + T - 1), fill=(88, 92, 84)); d.rectangle((i * T + 4, j * T + 4, i * T + T - 5, j * T + T - 5), fill=c)
        dr.rectangle((i * T, j * T, i * T + T - 1, j * T + T - 1), fill=200); dr.rectangle((i * T + 4, j * T + 4, i * T + T - 5, j * T + T - 5), fill=55)
        if R.random() < .1: d.line([(i * T + R.randint(10, T - 10), j * T + 5), (i * T + R.randint(10, T - 10), j * T + T - 5)], fill=(60, 62, 56), width=2)   # crack
grad = ImageOps.flip(Image.linear_gradient("L").resize((N, N)))                        # UV v = z / 120: image bottom row is the floor
tile = ImageChops.multiply(tile, ImageOps.colorize(grad, (150, 130, 100), (255, 255, 255))); tile = stains(tile, .55)
tile.save(os.path.join(SRC, "hospital_tile_diff.jpg"), quality=92); rough.save(os.path.join(SRC, "hospital_tile_rough.jpg"), quality=92)
nor = Image.new("RGB", (N, N), (128, 128, 255)); nd = ImageDraw.Draw(nor)
for k in range(9):
    nd.rectangle((k * T - 2, 0, k * T + 1, N), fill=(60, 128, 230)); nd.rectangle((k * T + 2, 0, k * T + 4, N), fill=(196, 128, 230))
    nd.rectangle((0, k * T - 2, N, k * T + 1), fill=(128, 196, 230)); nd.rectangle((0, k * T + 2, N, k * T + 4), fill=(128, 60, 230))
nor.save(os.path.join(SRC, "hospital_tile_nor.jpg"), quality=92)
# --- upper wall: sickly cream paint, stains, rust drips down from the top of each repeat
w = Image.open(os.path.join(SRC, "hospital_wall_diff.jpg")).convert("RGB").resize((N, N))
w = ImageChops.multiply(w, Image.new("RGB", (N, N), (235, 232, 205))); w = stains(w, .45)
drip = Image.new("L", (N, N), 255); dd = ImageDraw.Draw(drip)
for _ in range(40):
    x = R.randint(0, N); y0 = R.randint(0, N // 3); L = R.randint(80, 600)
    for y in range(y0, min(N, y0 + L), 3): dd.ellipse((x - 3, y, x + 3, y + 4), fill=int(255 - 110 * (1 - (y - y0) / L))); x += R.choice((-1, 0, 0, 0, 1))
drip = drip.filter(ImageFilter.GaussianBlur(2))
w = ImageChops.multiply(w, ImageOps.colorize(drip, (110, 85, 55), (255, 255, 255)))
w.save(os.path.join(SRC, "hospital_wall2_diff.jpg"), quality=92)
for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"hospital_wall_{m}.jpg")).resize((N, N)).save(os.path.join(SRC, f"hospital_wall2_{m}.jpg"), quality=92)
print("ok")
