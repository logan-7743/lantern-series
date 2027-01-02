# Ep09 scene 5 (地址, script rows 1-12) shared timeline, seconds.   (pipeline copied from ep06/scene7/scripts/times.py)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
S3 = E + 'scene5/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
# ------------------------------------------------------------------ one block per script row (rows 5 and 9 have no voice)
def at(lid, i, d=-0.08): return L[lid] + wi(lid, i) + d          # i = index of the word boundary (see the printout of times.py)
WIDE0 = 0.0                                     # 1: the shop on Tuesday morning
L['01'] = 0.45
STACK0 = at('01', 2, -0.14)                     #    四十七个合同: paper against tofu
CARD1 = at('01', 4, 0.02)
FORM0 = end('01') + 1.25                        # 2: she turns the form round
L['02'] = FORM0 + 0.75
FINGER0 = end('02') + 0.22
DROP2 = FINGER0 + 0.32
WARN0 = FINGER0 + 1.75                          # 3: 这就是合作了
L['03'] = WARN0 + 0.22
NOTICE0 = L['03'] + 1.18
WARN1 = at('03', 5, -0.06)
CARD3 = at('03', 7, -0.02)
SIGN0 = CARD3 + 2.55                            # 4: 他收腰带。我收朋友。
L['04'] = SIGN0 + 0.45
CUT0 = end('04') + 0.75                         #    she has heard herself
CHOPS = tuple(CUT0 + 0.12 + 0.17 * i for i in range(10))
STAMP0 = CUT0 + 2.15                            # 5: the stamp
STAMPHIT = STAMP0 + 0.02
LIVE0 = STAMPHIT + 2.65                         # 6: 家人们！
L['06'] = LIVE0 + 0.30
JIA0 = at('06', 5, -0.10)
SPARK6 = JIA0 + 0.14
COMM0 = end('06') + 0.40
CT = tuple(COMM0 + x for x in (0.15, 1.15, 2.05))
NINE0 = COMM0 + 3.25                            # 7: 九个客户付钱了！！
L['07'] = NINE0 + 0.30
COUNT = end('07') - 0.10                        #    the corner spins 95 -> 365
SPIN = 0.95
YEAR0 = COUNT + 2.15                            # 8: 一年？！
L['08'] = YEAR0 + 0.25
ALL0 = at('08', 1, -0.10)
PING0 = end('08') + 1.55                        # 9: the message, in his view
MT = (PING0 + 0.20, PING0 + 1.25)
CNT0 = PING0 + 4.00                             # 10: 十五……减六……
L['10'] = CNT0 + 0.40
CARD10 = end('10') - 0.30
TIME0 = CARD10 + 1.60                           # 11: 有钱，没时间。  (the card stays over the cut)
L['11'] = TIME0 + 0.35
CARD10_END = CARD10 + 2.55
MSG0 = end('11') + 0.45                         #     大公司合同可以加急：1天
MT11 = MSG0 + 0.25
WHICH0 = MSG0 + 3.25                            # 12: 哪个公司……很大？
L['12'] = WHICH0 + 0.35
TURN0 = end('12') + 0.45
BELT0 = TURN0 + 1.90
T_END = BELT0 + 2.50                            # hard cut from the belt

SHOTS = [('wide', WIDE0), ('stack', STACK0), ('form', FORM0), ('finger', FINGER0), ('warn', WARN0), ('notice', NOTICE0), ('warn2', WARN1), ('sign', SIGN0), ('cut', CUT0), ('stamp', STAMP0), ('live', LIVE0), ('jia', JIA0), ('comm', COMM0), ('nine', NINE0),
         ('year', YEAR0), ('all', ALL0), ('ping', PING0), ('count', CNT0), ('time', TIME0), ('msg', MSG0), ('which', WHICH0), ('turn', TURN0), ('belt', BELT0)]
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
