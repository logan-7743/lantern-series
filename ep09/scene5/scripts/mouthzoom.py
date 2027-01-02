# QC helper: 4x nearest-neighbour zooms of the mouth area of each key with a 10 px source grid, to measure the closed mouth line.
# usage: mouthzoom.py out.jpg key:cx:cy[:half] ...
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
G = _R + '/ep09/scene5/gen/'
tiles = []
for a in sys.argv[2:]:
    f = a.split(':'); k, cx, cy = f[0], int(f[1]), int(f[2]); hw = int(f[3]) if len(f) > 3 else 80; hh = int(hw * 0.7); Z = 4 if hw <= 80 else 3
    im = Image.open(G + k + '.png').convert('RGB').crop((cx - hw, cy - hh, cx + hw, cy + hh)).resize((hw * 2 * Z, hh * 2 * Z), Image.NEAREST)
    d = ImageDraw.Draw(im)
    for x in range((cx - hw) // 10 * 10 + 10, cx + hw, 10):
        X = (x - cx + hw) * Z; d.line([(X, 0), (X, 8 if x % 50 else 20)], fill=(255, 0, 0), width=1)
        if x % 50 == 0: d.text((X + 2, 20), str(x), fill=(255, 0, 0))
    for y in range((cy - hh) // 10 * 10 + 10, cy + hh, 10):
        Y = (y - cy + hh) * Z; d.line([(0, Y), (8 if y % 50 else 20, Y)], fill=(255, 0, 0), width=1)
        if y % 50 == 0 or True: d.text((22, Y - 5), str(y), fill=(255, 0, 0))
    d.text((60, 4), k, fill=(255, 255, 0))
    t = Image.new('RGB', (640, 448)); t.paste(im.resize((640, int(640 * im.size[1] / im.size[0]))), (0, 0)); tiles.append(t)
cols = 3; rows = (len(tiles) + cols - 1) // cols
sh = Image.new('RGB', (640 * cols, 448 * rows))
for i, t in enumerate(tiles): sh.paste(t, (640 * (i % cols), 448 * (i // cols)))
sh.save(sys.argv[1], quality=90)
