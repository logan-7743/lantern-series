# Several drawn sheets on one picture, so that one attached image carries the set and the people (an attached image costs about US$0.016).   usage: mkrefs6.py   -> gen/refs/*.png
import os
from PIL import Image
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = _R + '/ep09/ref/'; OUT = _R + '/ep09/scene6/gen/refs/'; os.makedirs(OUT, exist_ok=True)
P = {'set': ('set_shop.png', (80, 0, 1486, 1024)), 'logan': ('logan_hoodie.png', (760, 0, 1536, 1024)), 'loganf': ('logan_hoodie.png', (90, 0, 480, 1000)), 'gl': ('lantern_glasses.png', (780, 575, 1510, 1010)), 'siyu': ('siyu_phone.png', (480, 0, 1240, 1024)), 'bai': ('baishifu.png', None), 'tiema': ('tiema.png', None), 'tielan': ('tielan_apron.png', None)}
def im(k): f, b = P[k]; i = Image.open(REF + f).convert('RGB'); return i.crop(b) if b else i
def sheet(name, cells):
    s = Image.new('RGB', (1536, 1024), (150, 150, 152))
    for k, (x, y, w, h) in cells.items():
        i = im(k); r = min(w / i.width, h / i.height); i = i.resize((int(i.width * r), int(i.height * r)), Image.LANCZOS); s.paste(i, (x + (w - i.width) // 2, y + (h - i.height) // 2))
    s.save(OUT + name + '.png')
sheet('lg', {'logan': (0, 0, 760, 1024), 'set': (770, 0, 766, 560), 'gl': (770, 570, 766, 454)})
sheet('si', {'siyu': (0, 0, 760, 1024), 'set': (770, 200, 766, 560)})
sheet('lgsi', {'logan': (0, 0, 510, 660), 'siyu': (515, 0, 490, 660), 'set': (1010, 0, 526, 400), 'gl': (1010, 410, 526, 310)})
sheet('ma', {'tiema': (0, 0, 900, 1024), 'set': (910, 200, 626, 500)})
sheet('tl', {'tielan': (0, 0, 960, 1024), 'set': (970, 200, 566, 500)})
sheet('lgbai', {'logan': (0, 0, 560, 740), 'bai': (570, 0, 966, 640), 'set': (570, 645, 500, 379), 'gl': (1080, 650, 456, 320)})
sheet('all', {'set': (0, 0, 800, 580), 'loganf': (0, 584, 190, 440), 'logan': (190, 584, 330, 440), 'siyu': (810, 0, 330, 440), 'bai': (1145, 0, 391, 300), 'tiema': (1145, 305, 391, 270), 'tielan': (810, 580, 720, 440)})
