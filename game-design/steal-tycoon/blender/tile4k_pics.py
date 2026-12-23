"""The pictures for tile4k.py: 4096 colour + bump -> four 2048 / 1024 quarters with 8 px of overlap. python tile4k_pics.py <out root> <raw name>..."""
import sys, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
for n in sys.argv[2:]:
    for suf, tag, size in (('', 'C', 2048), ('_normal', 'N', 1024)):
        a = Image.open(f'meshy/raw/{n}/retex4k/{n}{suf}.png').convert('RGB'); W = a.width; big = Image.new('RGB', (W + 16, W + 16)); big.paste(a.resize((W + 16, W + 16)), (0, 0)); big.paste(a, (8, 8)); h = W // 2
        for k in range(4):
            i, j = k % 2, k // 2; y = h * (1 - j)                  # picture row 0 is v = 1
            big.crop((h * i, y, h * i + h + 16, y + h + 16)).resize((size, size), Image.LANCZOS).save(f'{sys.argv[1]}/{n}/T_{n}_{tag}{k}.png')
    print(n, 'ok')
