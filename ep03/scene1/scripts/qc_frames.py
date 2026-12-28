# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e3s1/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (4 if lid in ('06', '11') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARDF + 0.6, 'cardFri'), (LIGHTS + 0.02, 'lights0'), (LIGHTS + 0.2, 'lights1'), (GLASS_DN + 0.3, 'glassdn1'), (GLASS_DN + 0.6, 'glassdn2'), (CHQ0 + 1.2, 'cheque'),
       (SPARK + 0.2, 'sparkle'), (THUMP + 0.1, 'thump'), (GLASS_UP + 0.3, 'glassup1'), (GLASS_UP + 0.65, 'glassup2'), (GLASS_UP + 1.2, 'glassup3'), (FOUR0 + 0.04, 'four0'),
       (CARDD + 0.7, 'cardDashan'), (CARDD + 2.5, 'cardDashan_late'), (CARDC + 0.7, 'cardCheng'), (CARDC + 2.4, 'cardCheng_late'), (CLACK + 0.08, 'clack'),
       (GL0 + 1.0, 'glpan'), (GL_HOLD + 1.0, 'glhold'), (NOD + 0.2, 'nod'), (TITLE0 + 0.001, 'title0'), (TITLE0 + 1 / 24 + 0.001, 'title1'), (TITLE0 + 0.12, 'title2'),
       (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
