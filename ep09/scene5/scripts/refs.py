# One composite reference picture per drawing (drawn sheets only), so that one attached image carries several characters and the set: cheaper than four attachments.   usage: imported by jobs5.py
import os
from PIL import Image
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = _R + '/ep09/ref/'; G = _R + '/ep09/scene5/gen/'
CELL = {'Lh': ('logan_hoodie.png', (800, 0, 1536, 700)), 'Lf': ('logan_hoodie.png', (40, 0, 860, 1010)), 'gl': ('lantern_glasses.png', (770, 0, 1536, 560)),
        'Sh': ('siyu_ring.png', (680, 20, 1130, 470)), 'Sb': ('siyu_cage.png', (600, 20, 1240, 1000)), 'Th': ('tielan_apron.png', (900, 60, 1536, 1000)), 'Tf': ('tielan_apron.png', (60, 20, 880, 1010)),
        'Mh': ('tiema.png', (880, 90, 1536, 980)), 'Mf': ('tiema.png', (20, 30, 840, 1010)), 'Bh': ('baishifu.png', (840, 0, 1536, 980)), 'Bf': ('baishifu.png', (60, 0, 420, 1000)),
        'set': ('set_shop.png', (0, 0, 1536, 1024)), 'press': ('set_shop.png', (1080, 340, 1536, 820))}
def cell(k, w=512, h=512, bg=(200, 200, 200)):
    f, box = CELL[k]; im = Image.open(REF + f).convert('RGB').crop(box)
    s = min(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); t = Image.new('RGB', (w, h), bg); t.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return t
def sheet(name, ks):
    cols = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 3}[len(ks)]; rows = -(-len(ks) // cols); w, h = 1536 // cols, 1024 // rows; s = Image.new('RGB', (1536, 1024), (200, 200, 200))
    for i, k in enumerate(ks): s.paste(cell(k, w, h), (w * (i % cols), h * (i // cols)))
    s.save(G + f'refs/{name}.png'); return f'ep09/scene5/gen/refs/{name}.png'
