# Ep08 scene 2 (红了: script rows 1-18) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
E1 = _R + '/ep01/'
S3 = E + 'scene2/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]          # start of the i-th word boundary
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
# ------------------------------------------------------------------ one block per script row
def at(lid, word, nth=0, d=-0.08): return L[lid] + wt(lid, word, nth) + d
L['01'] = 0.30                                  # 1: 雷总 on the phone, on the door
SI2 = end('01') + 0.38                          # 2
L['02'] = SI2 + 0.25
LEI3 = end('02') + 0.32                         # 3
L['03'] = LEI3 + 0.25
LEI3B = at('03', '十', 0, -0.10)                 #    back to the phone on the door
SI4 = end('03') + 0.25                          # 4
L['04'] = SI4 + 0.30
LEI5 = end('04') + 0.32                         # 5: his eyes go first, then the answer.  CARD 后天
L['05'] = LEI5 + 0.80
CARD5 = L['05'] + 0.02
LIST6 = max(end('05') + 0.5, CARD5 + 2.6)       # 6: twelve stamps, faster and faster
_g = [0.36, 0.33, 0.30, 0.27, 0.24, 0.21, 0.19, 0.17, 0.16, 0.15, 0.15]
STAMP = [LIST6 + 0.55]
for _x in _g: STAMP.append(STAMP[-1] + _x)
JOY7 = STAMP[-1] + 1.45                         # 7
L['07'] = JOY7 + 0.22
SUN8 = end('07') + 0.40                         # 8: the side of the thermos.  CARD 红
L['08'] = SUN8 + 0.45
CARD8 = at('08', '红', 0, 0.0)
DOOR9 = max(end('08') + 0.28, CARD8 + 2.6)      # 9
L['09'] = DOOR9 + 0.75
OFFER9 = at('09', '哥', 0, 0.42)                #    bows, with the tube.  CARD 代言
CARD9 = at('09', '代言', 0, 0.0)
TUBE10 = max(end('09') + 0.4, CARD9 + 2.6)      # 10: he reads it
L['10a'] = TUBE10 + 0.45
READ10 = [L['10a'] + wi('10a', i) for i in range(3)]
SUN10 = end('10a') + 0.30                       #     阳 is the sun!
L['10b'] = SUN10 + 0.25
WOW10 = at('10b', '防', 0, 0.0)
TELL11 = end('10b') + 0.42                      # 11: mouth open to tell him
PAPER11 = TELL11 + 0.95                         #     ¥200,000
SHUT11 = PAPER11 + 2.65                         #     she closes it
CLOSE11 = SHUT11 + 0.55
CREAM12 = SHUT11 + 1.75                         # 12
L['12'] = CREAM12 + 0.35
WRITE13 = end('12') + 0.35                      # 13
L['13'] = WRITE13 + 0.35
TWO14 = end('13') + 0.70                        # 14
L['14'] = TWO14 + 0.22
ALARM14 = at('14', '要', 1, -0.10)
FOOT14 = end('14') + 0.22                       #     the first backward step of his life
SLIDE14 = FOOT14 + 0.10
WARM15 = FOOT14 + 1.35                          # 15
L['15'] = WARM15 + 0.75
WHIS16 = end('15') + 0.85                       # 16
L['16'] = WHIS16 + 0.30
WARM16 = at('16', '是', 0, -0.20)                #    his face, still innocent
HORROR16 = at('16', '硬', 0, -0.10)
CARD16 = HORROR16 + 0.12
BUCKET17 = max(end('16') + 0.7, CARD16 + 2.7)   # 17
LEAVE17 = BUCKET17 + 1.75
EDGE18 = LEAVE17 + 2.35                         # 18
BUZZ18 = EDGE18 + 0.85
MSG18 = EDGE18 + 2.10
READ18 = MSG18 + 2.95
MSG18B = READ18 + 1.65
DOWN18 = MSG18B + 1.70
T_END = DOWN18 + 1.75                           # hard cut

SHOTS = [('phone', 0.0), ('si2', SI2), ('lei3', LEI3), ('lei3b', LEI3B), ('si4', SI4), ('lei5', LEI5), ('list', LIST6), ('joy', JOY7), ('sun8', SUN8), ('door9', DOOR9), ('offer', OFFER9), ('tube', TUBE10), ('sun10', SUN10), ('tell', TELL11), ('paper', PAPER11), ('shut', SHUT11),
         ('cream', CREAM12), ('write', WRITE13), ('two', TWO14), ('alarm', ALARM14), ('foot', FOOT14), ('warm', WARM15), ('whis', WHIS16), ('warm16', WARM16), ('horror', HORROR16), ('bucket', BUCKET17), ('leave', LEAVE17), ('edge', EDGE18), ('msg', MSG18), ('read', READ18), ('msg2', MSG18B), ('down', DOWN18)]
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1]: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [w[2] for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
