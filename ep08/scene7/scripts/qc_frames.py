# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene7.mp4 [prefix]
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = _TMP + '/e8s7/qc_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t - 0.005, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(1/24, 'f1'), (2/24, 'f2'), (HIT2 - 1/24, 'gap'), (HIT3 + .5, 'burst'), (DOOR + .6, 'p088a'), (DOOR + 1.9, 'p088b'), (BLACK + .1, 'black'), (CARD12 + .8, 'card12'), (CARD12_END - .1, 'card12_on_get'), (WH[0] + .08, 'whap1'), (WH[1] + .08, 'whap2'), (CARD17 + .8, 'card17')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
