# Ep08 scene 9 (十天, the closing tag: script rows 1-17) shared timeline, seconds.   (pipeline copied from ep07/scene8/scripts/times.py)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
E1 = _R + '/ep01/'
S3 = E + 'scene9/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
W_ = lambda k, w, n=0: L[k] + wt(k, w, n)
BAI0 = 0.0                                    # 1: reading his own obituary at arm's length.  CARD 走好
L['01'] = 0.40
CARD1 = W_('01', '一路') + 0.10
OBIT0 = W_('01', '照片') - 0.12               #    the photo
GO0 = OBIT0 + 3.0                             # 2: 我下去买油条。
L['02'] = GO0 + 0.55
WAVE0 = end('02') + 0.50                      # 3: 师父！走好！
L['03'] = WAVE0 + 0.45
SHUT = end('03') + 0.35                       #    丝雨 shuts her eyes
STREET0 = SHUT + 1.35                         # 4: the street door
CANDLE0 = STREET0 + 3.9                       #    十块一根。
SELL = CANDLE0 + 0.45
POST0 = CANDLE0 + 3.3                         # 5: 我发了："他活着。"
L['05'] = POST0 + 0.35
VID0 = end('05') + 0.25                       #    her video
CMT = VID0 + 1.0                              #    AI做的吧。
POST2 = VID0 + 4.0                            # 6: 四十七个客户。
L['06'] = POST2 + 0.30
DOOR0 = W_('06', '这次') - 0.12               #    这次，先付钱。  the marker on the door
NOTE0 = DOOR0 + 3.4                           # 7: 瘦哥's note
PLOOK0 = NOTE0 + 3.8                          # 8: 你看。
L['08'] = PLOOK0 + 0.55
SKY0 = W_('08', '那') - 0.10                  #    那是我的飞机。  the airliner crosses
PAIR0 = SKY0 + 4.0                            # 9: 头等舱，空着。
L['09'] = PAIR0 + 1.15
HAPPY0 = end('09') + 1.55                     # 10
L['10'] = HAPPY0 + 0.45
MSG0 = end('10') + 0.65                       # 11: the message
BUB = (MSG0 + 0.12, MSG0 + 0.85, MSG0 + 2.05)
READ0 = MSG0 + 3.6                            #     his face
MSG2 = READ0 + 1.45                           #     还有10天
BUB4 = MSG2 + 0.25
FLIP = MSG2 + 1.00                            #     38 -> 10
SI0 = MSG2 + 3.9                              # 12: 换锁……
L['12'] = SI0 + 0.45
LEI0 = W_('12', '他') - 0.15                  #     他换的不是锁。  the contract
RING0 = max(end('12') + 0.55, LEI0 + 2.9)     # 13: the boss
CALL0 = RING0 + 1.25
L['13'] = CALL0 + 0.25
LIS0 = W_('13', 'I') - 0.12                   #     I can't lock you out of it.
HUT0 = W_('13', 'But') - 0.12                 #     But nobody can mail you there either.
CALL2 = W_('13', "Here's") - 0.12             #     Here's what I'm gonna do for you, kid.
EMPTY0 = W_('13', 'Nothing') - 0.20           #     Nothing.  the sky where the plane was
HANG = end('13') + 0.25
TL0 = HANG + 0.95                             # 14: 铁兰
BT = (TL0 + 0.30, TL0 + 0.95, TL0 + 1.95)
ASK0 = TL0 + 4.0                              # 15: 陪练是什么？
L['15'] = ASK0 + 0.50
BDOOR0 = end('15') + 0.45                     # 16: 挨打的。  CARD 陪练
L['16'] = BDOOR0 + 0.45
CARD16 = BDOOR0 + 0.50
YES0 = L['16'] + 2.75                         # 17: 我会！
L['17'] = YES0 + 0.55
SPARK = end('17') + 0.10
BLACK0 = end('17') + 1.25
ENDC0 = BLACK0 + 0.7                          # end card, two pages of gold words
NW1, NW2 = 36, 31
ENDC2 = ENDC0 + 0.2 + NW1 * 0.05 + 1.9
TITLE0 = ENDC2 + 0.1 + NW2 * 0.05 + 2.0       # 未完待续…… 第9集：《陪练》
T_END = TITLE0 + 3.6
SHOTS = [('bai', BAI0), ('obit', OBIT0), ('go', GO0), ('wave', WAVE0), ('street', STREET0), ('candle', CANDLE0), ('post', POST0), ('vid', VID0), ('post2', POST2), ('door', DOOR0), ('note', NOTE0),
         ('plook', PLOOK0), ('sky', SKY0), ('pair', PAIR0), ('happy', HAPPY0), ('msg', MSG0), ('read', READ0), ('msg2', MSG2), ('si', SI0), ('lei', LEI0), ('ring', RING0), ('call', CALL0), ('lis', LIS0), ('hut', HUT0),
         ('call2', CALL2), ('empty', EMPTY0), ('tl', TL0), ('ask', ASK0), ('bdoor', BDOOR0), ('yes', YES0), ('black', BLACK0), ('endc', ENDC0), ('endc2', ENDC2), ('title', TITLE0)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2))
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
