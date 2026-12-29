# QC helper: keys side by side with a 100 px source grid (labels every 200), to read off coordinates.  usage: gridsheet.py out.jpg key key ...
import sys
from PIL import Image, ImageDraw
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene3/gen/'
ks = sys.argv[2:]; cols = 2; rows = (len(ks) + 1) // 2
sh = Image.new('RGB', (960 * cols, 640 * rows))
for i, k in enumerate(ks):
    im = Image.open(G + k + '.png').convert('RGB').resize((960, 640), Image.LANCZOS); d = ImageDraw.Draw(im)
    for x in range(100, 1536, 100):
        d.line([(x * .625, 0), (x * .625, 640)], fill=(255, 255, 0) if x % 200 == 0 else (120, 120, 0), width=1)
        if x % 200 == 0: d.text((x * .625 + 2, 2), str(x), fill=(255, 255, 0))
    for y in range(100, 1024, 100):
        d.line([(0, y * .625), (960, y * .625)], fill=(255, 255, 0) if y % 200 == 0 else (120, 120, 0), width=1)
        if y % 200 == 0: d.text((2, y * .625 + 2), str(y), fill=(255, 255, 0))
    d.text((40, 20), k, fill=(0, 255, 255))
    sh.paste(im, (960 * (i % cols), 640 * (i // cols)))
sh.save(sys.argv[1], quality=85)
