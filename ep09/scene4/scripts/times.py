# Ep09 scene 4 (停 / 疼, script rows 1-16) shared timeline, seconds.  140 BPM = the beat of the shared combination (ref/scripts/combo.py).  The drums start when the gloves touch (A1); every tap, dip and thud sits on their grid; they stop in row 13.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json, os, math
E = _R + '/ep09/'; E1 = _R + '/ep01/'
S3 = E + 'scene4/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json')); FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].startswith(word):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word, [w[2] for w in J[lid]['words']]))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SH = []
def fr_(t): return round(t * FPS) / FPS
def shot(n, t): t = fr_(t); SH.append((n, t)); return t
BPM = 140.0; BT = 60 / BPM; BAR = 4 * BT
def q(t, a, d=1): return a + math.ceil((t - a) / (BT / d) - 1e-6) * BT / d
PAIR = shot('pair', 0.0); L['01'] = 0.38                                # 1
TLT = shot('tl_talk', end('01') + 0.20); L['02'] = TLT + 0.32           # 2
CARD2 = L['02'] + wt('02', '刚好') - 0.03
GLOVES = shot('gloves', end('02') + 0.10); A1 = GLOVES                  # the touch is the first drum
def combo(tag, c):
    """his view of her move, then what it does to him.  The contact drawings start on the frame of the sound."""
    shot('k_jab' + tag, c - 5 / FPS); a = shot('lg_hit' + tag, c); shot('k_dip' + tag, c + BT - 3 / FPS); shot('k_over' + tag, c + 2 * BT - 5 / FPS); b = shot('lg_guard' + tag, c + 2 * BT); return a, a + BT, b
C1 = combo('1', A1 + 5 * BT)                                            # 3
POV = shot('pov', C1[2] + 2.25 * BT); C2 = tuple(q(POV + .55, A1) + k * BT for k in range(3))      # 4: the same three, seen by 丝雨 through the glasses
GRIN = shot("lg_grin", C2[2] + 2.5 * BT); L['05'] = GRIN + 0.34           # 5
C3 = combo('2', q(end('05') + 0.42, A1))                                # again, closer
C4 = q(C3[2] + 1.5 * BT, A1); KJ = shot('k_jab3', C4 - 5 / FPS)          # 6: the next jab ...
DUCK = shot('duck', C4)                                                 # ... finds nobody
GRAB = shot('single', C4 + 1.5 * BT)                                    # he has the leg
SIYU = shot('siyu', GRAB + 3.5 * BT); L['07'] = SIYU + 0.14; CARD7 = SIYU + 0.10      # 7
STUCK = shot('single_pain', end('07') + 0.72)                           # 8: nobody moves
HANDS = shot('hands', STUCK + 1.45); PULL1, PULL2 = HANDS + 0.55, HANDS + 1.55
TLD = shot('tl_down', HANDS + 2.55); L['09'] = TLD + 0.85                # 9
SQ = shot('squash', end('09') + 0.28); L['10'] = SQ + 0.16              # 10
TLD2 = shot('tl_down2', end('10') + 0.12); L['11'] = TLD2 + 0.34; CARD11 = L['11'] - 0.02      # 11
SQ2 = shot('squash2', end('11') + 0.22); L['12'] = SQ2 + 0.34           # 12
PULL = shot('pull', end('12') + 0.34)                                   # 13: the drums stop here
DOWN = shot('down', PULL + 0.80); THUMP = DOWN
SKY = shot('sky', DOWN + 2.05); L['14'] = SKY + 1.15                     # 14
STAND = shot('stand', end('14') + 0.95); L['15'] = STAND + 0.85         # 15
HUI = shot('sky2', end('15') + 0.85); L['16'] = HUI + 1.45              # 16
SIT = shot('sit', end('16') + 1.10)
T_END = fr_(SIT + 4.0)
NOCLK = ()
SHOTS = SH
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1] - 1e-6: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    for n, t in SHOTS: print(f'{n:11s} {t:6.2f} {shot_end(n) - t:5.2f}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS)); assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'order'
