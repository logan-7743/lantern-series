# One composite reference picture per drawing (drawn sheets only), so that one attached image carries several characters and the set: cheaper than four attachments.   usage: imported by mkjobs.py
import os
from PIL import Image, ImageEnhance
import numpy as np
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = _R + '/ep08/ref/'; G = _R + '/ep08/scene5/gen/'
CELL = {'Lh': ('logan_roof.png', (860, 0, 1536, 676)), 'Lf': ('logan_roof.png', (20, 0, 450, 1010)), 'Ls': ('logan_roof.png', (420, 20, 870, 940)), 'gl': ('lantern_glasses.png', (770, 568, 1536, 1024)),
        'Sh': ('siyu_ring.png', (680, 20, 1130, 470)), 'Sb': ('siyu_cage.png', (600, 20, 1240, 1000)), 'Df': ('dama.png', (20, 30, 480, 960)), 'Ds': ('dama.png', (480, 30, 960, 960)), 'Dh': ('dama.png', (930, 100, 1536, 940)),
        'Rf': ('rider.png', (20, 20, 330, 960)), 'Rs': ('rider.png', (300, 30, 720, 960)), 'K': ('rider.png', (780, 440, 1030, 980)), 'Rh': ('rider.png', (1030, 90, 1536, 860)),
        'Bf': ('leizong.png', (40, 10, 440, 1000)), 'Bh': ('leizong.png', (840, 30, 1190, 380)), 'Bl': ('leizong.png', (1110, 230, 1470, 600)), 'Tc': ('stoneface.png', (60, 0, 490, 1000)), 'Th': ('stoneface.png', (900, 150, 1536, 960)),
        'set': ('set_roof_day.png', (0, 0, 1536, 1024)), 'hut': ('set_roof_day.png', (880, 120, 1536, 960)), 'stair': ('prev_stairs_ep07.png', None), 'corr': ('set_corridor.png', None)}
def sunset(im):
    a = np.array(im).astype(np.float32) / 255; a = a * np.float32([1.06, .86, .74]) + np.float32([.05, .0, .02]); return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))
def cell(k, w=512, h=512, bg=(200, 200, 200)):
    if k in CELL: f, box = CELL[k]; im = Image.open(REF + f).convert('RGB'); im = im.crop(box) if box else im
    else: im = Image.open(G + k + '.png').convert('RGB')
    if k in ('set', 'hut'): im = sunset(im)
    s = min(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); t = Image.new('RGB', (w, h), bg); t.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return t
def sheet(name, ks):
    cols = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3}[len(ks)]; rows = -(-len(ks) // cols); w, h = 1536 // cols, 1024 // rows; s = Image.new('RGB', (1536, 1024), (200, 200, 200))
    for i, k in enumerate(ks): s.paste(cell(k, w, h), (w * (i % cols), h * (i // cols)))
    s.save(G + f'refs/{name}.png'); return f'ep08/scene5/gen/refs/{name}.png'
