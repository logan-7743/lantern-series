# Whole-body fight drawings are 3:2; a 16:9 frame would cut heads or feet.  widen() adds PAD px on each side: the sky and wall are mirrored, the floor is continued row by row.
# gen/<k>.png -> gen/layers/key_<k>.png   usage: prep_keys.py [key ...]
# hit1, hit2, hit3 = the drawings for rows 1 to 3.  The owner chose fall B, C and D on January 1, 2027.
import os, sys
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2
from PIL import Image
G = _R + '/ep08/scene7/gen/'
SRC = {'hit1': _R + '/ep08/cand/fall_B.png', 'hit2': _R + '/ep08/cand/fall_C.png', 'hit3': _R + '/ep08/cand/fall_D.png'}
def widen(im, top, PAD=142, soft=60):
    im = im.copy(); im[:, :4] = im[:, 4:5]; im[:, -4:] = im[:, -5:-4]
    h, w = im.shape[:2]; out = np.zeros((h, w + 2 * PAD, 3), np.float32); out[:, PAD:PAD + w] = im; r = np.random.default_rng(3); d = np.arange(PAD) + 1.0
    for side in (0, 1):
        col = np.median(im[:, 1:9] if side == 0 else im[:, w - 9:w - 1], 1)[:, None]; mir = im[:, :PAD] if side == 0 else im[:, w - PAD:][:, ::-1]
        b1, b2 = cv2.GaussianBlur(col, (0, 0), 1.2), cv2.GaussianBlur(col, (0, 0), 7); q = np.clip(d / 70, 0, 1)[None, :, None]; rep = b1 * (1 - q) + b2 * q + r.normal(0, 1.0, (h, PAD, 1))
        k = 1 - np.clip((top - np.arange(h)) / soft, 0, 1)[:, None, None]; s_ = mir * (1 - k) + rep * k
        if side == 0: out[:, :PAD] = s_[:, ::-1]
        else: out[:, PAD + w:] = s_
    return out
TOP = {'hit1': 2000, 'hit2': 2000, 'hit3': 2000, 'pull': 2000}; PADS = {'hit2': 66, 'hit3': 40, 'pull': 72}      # mirrored all the way down: floor and sky have no body part near the edges
def no_dummies(im):
    """fall_C: two whole dummies stand at the right edge while he is about to go through one.  Sky, city and wall come from between the two men; the strip of floor under the dummies is the floor just below it, turned over."""
    o = im.copy(); x0, x1 = 930, 1050; w = 1536 - 1262; tile = im[440:684, x0:x1]; o[440:684, 1262:] = np.concatenate([tile, tile[:, ::-1], tile], 1)[:, :w]
    lum = im[690:740, 1150:1180].mean(); o[684:742, 1262:] = im[742:800, 1262:][::-1]
    m = np.zeros(im.shape[:2], np.float32); m[454:734, 1274:] = 1; m = cv2.GaussianBlur(m, (0, 0), 5); m[:, -20:] = m[:, -21:-20]; return im * (1 - m[..., None]) + o * m[..., None]
def no_cloth(im):
    """shou: the model put a man in blue cloth at the left edge, but 石脸 is bare-chested: the strip the camera sees is covered with night sky, city and wall from the right side of the same drawing."""
    x0, x1 = 230, 441; w = x1 - x0; im = im.copy(); st = np.roll(im[:, 1536 - w // 1:], -34, 0)[:, ::-1]; h = im.shape[0]
    sky = np.repeat(cv2.GaussianBlur(im[:, 445:530].mean(1, keepdims=True), (0, 0), 12), w, 1); k = np.clip((np.arange(h) - 300) / 50, 0, 1)[:, None, None]; body = np.clip((np.arange(h) - 560) / 40, 0, 1)[:, None, None]
    fl_ = np.concatenate([im[:, 445:540], im[:, 445:540][:, ::-1], im[:, 445:540]], 1)[:, -w:][:, ::-1]; f = (sky * (1 - k) + st * k) * (1 - body) + fl_ * body
    a = np.clip((x1 - np.arange(x0, x1)) / 8, 0, 1)[None, :, None]; im[:, x0:x1] = im[:, x0:x1] * (1 - a) + f * a; return im
def flip(im):
    """pull: Logan came out pulling with his right arm; his right ribs are the hurt ones.  Mirrored, he pulls with the left."""
    return im[:, ::-1]
PRE = {'hit2': no_dummies, 'shou': no_cloth, 'pull': flip}
if __name__ == '__main__':
    for k in sys.argv[1:] or sorted(set(TOP) | set(PRE)):
        im = np.array(Image.open(SRC.get(k, G + k + '.png')).convert('RGB')).astype(np.float32)
        if k in PRE: im = PRE[k](im)
        if k in TOP: im = widen(im, TOP[k], PADS.get(k, 142))
        Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(G + f'layers/key_{k}.png'); print(k, im.shape[1])
