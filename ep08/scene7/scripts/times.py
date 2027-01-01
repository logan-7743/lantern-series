# Ep08 scene 7 (假戏真做, script rows 1-17) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'; E1 = _R + '/ep01/'
S3 = E + 'scene7/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json')); FPS = 24
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SHOTS = []
def shot(n, t): t = round(t * FPS) / FPS; SHOTS.append((n, t)); return t
HIT1 = shot('hit1', 0.0)                                          # 1: contact on frame 0
HIT2 = shot('hit2', 0.80)                                         # 2
HIT3 = shot('hit3', 1.72)                                         # 3
AIR = shot('air', HIT3 + 1.60)                                    # 4: real silence from here ...
COVER = shot('cover', AIR + 1.95)
LIMP = shot('limp', COVER + 1.75)
LIVE = shot('live', LIMP + 1.65)
DAMA = shot('dama', LIVE + 2.25); L['05'] = DAMA + 0.08           # 5
LOOK = shot('look', end('05') + 0.55)                             # 6
HORROR = shot('horror', LOOK + 1.90)
SHOU = shot('shou', HORROR + 2.05); L['07'] = SHOU + 0.95         # 7
HORR2 = shot('horror2', L['07'] + wi('07', 5) - 0.16)             #    "my mum's favourite" over the face that hears it
DOOR = shot('door', end('07') + 0.50)                             # 8
OFF = shot('off', DOOR + 2.55); BLACK = OFF + 0.62                # 9: the stream goes off
KNEE = shot('knee', OFF + 1.35); L['09'] = KNEE + 0.45
CRAWL = shot('crawl', end('09') + 0.35)                           # ... to here
EYE = shot('eye', CRAWL + 1.55); L['10'] = EYE + 0.95             # 10
SCREAM = shot('scream', end('10') + 0.60)                         # 11
LEIUP = shot('leiup', SCREAM + 1.55)
LEIOUT = shot('leiout', LEIUP + 1.25)
TWO = shot('two', LEIOUT + 1.45); L['12'] = TWO + 0.50            # 12
CARD12 = L['12'] + wi('12', 2) - 0.06
GET = shot('get', CARD12 + 2.0); L['13'] = GET + 0.75             # 13
CARD12_END = GET + 0.62
SWING = shot('swing', end('13') + 0.55); L['14'] = SWING + 0.22   # 14
WHAP = shot('whap', end('14') + 0.18); WH = [WHAP + 1 / FPS, WHAP + 0.72]
SIT = shot('sit', WHAP + 1.45); L['15'] = SIT + 0.65              # 15
COMM = shot('comm', L['15'] + wi('15', 7) - 0.10)
QUIET = shot('quiet', end('15') + 0.95); L['16'] = QUIET + 0.75   # 16
HANDS = shot('hands', end('16') + 1.15); L['17'] = HANDS + 0.60   # 17
CARD17 = L['17'] - 0.06
PULL = shot('pull', max(end('17') + 0.45, CARD17 + 2.55))
T_END = round((PULL + 2.0) * FPS) / FPS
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
