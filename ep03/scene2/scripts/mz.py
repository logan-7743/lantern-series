# zoom a region of a key with a 10 px grid for measuring mouths.  usage: mz.py key x0 y0 x1 y1 [scale]
import sys; from PIL import Image, ImageDraw
k, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6]); sc = int(sys.argv[6]) if len(sys.argv) > 6 else 5
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/scene2/gen/'
im = Image.open(G + k + '.png').convert('RGB').crop((x0, y0, x1, y1)).resize(((x1 - x0) * sc, (y1 - y0) * sc), Image.LANCZOS); d = ImageDraw.Draw(im)
for x in range(x0 - x0 % 10 + 10, x1, 10):
    d.line([((x - x0) * sc, 0), ((x - x0) * sc, im.size[1])], fill=(255, 255, 0) if x % 50 == 0 else (90, 90, 0), width=1)
    if x % 50 == 0: d.text(((x - x0) * sc + 2, 2), str(x), fill=(255, 255, 0))
for y in range(y0 - y0 % 10 + 10, y1, 10):
    d.line([(0, (y - y0) * sc), (im.size[0], (y - y0) * sc)], fill=(255, 255, 0) if y % 50 == 0 else (90, 90, 0), width=1)
    if y % 50 == 0: d.text((2, (y - y0) * sc + 2), str(y), fill=(255, 255, 0))
im.save('/private/tmp/claude-501/s/727487045136/scratchpad/e3s2/mz_' + k + '.jpg', quality=90)
