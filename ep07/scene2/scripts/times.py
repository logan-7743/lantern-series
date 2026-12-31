# Ep07 scene 2 (提款: script rows 1-18) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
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
CARD1 = 0.10                                    # 1: the glass door.  CARD 星期二 · 晚上 7:30, sign 野 · 拳馆
L['01'] = 0.70
POV2 = end('01') + 0.35                         # 2: his POV: 1天 -> 0天, the zero blinks twice and stays
TICK2 = POV2 + 0.75
BLINK2 = (TICK2 + 0.55, TICK2 + 1.00)
DESK3 = POV2 + 2.60                             # 3: the front desk
L['03'] = DESK3 + 0.50
TRIO4 = end('03') + 0.32                        # 4: 你好！我叫安守仁！
L['04'] = TRIO4 + 0.40
HERO4 = at('04', '我', 1, -0.12)                #    我来提款！
SHUT4 = end('04') + 0.12                        #    the old man's eyes close
DESK5 = SHUT4 + 1.05                            # 5
L['05'] = DESK5 + 0.35
BTN5 = at('05', '不是', 0, -0.10)               #    the button under the counter
SI6 = end('05') + 0.42                          # 6
L['06'] = SI6 + 0.28
CARD6 = at('06', '踢馆', 0, 0.02)
NOD6 = at('06', '不是', 0, -0.12)               #    Logan, proud of it
DESK7 = end('06') + 0.42                        # 7
L['07'] = DESK7 + 0.22
TKT7 = at('07', '踢馆', 1, -0.14)               #    the ticket
SOFA7 = max(end('07') + 0.55, TKT7 + 2.6)
CLIP8 = SOFA7 + 1.55                            # 8
L['08'] = CLIP8 + 0.28
POSE9 = end('08') + 0.28                        # 9
L['09'] = POSE9 + 0.45
GONG9 = end('09') + 0.02
WIND9 = (GONG9 + 0.05, GONG9 + 0.60)
CLIP10 = GONG9 + 0.95                           # 10: the wind stops
L['10'] = CLIP10 + 0.30
SLUMP11 = end('10') + 0.40                      # 11
L['11'] = SLUMP11 + 0.42
CARD11 = at('11', '干', 0, -0.05)
IDOL12 = max(end('11') + 0.45, CARD11 + 2.55)   # 12
L['12'] = IDOL12 + 0.28
BROW12 = end('12') + 0.28
TW = (BROW12 + 0.30, BROW12 + 0.72)
POV13 = BROW12 + 1.15                           # 13
L['13'] = POV13 + 0.28
H13 = POV13 + 0.10
NODS13 = at('13', '不', 1, -0.10)               #    不退款: he nods along
POV13B = at('13', '听', 0, -0.12)               #    听懂了吗？
SIGN14 = end('13') + 0.22                       # 14
L['14'] = SIGN14 + 0.35
FORM14 = end('14') + 0.32
SIG = (FORM14 + 0.35, FORM14 + 1.25)            #    the signature is written
TICK14 = SIG[1] + 0.20                          #    假装听懂 6 -> 7
HUD14P = FORM14 + 3.45                          #    one second late: 断胳膊断腿 = broken arms, broken legs
H14 = HUD14P + 0.30
MEM15 = HUD14P + 2.75                           # 15
L['15'] = MEM15 + 0.40
H15 = (at('15', '什么', 0, -0.02), at('15', '什么', 0, 0.45), at('15', '什么', 0, 0.92))
SI16 = max(end('15') + 0.50, H15[2] + 1.65)     # 16
L['16'] = SI16 + 0.28
SNARL16 = at('16', '练', 1, -0.14)              #    练表情
CARD16 = at('16', '表情', 0, -0.05)
CHECK16 = SNARL16 + 1.15
SNARL16B = CHECK16 + 1.05
NOD16 = SNARL16B + 0.95
RING17 = NOD16 + 1.75                           # 17
L['17'] = RING17 + 0.55
EXC17 = at('17', '打断', 0, -0.14)
CARD17 = at('17', '打断', 0, 0.0)
POV17 = max(end('17') + 0.75, CARD17 + 2.55)
H17 = POV17 + 0.12
TURN18 = POV17 + 1.80                           # 18: the music drops out, he turns
MSG18 = TURN18 + 1.70                           #    the message, first look: all of it
FACE18 = MSG18 + 3.95
MSG18B = FACE18 + 1.25                          #    second look: 已读 · 未回复
T_END = MSG18B + 2.35                           # hard cut

SHOTS = [('door', 0.0), ('pov2', POV2), ('desk3', DESK3), ('trio', TRIO4), ('hero', HERO4), ('desk5', DESK5), ('btn', BTN5), ('si6', SI6), ('nod6', NOD6), ('desk7', DESK7), ('ticket', TKT7), ('sofa', SOFA7), ('clip8', CLIP8), ('pose9', POSE9),
         ('clip10', CLIP10), ('slump', SLUMP11), ('idol', IDOL12), ('brow', BROW12), ('pov13', POV13), ('nods', NODS13), ('pov13b', POV13B), ('sign', SIGN14), ('form', FORM14), ('hud14', HUD14P), ('mem', MEM15), ('si16', SI16), ('snarl', SNARL16),
         ('check', CHECK16), ('snarl2', SNARL16B), ('nod16', NOD16), ('ring', RING17), ('exc', EXC17), ('pov17', POV17), ('turn', TURN18), ('msg', MSG18), ('face18', FACE18), ('msg2', MSG18B)]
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
