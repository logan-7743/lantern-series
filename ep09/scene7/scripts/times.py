# Ep09 scene 7 (真可爱, script rows 1-17) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'; E1 = _R + '/ep01/'
S3 = E + 'scene7/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json')); FPS = 24
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SHOTS = []
def shot(n, t): t = round(t * FPS) / FPS; SHOTS.append((n, t)); return t
B = 60 / 140                                                     # one beat of the combination (ref/scripts/combo.py)
def q(t): return round(t * FPS) / FPS
# ---- row 1: the combination once at full speed, hit number 38
JAB1 = shot('jab1', 0.0); T1 = q(0.125)                          # contact of the jab
DIP1 = shot('dip1', T1 + B - 0.13); D1 = T1 + B
OVER1 = shot('over1', T1 + 2 * B - 0.17); H1 = q(T1 + 2 * B)     # the thud
KNEE = shot('knee', H1 + 0.42)
# ---- row 2
STAND = shot('stand', KNEE + 1.85); L['02'] = STAND + 0.55; CARD2 = L['02'] + wi('02', 1) - 0.05
SHUT = shot('shut', CARD2 + 2.0); CARD2_END = CARD2 + 2.55
# ---- row 3: he shuts his eyes; the combination; then the three marks in the black
C2 = q(SHUT + 1.05)
MARKS = shot('marks', C2 + 2 * B + 0.62); C3 = q(MARKS + 0.45)
# ---- row 4
LIPS = shot('lips', C3 + 2 * B + 0.95); L['04'] = LIPS + 0.25
# ---- row 5: the same three marks turn into three characters
OPEN = shot('open', end('04') + 0.25); L['05'] = OPEN + 0.45
ROW = shot('row', L['05'] + wi('05', 5) - 0.17); WT = [L['05'] + wi('05', 5), L['05'] + wi('05', 6) + 0.10, L['05'] + wi('05', 7)]
OPEN2 = shot('open2', end('05') + 0.55); MUS = OPEN2             # drums in, on the cut
# ---- row 6, on the grid of the drums from here to row 10
def g(n): return q(MUS + n * B)
SIYU = shot('siyu', g(6)); L['06'] = SIYU + 0.28
POV = shot('pov', g(9))
T7 = g(16)                                                        # the combination again at HALF speed: same order, same proportions, two beats apart
JAB2 = shot('jab2', T7 - 0.21)
SLIP = shot('slip', T7); L['07'] = T7 + 0.14                      # 7
T8 = g(18); DIP2 = shot('dip2', T8 - 0.13); L['08'] = T8 + 0.15   # 8
T9 = g(20); OVER2 = shot('over2', T9 - 0.29)                      # 9
INSIDE = shot('inside', T9); L['09'] = T9 + 0.20
TOUCH = shot('touch', g(20) + 1.04); TAPT = TOUCH + 0.17          # 10: the insert
TRIP = shot('trip', TOUCH + 0.75)
FALL = shot('fall', TRIP + 0.75)
LAND = shot('land', FALL + 0.42)                                  # 11: and then nothing
WIT = shot('wit', LAND + 3.1)
SKY = shot('sky', WIT + 1.45); L['12'] = SKY + 0.75               # 12
BACK = shot('back', end('12') + 0.45); L['13'] = BACK + 0.15      # 13
WIN = shot('win', end('13') + 0.20)
BAI = shot('bai', WIN + 1.35); L['14'] = BAI + 0.45               # 14
POST = shot('post', L['14'] + wi('14', 5) - 0.06)
HAND = shot('hand', end('14') + 0.65); WR = [HAND + 0.35, HAND + 0.80, HAND + 1.25]      # 15
L['15'] = HAND + 2.05; WIPE = (L['15'] + 0.25, L['15'] + 0.72)
AGAIN = shot('again', end('15') + 0.75)                            # 16: both on their feet again
T16 = q(AGAIN + 1.25); JAB3 = shot('jab3', T16 - 0.17); L['16a'] = T16 + 0.13
T17 = q(T16 + 2 * B); DIP3 = shot('dip3', T17 - 0.13); L['16b'] = T17 + 0.15
TS = q(T16 + 4 * B); UP = shot('up', TS - 0.42); L['16c'] = TS - 0.40      # her word rises with her fist, and both stop dead
STOP = shot('stop', TS)                                            # where the thud should be: nothing
CROSS = shot('cross', TS + 1.0); CARD16 = CROSS + 0.12
SMILE = shot('smile', CROSS + 2.75); L['17'] = SMILE + 0.55; SM = end('17') + 0.22      # 17
T_END = round((SM + 1.9) * FPS) / FPS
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
    for n, t in SHOTS: print(f'{n:10s} {t:6.2f} {shot_end(n) - t:5.2f}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS)); assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:]))
