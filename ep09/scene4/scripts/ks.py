# contact sheet of drawings, 960x640 tiles.  usage: ks.py out.jpg cols key-or-path ...
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys
from PIL import Image, ImageDraw
G=_R + '/ep09/scene4/gen/'; c=int(sys.argv[2]); ks=sys.argv[3:]
r=(len(ks)+c-1)//c; sh=Image.new('RGB',(960*c,640*r))
for i,k in enumerate(ks):
    im=Image.open(k if k.startswith('/') else G+k+'.png').convert('RGB').resize((960,640),Image.LANCZOS); ImageDraw.Draw(im).text((6,6),k,fill=(255,0,0)); sh.paste(im,(960*(i%c),640*(i//c)))
sh.save(sys.argv[1],quality=88)
