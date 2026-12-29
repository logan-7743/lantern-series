# Before/after pairs of every softened drawing, for review.   usage: qc_pairs.py OUT.jpg [key-prefix ...]   (default: everything in soft_config.SOFT)
import sys, os, importlib
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soft_config
_t = importlib.import_module('try'); pair, E = _t.pair, _t.E
out = sys.argv[1]; pre = sys.argv[2:]
keys = [k for k in soft_config.SOFT if (not pre or any(k.startswith(p) for p in pre)) and os.path.exists(E + k.replace('/', '/gen/', 1))]
CW, CH, cols = 900, 470, 2
rows = (len(keys) + cols - 1) // cols
sh = Image.new('RGB', (cols * CW, rows * CH), (18, 18, 18)); d = ImageDraw.Draw(sh)
for i, k in enumerate(keys):
    im, ch = pair(k, scale=1)
    s = min((CW - 10) / im.width, (CH - 30) / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x, y = (i % cols) * CW, (i // cols) * CH
    sh.paste(im, (x + 5, y + 26)); d.text((x + 8, y + 6), f'{k}   before | after   ({int(ch.sum())} px changed)', fill=(255, 230, 90))
sh.save(out, quality=90); print('wrote', out, len(keys), 'pairs', sh.size)
