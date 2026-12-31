# The one-centimetre gap of scene 7 row 1: the drawing came back with the glove touching his neck. Cut a thin sliver of night sky between glove and neck (code, no image call).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND
from PIL import Image, ImageDraw
im = Image.open(CAND + 'rejected/fall_side_before_gap.png').convert('RGB'); S = 8; B = (930, 200, 990, 285)
E = [(949, 211), (956.5, 216), (962, 222.5), (965.6, 231), (966.6, 240), (965.6, 249), (962.5, 257), (956.5, 264), (949.5, 268.6)]     # the right edge of the glove
c = im.crop(B).resize(((B[2] - B[0]) * S, (B[3] - B[1]) * S), Image.LANCZOS); d = ImageDraw.Draw(c)
def off(k): cx, cy = 938, 240; return [((x + (x - cx) / ((x - cx) ** 2 + (y - cy) ** 2) ** .5 * k - B[0]) * S, (y + (y - cy) / ((x - cx) ** 2 + (y - cy) ** 2) ** .5 * k - B[1]) * S) for x, y in E]
def line(k, w, col):
    p = off(k); d.line(p, fill=col, width=round(w * S), joint='curve')
line(5.6, 2.0, (40, 24, 20)); line(2.4, 5.4, im.getpixel((900, 180)))
im.paste(c.resize((B[2] - B[0], B[3] - B[1]), Image.LANCZOS), B[:2]); im.save(sys.argv[1])
