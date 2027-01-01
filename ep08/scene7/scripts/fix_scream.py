# scream2.png: the wet pillowcase came out dark blue (it is cream with flowers in every other shot) and 瘦哥's navy cap came out brown: both recoloured here.  -> gen/layers/key_scream.png
import os
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2
from PIL import Image
G = _R + '/ep08/scene7/gen/'
im = np.array(Image.open(G + 'scream2.png').convert('RGB')).astype(np.float32); h, w = im.shape[:2]
def poly(p, s=.8):
    m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.array(p, np.int32)], 1, cv2.LINE_AA); return cv2.GaussianBlur(m, (0, 0), s)
R, Gc, B = im[..., 0], im[..., 1], im[..., 2]; L = im.mean(2)
m = poly([(433, 28), (470, 28), (513, 34), (567, 13), (578, 16), (584, 49), (604, 76), (604, 94), (567, 112), (516, 125), (489, 112), (486, 88), (463, 88), (444, 57)])
k = m * np.clip((B - R + 22) / 22, 0, 1) * np.clip((L - 14) / 16, 0, 1)
cream = np.array([196, 178, 156.]) * (0.52 + 0.48 * np.clip((L - 18) / 45, 0, 1))[..., None]
im = im * (1 - k[..., None]) + cream * k[..., None]
c = poly([(1147, 226), (1160, 218), (1176, 222), (1192, 204), (1212, 199), (1232, 205), (1238, 217), (1229, 234), (1228, 250), (1205, 256), (1180, 258), (1174, 243), (1166, 256), (1156, 250), (1148, 240)])
c *= np.clip((55 - (R - B)) / 25, 0, 1); im = im * (1 - c[..., None]) + (L[..., None] * np.array([.72, .84, 1.18])) * c[..., None]
# 白师父 has no moustache: the drawn one is painted over with the skin round it
b = poly([(767, 411), (770, 401), (782, 394.5), (796, 394), (808, 395), (819, 403), (822, 416), (815, 419), (811, 411), (806, 406), (800, 404.5), (786, 404.5), (780, 409), (776, 419), (770, 419)], .7)
cy = np.mgrid[0:h, 0:w][0]; skin = np.array([188, 128, 80.]) * (0.93 + 0.07 * np.clip((cy - 394) / 10, 0, 1))[..., None]; im = im * (1 - b[..., None]) + skin * b[..., None]
li = np.zeros((h * 4, w * 4), np.uint8); cv2.polylines(li, [np.array([(778, 409), (787, 406.5), (795, 406.8), (804, 406.3), (812, 409.5)]).__mul__(4).astype(np.int32)], False, 255, 6, cv2.LINE_AA)      # the closed mouth line again
li = cv2.resize(li, (w, h), interpolation=cv2.INTER_AREA)[..., None] / 255.; im = im * (1 - li) + np.array([52, 28, 22.]) * li
o = Image.fromarray(im.clip(0, 255).astype(np.uint8)); o.save(G + 'layers/key_scream.png')
if os.environ.get('T'): a = o.crop((400, 0, 680, 150)).resize((1120, 600)); b = o.crop((1120, 130, 1260, 300)).resize((494, 600)); s = Image.new('RGB', (1614, 600)); s.paste(a, (0, 0)); s.paste(b, (1120, 0)); s.save(os.environ['T'] + '/z6.jpg')
from prep_keys import widen
k = widen(np.array(o).astype(np.float32), 2000, 90); Image.fromarray(k.clip(0, 255).astype(np.uint8)).save(G + 'layers/key_scream.png')      # wider, so that nobody's head or feet are cut in 16:9
