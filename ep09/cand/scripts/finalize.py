# Run once: paints out the stray third forearm in the knee tap, gives the kept drawings their letters, moves the rest to rejected/.  The record of what became what.
import os, sys, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND as C
KEEP = {'single_leg_r4': 'single_leg_A', 'single_leg_r3': 'single_leg_B', 'single_leg_r2': 'single_leg_C', 'inside_overhand_r6': 'inside_overhand_A', 'inside_overhand_r3': 'inside_overhand_B', 'inside_overhand_r1': 'inside_overhand_C',
        'knee_tap_fixed': 'knee_tap_A', 'knee_tap_r3': 'knee_tap_B', 'knee_tap_r5': 'knee_tap_C'}
def fix():
    a = cv2.imread(C + 'knee_tap_r6.png').astype(np.float32); O, k = np.array([560, 190]), 5
    P = lambda q: np.round((np.float32(q) / k + O) * 16).astype(np.int32)[None]
    def mask(q): m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, P(q), 255, cv2.LINE_AA, 4); return (m / 255.)[..., None]
    m = mask([(622, 172), (865, 142), (872, 128), (990, 138), (985, 172), (960, 186), (915, 212), (885, 232), (835, 252), (748, 292), (733, 268), (712, 268), (668, 238), (640, 200)])
    up = np.roll(a, 46, 0); near = cv2.GaussianBlur(a, (0, 0), 9); up = up + (a[255, 765] * 0 + np.median(a[205:214, 700:750], (0, 1)) - np.median(up[215:240, 700:750], (0, 1)))
    a = a * (1 - m) + up * m
    w = mask([(868, 246), (906, 231), (938, 312), (898, 330)]); l = a.mean(2, keepdims=True) / 165; a = a * (1 - w) + np.clip(np.float32([120, 52, 78]) * l, 0, 255) * w      # the purple wrap back on the near wrist
    cv2.imwrite(C + 'knee_tap_fixed.png', a.round().astype(np.uint8))
if __name__ == '__main__':
    fix()
    if '--test' in sys.argv: sys.exit()
    for f in sorted(os.listdir(C)):
        k = f[:-4]
        if f.endswith('.png'): os.rename(C + f, C + (KEEP[k] + '.png' if k in KEEP else 'rejected/' + f))
