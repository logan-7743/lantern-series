"""Mouth-flap timeline per replaced line, from the same rule render.py uses, against the line's loudness.  usage: qc_flaps.py <scene dir>
row 1: loudness per 1/24 s frame (space = silent .. @ = loud); row 2: O = open-mouth drawing on that frame, . = closed."""
import sys, os, json, wave, numpy as np
SCN = os.path.abspath(sys.argv[1]) + '/'; sys.path.insert(0, SCN + 'scripts')
from times import *  # noqa
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
def twos(t): return math.floor(t * 12 + 1e-6) / 12
import math
def flap(lid, t):
    v = J[lid]['visemes']; tl = twos(t) - L[lid]
    if tl < 0 or tl > speech_end(lid) + 0.05: return False
    cur = 0; b0 = 0.0
    for ts, vid in v:
        if ts <= tl:
            if vid not in (0, 21) and cur in (0, 21): b0 = ts
            cur = vid
        else: break
    n = int(round(twos(t) * FPS)) // 2 - math.ceil((L[lid] + b0) * FPS / 2 - 1e-6)
    if cur in (0, 21): return False
    if cur in OPEN_V: return n % 3 != 2
    return n % 2 == 0
for lid in json.load(open(SCN + 'scripts/v4_lines.json')):
    w = wave.open(AU + lid + '.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768
    k = 2000; r = np.array([np.sqrt(np.mean(x[i:i + k] ** 2)) for i in range(0, len(x), k)]); lv = 20 * np.log10(np.maximum(r, 1e-9) / r.max())
    f0 = int(round(L[lid] * FPS)); nf = len(r)
    fl = ''.join('O' if flap(lid, (f0 + i) / FPS) else '.' for i in range(-2, nf + 3))
    print(lid, J[lid]['text']); print('   ' + ''.join(' .:-=+*#%@'[int(np.clip((q + 40) / 40 * 9, 0, 9))] for q in lv)); print(' ' + fl)
    sp = lv > -30; op = np.array([flap(lid, (f0 + i) / FPS) for i in range(nf)])
    print(f'   open on {int((op & sp).sum())}/{int(sp.sum())} speech frames, {int((op & ~sp).sum())}/{int((~sp).sum())} silent frames')
