# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene4.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e6s4/qc_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARD1 + 1.5, 'card1'), (CARD3 + 1.2, 'card3'), (L['05'] + 1.0, 'btn_b'), (L['05'] + 3.0, 'btn_c'), (L['06'] + 0.2, 'rattle'), (L['06'] + 1.1, 'look2'), (CARD6 + 0.9, 'card6'), (GRAB0 - 0.3, 'dome'),
       (GRAB0 + 0.3, 'grab_l'), (GRAB0 + 0.95, 'grab_r'), (TURN0 + 0.9, 'turned'), (CARD9 + 0.5, 'card9'), (L['09'] + wt('09', '猫', 1) + 0.3, 'spark9b'), (WRITE9 + 1.7, 'note9'), (CARD11 + 1.0, 'card11'),
       (L['11'] + wt('11', '抢', 1) + 0.3, 'spark11'), (HUD12C + 0.8, 'hud12'), (CARD14 + 0.4, 'card14'), (MSG0 + 1.5, 'msg'), (PAGE0 + 1.2, 'page'), (WRITE17 + 1.6, 'note17'), (DOORS0 + 0.15, 'opening'), (WEDGE0 + 1.3, 'wedge_c'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
