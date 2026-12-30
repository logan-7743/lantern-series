# Ep06 scene 8 (星期天, the closing tag: script rows 1-10) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene8/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
WIDE0 = 0.0                                   # 1: the carriage; the old man asleep in the aisle.  CARD 星期天 · 夜里 / 成都 → 新海 · 23:54
CARD1 = 0.45
TROL0 = CARD1 + 2.75                          #    the attendant's trolley has stopped against his shins
STAN0 = TROL0 + 2.0                           #    she has steered round him; the big picture.  CARD 马步
CARD_MB = STAN0 + 0.45
SIYU0 = CARD_MB + 2.6                         # 2: 打赏一千零三十五。
L['02'] = SIYU0 + 0.35
INS0 = L['02'] + wt('02', '三张') - 0.12      #    三张无座，一千零三十五。  her phone (code).  CARD 打赏
SPEND = L['02'] + wt('02', '一千零三十五', 1) - 0.05
CARD_DS = INS0 + 0.3
POV0 = INS0 + 3.1                             #    his POV: 吃饭的人 2 -> 3, 钱够 3天 -> 2天
EAT1 = POV0 + 0.35; EAT2 = POV0 + 0.95; TICK = POV0 + 1.65
SPY0 = POV0 + 3.0                             # 3: 老板，眼镜没拿到。他有师父了。
L['03'] = SPY0 + 0.45
CALL0 = end('03') + 0.25                      # 4: That fossil's still alive?
L['04'] = CALL0 + 0.3
WRITE0 = L['04'] + wt('04', 'Call') - 0.15    #    Call Lu Ye. Next week is not sparring.
CALL2 = L['04'] + wi('04', 10) - 0.12        #    I want something broken on camera.
HANG0 = end('04') + 0.15                      #    通话结束
GYM0 = HANG0 + 1.0                            # 5: the dark gym
BUZZ = GYM0 + 0.7
GYMC0 = GYM0 + 2.3                            #    his face
MSGL0 = GYMC0 + 1.1                           #    Rex's message
MSGL2 = MSGL0 + 2.05                          #    合同第9条
GYMD0 = MSGL0 + 3.9                           #    he has not moved; the screen times out
DIM = GYMD0 + 1.15
FARE0 = GYMD0 + 2.3                           # 6: his POV: the fare, 00:04:12
BAN6 = FARE0 + 0.8; TAG6 = FARE0 + 2.3
SLEEP0 = TAG6 + 2.0                           # 7: one eye open
OLD0 = SLEEP0 + 1.4                           #    the old man, snoring
REFL0 = OLD0 + 1.4                            #    his own face in the window
THUMB0 = REFL0 + 1.5                          #    his thumb over 预订
OFF0 = THUMB0 + 1.5                           # 8: the thumb moves off
FACE0 = OFF0 + 0.95                           #    Not tonight, Mom.
L['08'] = FACE0 + 0.45
TYPE0 = L['08'] + wt('08', 'I') - 0.12        #    I found a coach. He sleeps standing up.  typed as he says it
SEND = end('08') + 0.15
PAGE0 = SEND + 0.75                           #    00:00:03 ... 00:00:00, $900 -> $1,480
ZERO = PAGE0 + 3.0
FLIP = ZERO + 0.55
TAG8 = FLIP + 0.75
MSG9 = TAG8 + 2.0                             # 9: OK honey. ...
REPLY = MSG9 + 0.4
AWAY0 = REPLY + 3.0                           # 10: 明天早上，  he puts the phone away
L['10'] = AWAY0 + 0.85
SMILE0 = L['10'] + wt('10', '拍') - 0.10      #     拍师父起床。  eyes shut, a very small smile
BLACK0 = end('10') + 1.15
ENDC0 = BLACK0 + 0.6                          # end card, two pages of gold words
NW1, NW2 = 32, 28
ENDC2 = ENDC0 + 0.2 + NW1 * 0.05 + 1.6
TITLE0 = ENDC2 + 0.1 + NW2 * 0.05 + 1.6       # 未完待续…… 第7集：《踢馆》
T_END = TITLE0 + 3.2
def left(t):
    """the seconds left on the fare, as each shot shows them (story time jumps between shots)."""
    if t < SLEEP0: return 252 - int(t - FARE0)
    if t < PAGE0: return 47 - int(t - THUMB0)
    return max(0, 3 - int(t - PAGE0 + 1e-6))
SHOTS = [('wide', WIDE0), ('trolley', TROL0), ('stance', STAN0), ('siyu', SIYU0), ('ins', INS0), ('pov', POV0), ('spies', SPY0), ('call', CALL0), ('write', WRITE0), ('call2', CALL2), ('hang', HANG0),
         ('gym', GYM0), ('gymc', GYMC0), ('msgl', MSGL0), ('gymd', GYMD0), ('fare', FARE0), ('sleep', SLEEP0), ('old', OLD0), ('refl', REFL0), ('thumb', THUMB0), ('off', OFF0), ('face', FACE0),
         ('type', TYPE0), ('page', PAGE0), ('msg9', MSG9), ('away', AWAY0), ('smile', SMILE0), ('black', BLACK0), ('endc', ENDC0), ('endc2', ENDC2), ('title', TITLE0)]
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
