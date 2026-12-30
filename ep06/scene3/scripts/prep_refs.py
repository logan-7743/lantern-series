# Smaller, tighter copies of the approved sheets (ep06/ref) for this scene.  out: gen/refs/*.png
# The claw-like streaks on logan_ep06_noglasses.png are replaced on these copies by a flat soft print; logan_bare has no lump (rows 1-9), logan_lump keeps it (row 10 on).
import numpy as np, cv2
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/ref/'; O = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene3/gen/refs/'
def load(k): return Image.open(R + k + '.png').convert('RGB')
def save(im, k, w=None):
    if w: im = im.resize((w, int(w * im.size[1] / im.size[0])), Image.LANCZOS)
    im.save(O + k + '.png'); print(k, im.size)
def fx(im, a, b, c, d): W, H = im.size; return im.crop((int(a * W), int(b * H), int(c * W), int(d * H)))
a = np.array(load('logan_ep06_noglasses')); H_, W_ = a.shape[:2]
def print_mark(a, cx, cy, s):
    m = np.zeros((H_, W_), np.uint8); cv2.ellipse(m, (int(cx * W_), int(cy * H_)), (int(s * 1.0), int(s * 1.25)), 0, 0, 360, 255, -1); a = cv2.inpaint(a, m, 6, cv2.INPAINT_TELEA)
    k = np.zeros((H_, W_), np.float32); th = np.radians(-28)
    for i in range(4):
        ox, oy = cx * W_ + (i - 1.5) * 0.10 * s, cy * H_ + (i - 1.5) * 0.52 * s; ln = s * (0.62, 0.78, 0.74, 0.55)[i]
        d = np.array([np.cos(th), np.sin(th)]) * ln; cv2.line(k, (int(ox - d[0]), int(oy - d[1])), (int(ox + d[0]), int(oy + d[1])), 1.0, max(2, int(s * 0.36)), cv2.LINE_AA)
    k = (cv2.GaussianBlur(k, (0, 0), max(0.6, s * 0.05)) * 0.62)[..., None]
    return (a * (1 - k) + np.array([214, 78, 70]) * k).astype(np.uint8)
for p_ in ((0.843, 0.417, 40), (0.2045, 0.128, 8), (0.429, 0.146, 8)): a = print_mark(a, *p_)
save(fx(Image.fromarray(a), .3, 0, 1, 1), 'logan_lump', 700)
for (cx, cy, r) in ((0.782, 0.233, 0.024), (0.185, 0.082, 0.007), (0.403, 0.095, 0.007)):
    m = np.zeros((H_, W_), np.uint8); cv2.circle(m, (int(cx * W_), int(cy * H_)), int(r * W_), 255, -1); a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
save(fx(Image.fromarray(a), .3, 0, 1, 1), 'logan_bare', 700)
s = load('spies_ep05'); save(fx(s, .02, 0, .54, 1), 'spies', 560); save(fx(s, .29, 0, .54, .62), 'shou', 420); save(fx(s, .04, .1, .32, 1), 'pang', 420)
b = load('baishifu'); save(fx(b, 0, 0, .3, 1), 'bai', 340)                    # clothes, bun, stick, thermos only: he is drawn from behind
t = load('tielan'); save(fx(t, 0, 0, .62, 1), 'tielan', 640)
save(fx(load('laoliu'), 0, .15, 1, .9), 'laoliu', 900); save(fx(load('laoliu'), .24, .15, .8, .9), 'laoliu_s', 560)
save(fx(load('troop'), 0, .28, .8, .76), 'troop', 760); save(fx(load('lantern_glasses'), 0, 0, 1, .55), 'glasses', 640)
save(fx(load('luye'), 0, 0, 1, 1), 'luye', 800); p5 = load('props_ep05'); save(fx(p5, 0, 0, .25, 1), 'ring', 300); save(fx(p5, .2, .4, .52, 1), 'ring_broken', 420)
save(fx(load('props'), 0, .03, .4, .5), 'net', 420); save(fx(load('siyu_cage'), .39, 0, .72, 1), 'siyu', 380); save(load('set_steps'), 'steps', 800)
