# Pitch contour of a voice line, per word (tone check), numpy autocorrelation tracker (no praat needed).
# usage: pitch.py id [id...] [--f]   reads audio/<id>.mp3 + audio/lines.json word timings; --f = female range
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json, subprocess
import numpy as np
import os
AU = os.environ.get('TTS_OUT') or _R + '/ep09/scene1/audio/'
J = json.load(open(AU + 'lines.json'))
SR = 16000
FEM = "--f" in sys.argv; LO, HI = (120, 500) if FEM else (60, 350)
if "--b" in sys.argv: LO, HI = 60, 210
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
for lid in [a for a in sys.argv[1:] if not a.startswith('--')]:
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', AU + lid + '.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    ts, f0 = f0track(x)
    print(lid, J[lid]['text'], 'dur', J[lid]['dur'])
    for w0, wd, w in J[lid]['words']:
        m = (ts >= w0) & (ts <= w0 + wd); v = f0[m]
        print(f'  {w:6s} {w0:5.2f}-{w0 + wd:5.2f} ', ' '.join(f'{int(x):3d}' if x > 0 else '  .' for x in v[::2]))
