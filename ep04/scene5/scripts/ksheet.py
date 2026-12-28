# QC: key drawings side by side.  usage: ksheet.py out.jpg key key ...   (tiles 960x640)
import sys
from PIL import Image, ImageDraw
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene5/gen/'
ks = sys.argv[2:]; cols = 2; rows = (len(ks) + 1) // 2
sh = Image.new('RGB', (960 * cols, 640 * rows))
for i, k in enumerate(ks):
    im = Image.open(G + k + '.png').convert('RGB').resize((960, 640), Image.LANCZOS); ImageDraw.Draw(im).text((8, 6), k, fill=(255, 255, 0))
    sh.paste(im, (960 * (i % cols), 640 * (i // cols)))
sh.save(sys.argv[1], quality=88)
