# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e2s3/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (5 if lid in ('05', '14', '15a', '22', '06', '07a') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(NOODLE + 0.12, 'noodle1'), (NOODLE + 0.3, 'noodle2'), (CARDR + 0.6, 'cardRex'), (RIP + 0.15, 'rip'), (CARD8 + 0.6, 'card8'), (HUD1 + 0.6, 'hud1'),
       (CARDM + 0.7, 'cardMai'), (HUD2 + 0.5, 'hud2'), (HUD3 + 0.6, 'hud3'), (CARDT + 0.6, 'cardMafan'), (CARDW + 0.7, 'cardWandan'), (MAT0 + 0.0, 'matflash0'), (MAT0 + 1 / 24 + 0.001, 'matflash1'), (MAT0 + 2 / 24 + 0.001, 'matflash2'), (MAT0 + 0.3, 'cardLastnight'), (PT2_0 - 1 / 24 + 0.001, 'matout'), (PT2_0 + 0.001, 'pt2flash0'), (PT2_0 + 2 / 24 + 0.001, 'pt2flash2'), (CARDW + 2.3, 'cardWandan_late'), (HUD2 + 2.4, 'hud2_late'), (T_END - 0.05, 'last'), (SCAN0 + 0.5, 'scan1'), (SCAN0 + 0.9, 'scan2')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
