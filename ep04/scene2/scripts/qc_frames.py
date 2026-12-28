# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e4s2/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(X60 + 0.3, 'nap60'), (W19 + 0.5, 'nap19'), (WYY + 0.4, 'nap18'), (CNT0 + 0.5, 'cnt18'), (STM[0] + 0.3, 'stm1'), (STM[1] + 0.3, 'stm2'), (STM[2] + 0.4, 'stm3'),
       (PHOTO + 0.9, 'photo'), (CARDGF + 0.7, 'cardGF'), (SLIDE0 + 0.2, 'slide_a'), (SLIDE0 + 0.4, 'slide_b'), (SLIDE1 + 0.3, 'slide_c'), (STAMP4 + 0.4, 'stamp4'),
       (CARDMRY + 0.8, 'cardMRY'), (RB0 + 0.1, 'roll_fx1'), (RB0 + 0.3, 'roll_fx2'), (RB0 + 0.7, 'roll_spark'), (CARDGUN + 0.8, 'cardGun'), (STAMP7 + 0.4, 'stamp7'),
       (VAN0 + 0.5, 'cnt16'), (TICK10 + 0.3, 'tick10'), (CARDZH + 0.8, 'cardZH'), (MKW + 0.9, 'note'), (HCAP + 1.0, 'hcap'), (CARDRE + 0.8, 'cardRE'), (PO_TXT + 1.0, 'poster'),
       (CNT2 + 0.3, 'listen1'), (CNT2 + 1.0, 'listen2'), (STAMP10 + 0.2, 'stamp10a'), (STAMP10 + 0.6, 'stamp10b'), (CARDTEN + 1.0, 'ten'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
