# Small code corrections on the drawings.  gen/<k>.png (or gen/layers/key_kob.png from fix_kob.py) -> gen/layers/key_<k>.png
# 1) widen(): whole-body drawings are 3:2; a 16:9 frame would cut heads or feet.  142 px are added on each side: the dark wall is mirrored, the canvas is continued row by row.
# 2) rednose(): Logan's nose is red from scene 4 on; where the model left it pale it is tinted in code (nose measured on zoomed crops).
import sys, os, numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/gen/'
PAD = 142
def widen(im, top, soft=60):
    """top: a number, or {side: [(y0, y1), ...]} = the stretches of wall that may be mirrored (no body part near that edge).  Above this y the side strips are the mirrored wall; below it the edge column is continued, sharp at the seam and softer further out."""
    im = im.copy(); im[:, :4] = im[:, 4:5]; im[:, -4:] = im[:, -5:-4]            # the model leaves a dark line on the outermost pixels
    h, w = im.shape[:2]; out = np.zeros((h, w + 2 * PAD, 3), np.float32); out[:, PAD:PAD + w] = im; r = np.random.default_rng(3)
    d = np.arange(PAD) + 1.0
    for side in (0, 1):
        col = np.median(im[:, 1:9] if side == 0 else im[:, w - 9:w - 1], 1)[:, None]; mir = im[:, :PAD] if side == 0 else im[:, w - PAD:][:, ::-1]      # index 0 = at the seam
        b1, b2 = cv2.GaussianBlur(col, (0, 0), 1.2), cv2.GaussianBlur(col, (0, 0), 7); q = np.clip(d / 70, 0, 1)[None, :, None]; rep = b1 * (1 - q) + b2 * q + r.normal(0, 1.0, (h, PAD, 1))
        rg = [(-999, top)] if not isinstance(top, dict) else top[side]; keep = np.zeros(h)
        for a_, b_ in rg: keep = np.maximum(keep, np.clip((b_ - np.arange(h)) / soft, 0, 1) * np.clip((np.arange(h) - a_) / soft, 0, 1))
        k = 1 - keep[:, None, None]; s_ = mir * (1 - k) + rep * k
        if side == 0: out[:, :PAD] = s_[:, ::-1]
        else: out[:, PAD + w:] = s_
    return out
def rednose(im, x, y, rx, ry, a=.42, ang=0):
    m = np.zeros(im.shape[:2], np.float32); cv2.ellipse(m, (int(x), int(y)), (int(rx), int(ry)), ang, 0, 360, 1.0, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), max(rx, ry) * .28)
    lum = im.mean(2); m *= np.clip((lum - 70) / 50, 0, 1)                    # line art stays
    return im * (1 - m[..., None] * a) + np.stack([lum * 1.28, lum * .60, lum * .52], 2) * m[..., None] * a
SRC = {'kob': 'layers/key_kob_fix.png', 'standup': 'standup_v2.png', 'pov_arm': 'pov_arm3.png', 'wrist': 'wrist4.png', 'ly_under': 'ly_under2.png', 'logan_oh': 'logan_oh2.png', 'fold': 'fold3.png', 'freeze': 'freeze3.png'}
HOR = json_h = {'kob': 740, 'standup': 560, 'fall': 0, 'ankle': 0, 'freeze': 0, 'hips': 0, 'legback': 0, 'up': 0, 'pair': 0, 'hard': 0}
NOSE = {}; PRE = {}
CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys_cfg.py')
if os.path.exists(CFG): exec(open(CFG).read())
if __name__ == '__main__':
    ks = sys.argv[1:] or sorted(set(HOR) | set(NOSE) | set(SRC))
    for k in ks:
        p = G + SRC.get(k, k + '.png')
        if not os.path.exists(p): print('no', k); continue
        im = np.array(Image.open(p).convert('RGB')).astype(np.float32)
        if k in PRE: im = PRE[k](im)
        if k in NOSE: im = rednose(im, *NOSE[k])
        if HOR.get(k): im = widen(im, HOR[k])
        Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(G + f'layers/key_{k}.png'); print(k, im.shape[1])
