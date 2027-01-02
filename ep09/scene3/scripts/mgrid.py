# Gridded enlargements for measuring a mouth line.   usage: mgrid.py out.jpg key:cx:cy:half ...   grid every 10 source px, labels every 20
import os, sys
from PIL import Image, ImageDraw
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
G = _R + '/ep09/scene3/gen/'; T = []
for a in sys.argv[2:]:
    k, cx, cy, h = a.split(':'); cx, cy, h = int(cx), int(cy), int(h); v = int(h * .66); im = Image.open(G + k + '.png').convert('RGB').crop((cx - h, cy - v, cx + h, cy + v)); z = 640 / (2 * h); im = im.resize((640, int(2 * v * z)), Image.LANCZOS); d = ImageDraw.Draw(im)
    for x in range((cx - h) // 10 * 10 + 10, cx + h, 10): d.line([((x - cx + h) * z, 0), ((x - cx + h) * z, im.height)], fill=(0, 120, 255) if x % 20 else (255, 0, 0)); (x % 20 == 0) and d.text(((x - cx + h) * z + 2, 2), str(x), fill=(255, 0, 0))
    for y in range((cy - v) // 10 * 10 + 10, cy + v, 10): d.line([(0, (y - cy + v) * z), (640, (y - cy + v) * z)], fill=(0, 120, 255) if y % 20 else (255, 0, 0)); (y % 20 == 0) and d.text((2, (y - cy + v) * z + 2), str(y), fill=(255, 0, 0))
    d.text((300, im.height - 14), k, fill=(0, 0, 0)); T.append(im)
H = max(t.height for t in T); R = (len(T) + 2) // 3; s = Image.new('RGB', (1920, H * R))
for i, t in enumerate(T): s.paste(t, (640 * (i % 3), H * (i // 3)))
s.save(sys.argv[1], quality=92)
