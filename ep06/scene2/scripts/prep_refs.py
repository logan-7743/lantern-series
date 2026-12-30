# Smaller, tighter copies of the approved sheets (ep06/ref) for this scene: fewer input tokens per call, and nothing on them that must not be copied.
# The lump on logan_ep06_noglasses.png does not exist until scene 3 row 10, so it is painted out of THIS COPY.  out: gen/refs/*.png
import numpy as np, cv2
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/ref/'; O = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene2/gen/refs/'
def load(k): return Image.open(R + k + '.png').convert('RGB')
def save(im, k, w=None):
    if w: im = im.resize((w, int(w * im.size[1] / im.size[0])), Image.LANCZOS)
    im.save(O + k + '.png'); print(k, im.size, round(im.size[0] * im.size[1] / 1024))
def fx(im, a, b, c, d): W, H = im.size; return im.crop((int(a * W), int(b * H), int(c * W), int(d * H)))
save(fx(load('logan_ep05'), .06, 0, 1, 1), 'logan_glasses', 900)
a = np.array(load('logan_ep06_noglasses')); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); H_, W_ = a.shape[:2]
for (cx, cy, r) in ((0.782, 0.233, 0.024), (0.185, 0.082, 0.007), (0.403, 0.095, 0.007)):
    m = np.zeros((H_, W_), np.uint8); cv2.circle(m, (int(cx * W_), int(cy * H_)), int(r * W_), 255, -1); a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
# the sheet's four thin streaks read as claw scratches: replaced on this copy by a flat, soft-edged red print of four short fingers
def print_mark(a, cx, cy, s):
    m = np.zeros((H_, W_), np.uint8); cv2.ellipse(m, (int(cx * W_), int(cy * H_)), (int(s * 1.0), int(s * 1.25)), 0, 0, 360, 255, -1); a = cv2.inpaint(a, m, 6, cv2.INPAINT_TELEA)
    k = np.zeros((H_, W_), np.float32); th = np.radians(-28)
    for i in range(4):
        ox, oy = cx * W_ + (i - 1.5) * 0.10 * s, cy * H_ + (i - 1.5) * 0.52 * s; ln = s * (0.62, 0.78, 0.74, 0.55)[i]
        d = np.array([np.cos(th), np.sin(th)]) * ln; cv2.line(k, (int(ox - d[0]), int(oy - d[1])), (int(ox + d[0]), int(oy + d[1])), 1.0, max(2, int(s * 0.36)), cv2.LINE_AA)
    k = (cv2.GaussianBlur(k, (0, 0), max(0.6, s * 0.05)) * 0.62)[..., None]
    return (a * (1 - k) + np.array([214, 78, 70]) * k).astype(np.uint8)
for p_ in ((0.843, 0.417, 40), (0.2045, 0.128, 8), (0.429, 0.146, 8)): a = print_mark(a, *p_)
save(fx(Image.fromarray(a), .0, 0, 1, 1), 'logan_bare', 960)
save(fx(Image.fromarray(a), .4, 0, 1, 1), 'logan_bare_s', 640)
save(fx(load('lantern_glasses'), 0, 0, 1, .55), 'glasses', 900)
save(fx(load('siyu_cage'), .39, 0, .72, 1), 'siyu', 500)
save(fx(load('spies_ep05'), .02, 0, .54, 1), 'spies', 640)
save(fx(load('laoliu'), .0, .15, .5, .9), 'laoliu_s', 560); save(fx(load('laoliu'), 0, .15, 1, .9), 'laoliu', 960)
save(fx(load('troop'), 0, .28, 1, .76), 'troop', 1000)
mi = load('minors'); w = fx(mi, .28, 0, .55, 1).resize((400, int(400 * 1024 / (0.27 * 1536)))); f = fx(mi, .76, .28, 1, .9)
s = Image.new('RGB', (400 + 360, w.size[1]), (215, 215, 215)); s.paste(w, (0, 0)); s.paste(f.resize((360, int(360 * f.size[1] / f.size[0]))), (400, 100)); save(s, 'warden', 700)
save(load('set_bridge'), 'bridge', 800); save(load('set_bridge'), 'bridge_s', 640)
p = load('props'); save(fx(p, .66, .06, 1, .48), 'corn', 400); save(fx(p, 0, .03, .4, .5), 'net', 420); save(fx(p, .68, .5, 1, 1), 'sling', 360)
