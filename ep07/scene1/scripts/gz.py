# QC: gridded zoom crops for measuring points.  usage: gz.py out.png key,x0,y0,x1,y1 ...
import sys
from PIL import Image, ImageDraw
T = []
for a in sys.argv[2:]:
    k, *b = a.split(','); b = list(map(int, b)); im = Image.open(f'../gen/{k}.png').convert('RGB').crop(b); z = 600 / max(im.size); im = im.resize((int(im.width * z), int(im.height * z)), 1); d = ImageDraw.Draw(im)
    st = max(5, int(round((b[2] - b[0]) / 8 / 5)) * 5)
    for x in range((b[0] // st + 1) * st, b[2], st): d.line([((x - b[0]) * z, 0), ((x - b[0]) * z, im.height)], fill=(0, 255, 255) if x % (2 * st) else (255, 255, 0)); d.text(((x - b[0]) * z + 2, 2), str(x), fill=(255, 255, 255))
    for y in range((b[1] // st + 1) * st, b[3], st): d.line([(0, (y - b[1]) * z), (im.width, (y - b[1]) * z)], fill=(0, 255, 255) if y % (2 * st) else (255, 255, 0)); d.text((2, (y - b[1]) * z + 2), str(y), fill=(255, 255, 255))
    d.text((40, 20), k, fill=(255, 0, 0)); T.append(im)
S = Image.new('RGB', (1830, 610 * ((len(T) + 2) // 3)))
for i, im in enumerate(T): S.paste(im, (i % 3 * 610, i // 3 * 610))
S.save(sys.argv[1])
