# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene4.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/s4tmp/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 4:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARDB + 0.6, 'cardNabei'), (CARDB_END - 0.05, 'cardNabei_last'), (DUCK0 + 0.001, 'duck_f0'), (DRAG0 + 0.001, 'drag_f0'), (BACK0 + 0.001, 'back_f0'),
       (SLAM0 + 0.001, 'slam_f0'), (SLAM0 + 1 / 24 + 0.001, 'slam_f1'), (SLAM0 + 2 / 24 + 0.001, 'slam_f2'), (SLAM0 + 3 / 24 + 0.001, 'slam_f3'), (SLAM0 + 0.35, 'slam_chips'),
       (LOCK0 + 0.001, 'lock_f0'), (CARDR + 0.6, 'cardLuojiao'), (CARDR_END - 0.05, 'cardLuojiao_last'), (CNT0 + 0.5, 'counter3'), (CNT1 + 0.12, 'counter_pop'),
       (CNT1 + 0.8, 'counter2'), (CNT_END - 0.1, 'counter_last'), (DOWN0 + 0.001, 'down_f0'), (DOWN0 + 2 / 24 + 0.001, 'down_f2'), (DOWN0 + 0.4, 'down_dust'),
       (WIDE0 + 1.5, 'zzz1'), (WIDE0 + 4.0, 'zzz2'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.25), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
