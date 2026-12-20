"""Portrait (P_<Name>.png) + locked silhouette (S_<Name>.png) from a Meshy front thumb (already transparent).
python ui/make_portraits.py name [name ...]   (raw folder name, lower case; run from steal-tycoon/)"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for n in sys.argv[1:]:
    im = Image.open(os.path.join(ROOT, 'meshy', 'raw', n, 'thumb_front.png')).convert('RGBA')
    im = im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
    side = int(max(im.size) * 1.08)
    sq = Image.new('RGBA', (side, side))
    sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    sq = sq.resize((256, 256), Image.LANCZOS)
    sq.save(os.path.join(HERE, 'portraits', f'P_{n.capitalize()}.png'))
    sil = Image.new('RGBA', sq.size, (8, 4, 18, 255))
    sil.putalpha(sq.getchannel('A'))
    sil.save(os.path.join(HERE, 'silhouettes', f'S_{n.capitalize()}.png'))
    print('ok', n)
