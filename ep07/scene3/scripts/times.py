# Ep07 scene 3 (打断, the bet: script rows 1-18) shared timeline, seconds.   (pipeline copied from ep06/scene7/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
# ------------------------------------------------------------------ one block per script row (no line 05, 11, 14: effects rows)
def at(lid, i, d=-0.08): return L[lid] + wi(lid, i) + d          # i = index of the word boundary (see the printout of times.py)
FAM0 = 0.0                                      # 1: to his camera, arms wide; the wall screen lights up behind him
WALLON = 0.30
L['01'] = 0.50
WALL0 = end('01') + 0.10                        #    the giant screen: 直播中 · 在线 210万, comments climbing
SI0 = WALL0 + 1.90                              # 2: like a banker
L['02'] = SI0 + 0.35
DEAL0 = at('02', 5)                             #    你试用我们的灯，一个月
LY0 = end('02') + 0.30                          # 3: 躺十秒，算输
L['03'] = LY0 + 0.25
CARD3 = at('03', 2, 0.0)                        #    CARD 算
ASST0 = at('03', 4, -0.10)                      #    输了，一万三千六: two dead ring lights
LY1 = at('03', 7, -0.14)                        #    今晚还
SI1 = end('03') + 0.40                          # 4: 打赏，一人一半
L['04'] = SI1 + 0.25
SHAKE0 = end('04') + 0.10
PALM0 = SHAKE0 + 1.60
CORNER0 = PALM0 + 1.45                          # 5: Logan alone at the corner of the ring; a ping
PING = CORNER0 + 0.80
PHONE0 = PING + 0.95                            #    his POV: 陆野's phone, face up: the message, to be read in full
BRK = PHONE0 + 0.25
TRANS0 = PHONE0 + 3.70                          #    then, helpfully, line by line
TR = (TRANS0 + 0.45, TRANS0 + 1.45, TRANS0 + 2.75)
THINK0 = TR[2] + 2.05                           # 6: ……Rex要他……打断什么？
L['06'] = THINK0 + 0.65
DECIDE0 = end('06') + 0.35                      #    he decides it is rude, but not very
HAND0 = DECIDE0 + 1.40                          # 7: 陆野。我看到了。
L['07'] = HAND0 + 0.50
KIND0 = at('07', 4, -0.14)                      #    没关系。你可以打断我。
PALE0 = end('07') + 0.15                        # 8: all the colour goes out of his face
DRAIN = (PALE0 + 0.45, PALE0 + 1.35)
L['08'] = PALE0 + 1.75
THUMB0 = end('08') + 0.75                       # 9: 打断！我不生气。朋友嘛。
L['09'] = THUMB0 + 0.30
ARM0 = end('09') + 0.20                         #    he looks at the arm the thumb is attached to
QUIET0 = ARM0 + 1.90                            # 10: 你真的很能扛
L['10'] = QUIET0 + 0.80
CARD10 = at('10', 5, 0.0)
SMILE0 = end('10') + 0.55                       #     Logan, still smiling
LGR0 = max(SMILE0 + 1.50, CARD10 + 2.75)        # 11: two drawings: black gloves; white gloves
LYB0 = LGR0 + 1.55
SAL0 = LYB0 + 1.75                              # 12: 我叫安守仁
L['12'] = SAL0 + 0.45
BAIC0 = at('12', 3, -0.14)                      #     我师父是，白师父
SAL1 = at('12', 7, -0.20)                       #     我来踢馆
KICK = at('12', 9, 0.0)
FIST0 = end('12') + 0.55                        # 13: 白师父。我爷爷看了您二十遍
L['13'] = FIST0 + 0.35
BOW0 = at('13', 8, -0.22)                       #     对不起
BROW0 = end('13') + 0.75                        #     nobody apologises before a friendly
OUT0 = BROW0 + 1.45                             # 14: the handover: held out without looking / taken / put on
TAKE0 = OUT0 + 1.45
ON0 = TAKE0 + 1.45
CHIME = ON0 + 0.55
POV0 = ON0 + 1.70                               #     HER view from here on
WEL = POV0 + 0.20
READ0 = POV0 + 2.85                             # 15: 上一位用户，听建议……
L['15'] = READ0 + 0.15
PREV0 = at('15', 6, -0.12)                      #     百分之十二？！
MONK0 = max(end('15') + 0.45, PREV0 + 2.75)     # 16: Monkey got ninety-six.
L['16'] = MONK0 + 0.50
BROW1 = end('16') + 0.40                        # 17: 他打。你？
L['17'] = BROW1 + 0.30
BARE0 = end('17') + 0.35                        # 18: 我站。
L['18'] = BARE0 + 0.70
BLUR0 = end('18') + 0.50                        #     his own eyes: forty white moons and one silver smear
BELL = BLUR0 + 2.30                             #     struck once, here; scene 4 opens on its ring-out
T_END = BELL + 0.85                             # hard cut on the first drum

SHOTS = [('fam', FAM0), ('wall', WALL0), ('si', SI0), ('deal', DEAL0), ('ly', LY0), ('asst', ASST0), ('ly1', LY1), ('si1', SI1), ('shake', SHAKE0), ('palm', PALM0), ('corner', CORNER0), ('phone', PHONE0), ('trans', TRANS0),
         ('think', THINK0), ('decide', DECIDE0), ('hand', HAND0), ('kind', KIND0), ('pale', PALE0), ('thumb', THUMB0), ('arm', ARM0), ('quiet', QUIET0), ('smile', SMILE0), ('lgr', LGR0), ('lyb', LYB0),
         ('sal', SAL0), ('baic', BAIC0), ('sal1', SAL1), ('fist', FIST0), ('bow', BOW0), ('brow', BROW0), ('out', OUT0), ('take', TAKE0), ('on', ON0), ('pov', POV0), ('read', READ0), ('prev', PREV0),
         ('monk', MONK0), ('brow1', BROW1), ('bare', BARE0), ('blur', BLUR0)]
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
