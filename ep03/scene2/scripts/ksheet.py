# QC: contact sheet of key drawings.  usage: ksheet.py out.jpg cols key key ...
import sys
from PIL import Image, ImageDraw
G='/Users/loganbishop/Documents/Personal/lantern-series/ep03/scene2/gen/'
out, cols, ks = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
tw, th = 1920 // cols, int(1920 // cols * 2 / 3); rows = (len(ks) + cols - 1) // cols
sh = Image.new('RGB', (tw * cols, th * rows))
for i, k in enumerate(ks):
    im = Image.open(G + k + '.png').convert('RGB').resize((tw, th), Image.LANCZOS); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 140, 14], fill=(0, 0, 0)); d.text((3, 1), k, fill=(255, 255, 0)); sh.paste(im, (tw * (i % cols), th * (i // cols)))
sh.save(out, quality=90)
