# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e4s4/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (4 if lid in ('08', '05', '10') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(REM + 0.9, 'reminder'), (RING0 + 1.5, 'ring'), (TIP0 + 0.3, 'tip'), (TIP1 + 0.2, 'tipped'), (COWT + 0.5, 'cow_turn'), (CARDS + 0.8, 'card_siyu'),
       (TICK0 + 1.2, 'ticket'), (FORE3_0 + 0.8, 'fore3'), (END0 + 0.8, 'ended'), (GLINT + 0.1, 'glint1'), (GLINT + 0.25, 'glint2'), (GLINT + 0.4, 'glint3'),
       (CARDX + 0.8, 'card_xiu'), (M1 + 0.9, 'st1'), (M2 + 0.9, 'st2'), (M3 + 0.9, 'st3'), (M4 + 0.9, 'st4'), (M4 + MD - 0.2, 'clock2'),
       (BOOT0 + 0.6, 'boot_icon'), (BOOT_TXT + 0.5, 'boot_txt'), (HELLO + 0.6, 'hello'), (TYPE19 + 0.5, 'type19a'), (TYPE19 + 1.4, 'type19b'), (CARDF + 1.0, 'card_fix'),
       (TAG21 + 0.8, 'chair_tag'), (STAT0 + 1.0, 'status1'), (TICK_Q + 0.3, 'status_q'), (TICK_V + 0.3, 'status_v'), (MIDN + 0.5, 'status_midn'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
