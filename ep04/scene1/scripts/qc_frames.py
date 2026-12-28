# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e4s1/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (4 if lid in ('08', '09', '03', '13') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARDF + 0.6, 'cardDay'), (PULL + 0.25, 'pull'), (SPARK + 0.1, 'spark'), (FORM0 + 1.5, 'form'), (TAP + 0.08, 'tap'), (CARDY + 0.6, 'cardYB'), (DEFL0 + 0.6, 'sweat'),
       (PUNCH + 0.1, 'punch'), (PUNCH + 0.6, 'punch2'), (CARDD + 0.9, 'cardDZ'), (JAB + 0.02, 'jab0'), (JAB + 0.09, 'jab1'), (JAB + 0.2, 'jab2'), (JAB + 0.6, 'jab3'),
       (THUMB0 + 0.1, 'thumb_mv'), (COUNT + 0.3, 'count'), (TICK + 0.2, 'tick'), (BUZZ + 0.2, 'buzz'), (CMT[1] + 0.1, 'cmt1'), (CMT[3] + 0.3, 'cmt3'), (DRAFT + 0.6, 'draft'),
       (FLIP + 0.2, 'flip'), (CARDG + 0.8, 'cardGX'), (BEEP + 0.2, 'beep'), (PAID + 0.4, 'paid'), (PAID + 2.0, 'banner'), (POCKET + 0.2, 'pocket1'), (POCKET + 0.45, 'pocket2'),
       (POCKET + 0.9, 'pocket3'), (CARDS + 0.7, 'cardSB'), (TITLE0 + 0.02, 'title0'), (TITLE0 + 0.06, 'title1'), (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
