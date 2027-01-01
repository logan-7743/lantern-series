# zoom.py out.jpg key x0 y0 x1 y1 [key x0 y0 x1 y1 ...]   crops of the drawings used by the renderer, side by side, with a source-pixel ruler every 10 px
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, os
from PIL import Image, ImageDraw
G = _R + '/ep08/scene7/gen/'
a = sys.argv[2:]; T = []
for i in range(0, len(a), 5):
    k = a[i]; b = [int(v) for v in a[i + 1:i + 5]]; p = next(q for q in (G + f'layers/key_{k}.png', G + k + '.png') if os.path.exists(q)); im = Image.open(p).convert('RGB').crop(b); f = 700 / (b[3] - b[1]); im = im.resize((int((b[2] - b[0]) * f), 700), 3); d = ImageDraw.Draw(im)
    for x in range((b[0] // 10 + 1) * 10, b[2], 10): d.line([((x - b[0]) * f, 0), ((x - b[0]) * f, 14 if x % 50 == 0 else 7)], fill=(0, 255, 0)); (d.text(((x - b[0]) * f + 2, 12), str(x), fill=(0, 255, 0)) if x % (20 if b[2] - b[0] < 150 else 50) == 0 else None)
    for y in range((b[1] // 10 + 1) * 10, b[3], 10): d.line([(0, (y - b[1]) * f), (14 if y % 50 == 0 else 7, (y - b[1]) * f)], fill=(0, 255, 0)); (d.text((16, (y - b[1]) * f - 5), str(y), fill=(0, 255, 0)) if y % (20 if b[3] - b[1] < 150 else 50) == 0 else None)
    d.text((40, 680), k, fill=(255, 255, 0)); T.append(im)
o = Image.new('RGB', (sum(t.width for t in T) + 6 * len(T), 700)); x = 0
for t in T: o.paste(t, (x, 0)); x += t.width + 6
o.save(sys.argv[1], quality=90)
