# Final QC: extract frames from the captioned mp4 (mid-shot + a mouth-open frame per spoken line + card frames) and build contact sheets under qc/.
# usage: qc_frames.py scene1.mp4
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; Q = S1 + 'qc/fin/'; os.makedirs(Q, exist_ok=True)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARDX + 0.5, 'cardX'), (CARDX + 2.0, 'cardX2'), (CARDB + 0.5, 'cardB'), (KIDBYE0 + 0.4, 'kidbye'), (CARDT + 0.5, 'cardT'), (TMD16 + 0.3, 'tmd16'), (CARDZ + 3.6, 'cardZgone'),
       (CARDQ + 0.5, 'cardQ'), (CARDP + 0.6, 'cardP'), (CARDZ + 0.5, 'cardZ'), (LP0 + 0.12, 'wipe'), (SPLIT0 + 0.14, 'slide'), (CARDY + 0.5, 'cardY'), (DING + 0.6, 'paid'), (HUD0 + 0.6, 'hud')]
ts = [(min(t, T_END - 0.13), nm) for t, nm in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S1 + 'scripts/sheet.py', S1 + 'qc/fin', '3', '3'] + fs, check=True)
print(len(fs), 'frames')
