# Final QC: extract frames from the captioned mp4 (in/mid/out of every shot + mouth-open frames per spoken line + card frames) and build contact sheets under qc/.
# usage: qc_frames.py scene2.mp4
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; Q = S2 + 'qc/fin/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(STAMP1 + 0.5, 'stamp1'), (STAMP5 + 0.5, 'stamp5'), (STAMP10 + 0.5, 'stamp10'), (CARD10 + 0.6, 'card10'), (CARDW + 0.6, 'cardW'), (STRIKE + 0.3, 'strike'),
       (SIXTY + 0.6, 'sixty'), (CARDG + 0.6, 'cardG'), (RECT_A + 0.7, 'rectA'), (RECT_B + 0.1, 'rectB'), (CARDX + 0.6, 'cardX'), (CARDH + 0.6, 'cardH'),
       (SPLASH + 0.12, 'splash'), (COUNT0 + 0.2, 'count2'), (COUNT0 + 0.7, 'count3'), (CARDY + 0.6, 'cardY'), (T_END - 0.05, 'last'),
       (HUSH0 + 0.3, 'hush_a'), (HUSH0 + 1.6, 'hush_dots'), (CARDF + 0.5, 'cardF'), (FROZE0 + 1.5, 'cardF_froze'), (CARDWC + 0.5, 'cardWC'), (CARDWC + 2.6, 'cardWC_grab'),
       (LIVE0 + 0.3, 'live_a'), (HEARTS - 0.1, 'live_b'), (HEARTS + 0.5, 'live_flood')]
ts = [(min(t, T_END - 0.2), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S2 + 'scripts/sheet.py', S2 + 'qc/fin', '3', '3'] + fs, check=True)
print(len(fs), 'frames')
