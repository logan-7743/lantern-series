# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e3s2/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (4 if lid in ('03', '06', '10', '15', '16') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(BLOOM + 0.2, 'bloom1'), (BLOOM + 0.8, 'bloom2'), (SWEEP + 0.3, 'sweep1'), (SWEEP + 0.7, 'sweep2'), (HUD4 + 0.8, 'hud4'), (CARDK + 0.6, 'cardKan'), (CARDK + 2.4, 'cardKan_late'),
       (TAPREC + 0.1, 'tap'), (HUDP + 0.6, 'hudTrip'), (DOWN0, 'down_f0'), (DOWN0 + 1 / 24 + 0.001, 'down_f1'), (DOWN0 + 2 / 24 + 0.001, 'down_f2'), (SCALE0 + 0.4, 'scale1'), (SETTLE + 0.2, 'scale_settle'),
       (SETTLE + 1.2, 'scale_hold'), (CARDG + 0.5, 'cardGun'), (CARDF + 0.6, 'cardFei'), (CARDF + 2.3, 'cardFei_late'), (HUDN + 0.6, 'hudNext'), (HUDN + 2.3, 'hudNext_late'), (CARDS + 0.5, 'cardMian'),
       (CARDS + 2.4, 'cardMian_late'), (SWING0 + 0.05, 'swing0'), (SWING0 + 0.3, 'swing1'), (HIT0 + 0.001, 'hit0'), (HIT0 + 2 / 24 + 0.001, 'hit2'), (HIT0 + 4 / 24 + 0.001, 'hit4'), (KNEE0 + 0.001, 'knee0'),
       (GHOST2_0 + 0.6, 'ghost2'), (DL0 + 0.001, 'dl0'), (FARM0 + 0.05, 'farm'), (SLAM0 + 0.001, 'slam0'), (SLAM0 + 3 / 24, 'slam3'), (ALARM0 + 0.1, 'haz_on'), (ALARM0 + BLINK + 0.1, 'haz_off'),
       (HOOD0 + 2.4, 'puck_glint'), (STAND0 + 0.25, 'stand_haz_a'), (STAND0 + 0.25 + BLINK, 'stand_haz_b'), (SHADOW0 + 1.0, 'shadow1'), (SHADOW0 + 1.9, 'shadow2'), (CLAP + 0.1, 'clap1'), (CLAP + 0.6, 'clap2'),
       (CLAP + 1.5, 'clap3'), (HUDS + 0.8, 'hudSlap'), (HUDS + 2.5, 'hudSlap_late'), (CARDL + 0.6, 'cardLun'), (CARDL + 2.4, 'cardLun_late'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S2 + 'scripts/sheet.py', S2 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
