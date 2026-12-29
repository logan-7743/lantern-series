"""Pitch contour of a stretch of a line (tone check).  usage: pitch_v4.py file t0 t1 [file t0 t1 ...]   prints voiced f0 every 10 ms and start->end in semitones."""
import sys, numpy as np
sys.path.insert(0, '/Users/loganbishop/Documents/Personal/lantern-series/voice-lab-logan/tools')
from measure import load, pitch
def contour(f, t0, t1):
    x = load(f); f0, rms = pitch(x); a, b = int(t0 * 100), int(t1 * 100); seg = f0[a:b]; v = seg[seg > 0]
    if len(v) < 4: return dict(n=len(v))
    med = np.median(v); v = v[np.abs(12 * np.log2(v / med)) < 9]; k = max(2, len(v) // 4)
    s, e = np.median(v[:k]), np.median(v[-k:])
    return dict(n=len(v), start=int(s), end=int(e), st=round(float(12 * np.log2(e / s)), 1), min=int(v.min()), max=int(v.max()), hz=[int(q) for q in seg[::2]])
if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 3): print(a[i].split('/')[-1], a[i + 1], a[i + 2], contour(a[i], float(a[i + 1]), float(a[i + 2])))
