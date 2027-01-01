# Median pitch and pitch contour per word (tone check) of voice takes.   usage: f0.py DIR id ... [--f|--b]     DIR has lines.json and id.mp3; --f = women's range, --b = very low men
import sys, json, subprocess
import numpy as np
import os
args = [a for a in sys.argv[1:] if not a.startswith('--')]; AU = args[0].rstrip('/') + '/'
J = json.load(open(AU + 'lines.json'))
SR = 16000
FEM = '--f' in sys.argv; LO, HI = (120, 500) if FEM else (60, 190) if '--b' in sys.argv else (60, 350)
def f0track(x, hop=0.01, win=0.04):
    n = int(win * SR); h = int(hop * SR); out = []; ts = []
    pk = np.sqrt(np.mean(x ** 2)) + 1e-9
    for i in range(0, len(x) - n, h):
        fr = x[i:i + n] * np.hanning(n); e = np.sqrt(np.mean(fr ** 2))
        ts.append((i + n / 2) / SR)
        if e < pk * 0.05: out.append(0); continue
        ac = np.correlate(fr, fr, 'full')[n - 1:]; ac /= ac[0] + 1e-12
        a, b = int(SR / HI), int(SR / LO); k = a + int(np.argmax(ac[a:b]))
        if ac[k] < 0.35: out.append(0); continue
        # parabolic refine
        if 0 < k < len(ac) - 1:
            d = (ac[k - 1] - ac[k + 1]) / (2 * (ac[k - 1] - 2 * ac[k] + ac[k + 1]) + 1e-12); k = k + d
        out.append(SR / k)
    return np.array(ts), np.array(out)
for lid in args[1:]:
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', AU + lid + '.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    ts, f0 = f0track(x); v = f0[f0 > 0]
    print(lid, J[lid]['text'], '| dur', J[lid]['dur'], '| median', int(np.median(v)), 'Hz, 10-90%', *[int(q) for q in np.percentile(v, [10, 90])])
    for w0, wd, w in J[lid]['words']:
        print(f'  {w:6s} {w0:5.2f}-{w0 + wd:5.2f} ', ' '.join(f'{int(q):3d}' if q > 0 else '  .' for q in f0[(ts >= w0) & (ts <= w0 + wd)][::2]))
