# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e3s3/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 3:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CRACK1 + 0.001, 'imp1a'), (CRACK1 + 1 / 24 + 0.001, 'imp1b'), (CRACK1 + 0.3, 'palm1'), (CARD_LX + 0.7, 'cardLiuxue'), (CARD_EG + 0.7, 'cardErguang'), (HUD1 + 0.7, 'hud1'), (HUD1 + 1.6, 'ghost'),
       (CARD_ZY + 0.7, 'cardZuoYou'), (CRACK2A + 0.001, 'imp2a'), (CRACK2A + 0.3, 'palm2'), (CARD_DAN + 0.7, 'cardDan'), (DONG + 0.1, 'dong'), (DONG + 2.5, 'kickhold'), (CARD_TDG + 0.8, 'cardTDG'),
       (PUCK0 + 1.5, 'puck'), (CRUNCH - 0.3, 'pinch'), (CRUNCH + 0.001, 'crunchA'), (CRUNCH + 1 / 24 + 0.001, 'crunchB'), (DISC0 + 0.3, 'disc1'), (DISC0 + 1.0, 'disc2'), (GOLD_OUT - 0.5, 'hudDead'),
       (GOLD_OUT + 0.1, 'goldout'), (CARD_HL + 0.8, 'cardHuaile'), (CRACK2 - 0.2, 'heelLive'), (CRACK2 + 0.001, 'crackA'), (CRACK2 + 0.1, 'crackB'), (CRACK2 + 0.6, 'dead'), (T_END - 0.2, 'end')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
