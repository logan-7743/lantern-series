# QC: crop a box of a drawing, enlarged, with a source-pixel grid, for measuring.   usage: zoom.py out.jpg key x0 y0 x1 y1 [step] [key x0 ...]  (several boxes separated by '/')
import sys, os
from PIL import Image, ImageDraw
G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'gen/'); ts = []
for grp in ' '.join(sys.argv[2:]).split('/'):
    a = grp.split(); k = a[0]; x0, y0, x1, y1 = map(int, a[1:5]); st = int(a[5]) if len(a) > 5 else 10; z = min(940 / (x1 - x0), 620 / (y1 - y0))
    im = Image.open(G + k + '.png').convert('RGB').crop((x0, y0, x1, y1)).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS); d = ImageDraw.Draw(im)
    for x in range(-(-x0 // st) * st, x1, st): X = (x - x0) * z; big = x % (st * 5) == 0; d.line([(X, 0), (X, 18 if big else 8)], fill=(255, 0, 0)); big and d.text((X + 2, 16), str(x), fill=(255, 0, 0))
    for y in range(-(-y0 // st) * st, y1, st): Y = (y - y0) * z; big = y % (st * 5) == 0; d.line([(0, Y), (18 if big else 8, Y)], fill=(255, 0, 0)); d.text((20, Y - 5), str(y), fill=(255, 0, 0)) if (big or z * st > 24) else None
    d.text((60, 4), k, fill=(255, 255, 0)); ts.append(im)
s = Image.new('RGB', (950 * 2, 630 * (-(-len(ts) // 2))))
for i, t in enumerate(ts): s.paste(t, (950 * (i % 2), 630 * (i // 2)))
s.save(sys.argv[1], quality=90)
