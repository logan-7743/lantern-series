# Small code corrections on the drawings.  gen/<k>.png -> gen/layers/key_<k>.png
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene3/gen/'
IM = {}
def get(k):
    if k not in IM: IM[k] = np.array(Image.open(G + k + '.png').convert('RGB')).astype(np.float32)
    return IM[k]
def paint(k, fn, col, a=1.0, S=8, blur=0.0):
    """draw at 8x and shrink: fn(mask, S)"""
    im = get(k); h, w = im.shape[:2]; x0, y0, x1, y1 = fn.box; m = np.zeros(((y1 - y0) * S, (x1 - x0) * S), np.uint8); fn(m, lambda x, y: (int((x - x0) * S), int((y - y0) * S)), S)
    m = cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    if blur: m = cv2.GaussianBlur(m, (0, 0), blur)
    m = (m * a)[..., None]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m
def box(*b):
    def d(f): f.box = b; return f
    return d
# the gold barrel on HIS right temple arm
for k, (x, y, s, ang) in {'roof': (708, 175, 7, 80), 'net_miss': (1011, 108, 6, 25), 'wide1': (1382, 90, 6, 8)}.items():
    @box(x - 14, y - 14, x + 14, y + 14)
    def f(m, P, S): c = P(x, y); cv2.ellipse(m, c, (int(s * S), int(s * S * 0.5)), ang, 0, 360, 255, -1)
    paint(k, f, (204, 158, 66))
# the glasses the model forgot on the small monkeys: thin dark-grey rectangular frames
def specs(k, lens, bridge, arm, gold, th):
    xs = [p[0] for l in lens for p in l] + [p[0] for p in arm]; ys = [p[1] for l in lens for p in l] + [p[1] for p in arm]; b = (int(min(xs)) - 6, int(min(ys)) - 6, int(max(xs)) + 7, int(max(ys)) + 7)
    @box(*b)
    def f(m, P, S):
        for l in lens: cv2.polylines(m, [np.int32([P(*p) for p in l])], True, 255, int(th * S), cv2.LINE_AA)
        for l in (bridge, arm): cv2.line(m, P(*l[0]), P(*l[1]), 255, int(th * S), cv2.LINE_AA)
    paint(k, f, (34, 36, 44))
    @box(*b)
    def g(m, P, S): cv2.line(m, P(*gold[0]), P(*gold[1]), 255, int(th * 1.6 * S), cv2.LINE_AA)
    paint(k, g, (214, 166, 70))
specs('luye_show', [[(891, 45), (904, 47), (903, 56), (891, 54)], [(909, 48), (920, 51), (918, 59), (908, 57)]], [(904, 50), (909, 51)], [(891, 47), (880, 44)], [(887, 46), (882, 44.5)], 1.2)
specs('station', [[(1166, 180), (1171.5, 180), (1171.5, 184.5), (1166, 184.5)], [(1174, 180), (1181, 180), (1181, 184.5), (1174, 184.5)]], [(1171.5, 181.5), (1174, 181.5)], [(1181, 181), (1190, 179)], [(1166, 180.5), (1165, 180.5)], 0.9)
# 老六's slap print is on HIS left cheek also where he looks back over his left shoulder (station)
for i in range(4):
    @box(812, 418, 842, 446)
    def f(m, P, S): cv2.line(m, P(825 - 0.2 * i, 427.5 + i * 1.9), P(829 - 0.2 * i, 427 + i * 1.9), 255, int(1.2 * S), cv2.LINE_AA)
    paint('station', f, (205, 66, 56), 0.5, blur=0.35)
# slap prints drawn as hard bars: softened (skin only, inside a round soft mask)
for k, (x, y, r) in {'turn': (711, 400, 27), 'run17': (826, 457, 24), 'leap': (1033, 189, 24), 'sway': (763, 305, 22), 'mpov': (985, 275, 20)}.items():
    im = get(k); m = np.zeros(im.shape[:2], np.float32); cv2.circle(m, (x, y), r, 1.0, -1); red = ((im[..., 0] - im[..., 1] > 70) & (im[..., 0] > 120)).astype(np.float32); red = cv2.dilate(red, np.ones((5, 5)))
    m = cv2.GaussianBlur(m * red, (0, 0), 1.5)[..., None]; im[:] = im * (1 - m) + cv2.GaussianBlur(im, (0, 0), 2.0) * m
# finger: the net on the ground came out brown with a wooden grip; the prop is dark green mesh, silver handle, black grip
im = get('finger'); y0, y1, x0, x1 = 640, 880, 1110, 1536; r = im[y0:y1, x0:x1]; poly = np.zeros(r.shape[:2], np.uint8)
cv2.fillPoly(poly, [np.int32([(6, 160), (60, 108), (180, 30), (330, 18), (425, 60), (425, 200), (260, 208), (130, 188), (30, 150)])], 1)
pg = cv2.GaussianBlur(poly.astype(np.float32), (0, 0), 1.5)[..., None] * 0.8; r[:] = r * (1 - pg) + (r.mean(2, keepdims=True) * np.array([0.94, 1.02, 0.97])) * pg      # rim: no brown
lum = r.mean(2); loc = cv2.GaussianBlur(lum, (0, 0), 6); mesh = np.clip((loc - lum) / 30, 0, 1) * poly; mesh = cv2.GaussianBlur(mesh.astype(np.float32), (0, 0), 0.6)[..., None]
r[:] = r * (1 - mesh * 0.55) + (np.array([24, 52, 40]) + lum[..., None] * 0.35) * mesh * 0.55
hs = cv2.cvtColor(r.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV); hm = np.zeros(r.shape[:2], np.uint8); cv2.fillPoly(hm, [np.int32([(38, 150), (122, 172), (122, 192), (36, 170)])], 1)
hm = cv2.GaussianBlur((hm * (hs[..., 1] > 60)).astype(np.float32), (0, 0), 1.0)[..., None]; g = r.mean(2, keepdims=True); r[:] = r * (1 - hm) + g * 0.45 * hm
for k, im in IM.items(): Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(G + f'layers/key_{k}.png')
print(list(IM))
