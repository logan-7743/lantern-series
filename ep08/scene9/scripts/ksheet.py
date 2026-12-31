# QC: key drawings side by side.  usage: ksheet.py out.jpg key key ...   (tiles 960x640)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys
from PIL import Image, ImageDraw
G = _R + '/ep08/scene9/gen/'
ks = sys.argv[2:]; cols = 2; rows = (len(ks) + 1) // 2
sh = Image.new('RGB', (960 * cols, 640 * rows))
for i, k in enumerate(ks):
    im = Image.open(G + k + '.png').convert('RGB').resize((960, 640), Image.LANCZOS); ImageDraw.Draw(im).text((8, 6), k, fill=(255, 255, 0))
    sh.paste(im, (960 * (i % cols), 640 * (i // cols)))
sh.save(sys.argv[1], quality=88)
