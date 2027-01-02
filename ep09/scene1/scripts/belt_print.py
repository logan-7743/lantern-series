# GFC on the belt plate: ui9.belt_on, keeping only the letters. The function's engraved ring runs through the G and the C; the drawn plate already has its own rim.
# writes gen/shared/belt_press.png (blank), belt_quad.json, belt_press_gfc.png (printed).   usage: belt_print.py
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
import sys, json, shutil, numpy as np
from PIL import Image
sys.path.insert(0, _R + '/ep09/ref/scripts'); import ui9
G = _R + '/ep09/scene1/gen/'; S = G + 'shared/'
CX, CY, HX, HY = 849, 308, 124, 122
Q = ((CX - HX, CY - HY), (CX + HX, CY - HY), (CX + HX, CY + HY), (CX - HX, CY + HY))
def letters(im, quad=None):
    """the function's own print with its ring switched off for this one call"""
    D = ui9.ImageDraw.ImageDraw; keep = D.ellipse; D.ellipse = lambda *a, **k: None
    try: return ui9.belt_on(im, quad or Q)
    finally: D.ellipse = keep
if __name__ == '__main__':
    shutil.copy(G + 'belt_press.png', S + 'belt_press.png'); im = np.array(Image.open(G + 'belt_press.png').convert('RGB')).astype(np.float32) / 255
    Image.fromarray((letters(im) * 255 + .5).astype(np.uint8)).save(S + 'belt_press_gfc.png')
    json.dump({'image': 'belt_press.png', 'size': [1536, 1024], 'quad': Q, 'use': 'ui9.belt_on(src, quad)', 'printed': 'belt_press_gfc.png = the same drawing with GFC already on it and without the ring that cuts through the letters. Scene 1 uses this one: use it too, so that the belt looks the same.'}, open(S + 'belt_quad.json', 'w'), indent=1)
