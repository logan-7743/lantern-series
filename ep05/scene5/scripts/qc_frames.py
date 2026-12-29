# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene5.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e5fix/qc5_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (3 if lid in ('03', '06', '13', '14') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(APPL + 0.6, 'applause'), (FLAG0 + 0.6, 'flag_hands'), (PH0 + 1.2, 'phone_video'), (TAG3 + 0.6, 'tag3'), (CARD_HZ + 0.8, 'cardHezuo'), (CARD_PEI + 0.6, 'cardPei'),
       (SUM1 + 0.4, 'sum1'), (SUM2 + 0.8, 'sum2'), (CARD_DENG + 0.8, 'cardDeng'), (SIXH0 + 0.4, 'open_hand'), (CARD_MD + 0.9, 'cardMingdan'), (NOD0 + 0.25, 'nod_dn'), (KISS + 0.3, 'kiss'),
       (CARD_KK + 1.0, 'cardKick'), (L['12'] + 0.2, 'gan'), (CAPS0 + 0.5, 'caps_stop'), (CARD_GAN + 1.2, 'cardGan'), (SLAP + 0.01, 'slap_flash'), (SLAP + 0.2, 'slap'),
       (DIP0 + 0.6, 'dip'), (CARD_YD + 0.9, 'cardYaode'), (CALL0 + 1.2, 'call'), (HANG0 + 0.7, 'hangup'), (BA0 + 1.0, 'poster'), (OUTL + 0.3, 'outline'),
       (Q19 + 0.2, 'glitch'), (Q19 + 0.7, 'qqq'), (MSG0 + 1.2, 'row19_all'), (SB0 + 1.0, 'siyu_board'), (GLINT + 0.3, 'glint'),
       (ENDC0 + 1.5, 'end_half'), (TITLE0 - 0.6, 'end_full'), (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
