# Ep06 scene 7 (踢馆: script rows 1-22) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene7/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
WIDE0 = 0.0                                     # 1: the four of them.  CARD 星期天 · 傍晚
CARD1 = 0.02
L['01'] = 1.7
SIASK0 = at('01', '跟', 0, -0.10)
BEAT1 = end('01') + 0.30                        #    he goes on eating
LT0 = BEAT1 + 1.35                              # 2: 没人敢跟我们合作。
L['02'] = LT0 + 0.40
GAN = L['02'] + wt('02', '敢') + 0.10            #    the third tone, a sparkle
POV2 = at('02', 'Rex', 0, -0.30)                #    his POV: 发音：正确, status corner
HUD2 = POV2 + 0.15
TEETH0 = max(end('02') + 0.55, HUD2 + 2.6)      # 3: she pulls a wrap tight with her teeth
TL3 = TEETH0 + 1.05
L['03'] = TL3 + 0.20
MSG0 = at('03', '写', 0, -0.30)                  #    the message, drawn in code
RING3 = at('03', '不准', 0, -0.05)
TL3B = at('03', '没', 0, -0.12)                  #    没写"不准打他"
REACT3 = end('03') + 0.10                       #    the old man's eyes come up
L['04'] = REACT3 + 0.42                         # 4: 打上门，不叫合作。
TITLE0 = at('04', '叫', 1, -0.14)                #    叫，踢馆。like a film title
CARD4 = at('04', '踢馆', 0, -0.04)
POV5 = CARD4 + 2.65                             # 5: his POV: the HUD does its honest best
L['05'] = POV5 + 0.55
H5A, H5B, H5C = at('05', '踢', 0, 0.02), at('05', '馆', 0, 0.02), at('05', '馆', 0, 0.55)
WORRY0 = max(at('05', '我', 0, -0.16), H5C + 1.75)
RULE0 = end('05') + 0.55                        # 6: 规矩。
L['06'] = RULE0 + 0.25
STK0 = at('06', '一个', 0, -0.32)                #    three chopsticks, one for each rule
S1, S2, S3_ = at('06', '一个', 0, 0.02), at('06', '你', 0, 0.02), at('06', '一个月', 0, 0.02)
CARD6 = at('06', '试用', 0, -0.05)
LIS6 = at('06', '还', 0, 0.62)                   #    Logan listens
STK2 = at('06', '一个月', 0, -0.36)
BET0 = max(end('06') + 0.55, S3_ + 1.35)        # 7: 不是合同，是打赌。
L['07'] = BET0 + 0.45
CARD7 = at('07', '打赌', 0, -0.05)
FACED0 = at('07', '愿赌服输', 0, -0.20)           #    her phone, face down
POV7 = at('07', 'Rex', 0, -0.14)                 #    his POV: the HUD rewrites its own note
H7A = POV7 + 0.12; H7B = H7A + 0.75
TL8 = H7B + 1.75                                 # 8: 而且，Rex喜欢看你挨打。
L['08'] = TL8 + 0.30
CARD8 = at('08', '挨打', 0, -0.10)
GULP0 = at('08', '他', 0, -0.10)
BOWL9 = max(end('08') + 0.45, CARD8 + 2.55)     # 9: 可是，踢馆要报师父的名字。
L['09'] = BOWL9 + 0.45
TOUCH0 = at('09', '你', 0, -0.14)                #    你师父，是谁？  Logan touches the module, hopefully
TAP9 = end('09') + 0.25
NOPE0 = TAP9 + 0.95                             #    no.
LEAN0 = NOPE0 + 1.15                            # 10
L['10'] = LEAN0 + 0.35
BOWL11 = end('10') + 0.45                       # 11
L['11'] = BOWL11 + 0.35
CARD11 = at('11', '退休', 0, -0.05)
CLOUD0 = max(end('11') + 0.5, CARD11 + 2.55)    # 12
L['12'] = CLOUD0 + 0.55
FIST0 = at('12', '功夫', 0, -0.10)
CRACK = at('12', '跳舞', 0, 0.30)
BT13 = CRACK + 1.35                             # 13
L['13'] = BT13 + 0.45
CARD13 = at('13', '摔', 0, -0.10)
BACK0 = at('13', '十二级', 0, -0.12)
GAZE0 = at('13', '他', 0, -0.10)                 #    he looks at Logan properly for the first time
SHAKE0 = end('13') + 0.85                       # 14
L['14'] = SHAKE0 + 0.42
GAZE2 = at('14', '还有', 0, -0.14)
PH0 = end('14') + 0.30                          # 15: Logan types it: 白师傅
TYPE = (PH0 + 0.30, PH0 + 0.56, PH0 + 0.82)
L['15'] = PH0 + 1.05
STAB = at('15', '师傅', 0, 0.10)
BT15 = at('15', '我', 0, -0.12)
CARD15 = BT15 + 0.10
DAD0 = end('15') + 0.55                         # 16
L['16'] = DAD0 + 0.55
HOR0 = end('16') + 0.80                         # 17
L['17'] = HOR0 + 0.45
CARD17 = L['17'] - 0.02
SHUT0 = max(end('17') + 0.35, CARD17 + 2.6)     #    丝雨: 别叫
MOU17 = SHUT0 + 0.45
INS18 = SHUT0 + 1.75                            # 18
L['18'] = INS18 + 0.50
CARD18 = at('18', '免费', 0, -0.05)
WHITE = end('18') + 0.30
SCR0 = WHITE + 0.22
ARM0 = SCR0 + 1.05
HAND0 = ARM0 + 1.95
HUD18 = HAND0 + 0.2
LY0 = HUD18 + 2.3                               # 19
L['19'] = LY0 + 0.45
LYP0 = at('19', '等', 0, -0.30)
CARD19 = at('19', '你', 0, -0.05)
BROW0 = max(end('19') + 0.35, CARD19 + 2.55)
TW = (BROW0 + 0.35, BROW0 + 0.85)
STAND0 = BROW0 + 1.35                           # 20
L['20'] = STAND0 + 0.55
GRIN0 = end('20') + 0.35
HUD20 = GRIN0 + 0.2
TL21 = HUD20 + 2.45                              # 21
L['21'] = TL21 + 0.35
TLC0 = at('21', '踢', 1, -0.14)
CARD21 = at('21', '亲自', 0, -0.05)
HUD21 = end('21') + 0.15
LAST0 = max(HUD21 + 1.9, CARD21 + 2.6)          # 22
L['22'] = LAST0 + 0.75
TICK22 = end('22') + 0.25
T_END = TICK22 + 1.8                            # hard cut

SHOTS = [('wide', WIDE0), ('siask', SIASK0), ('beat1', BEAT1), ('lt', LT0), ('pov2', POV2), ('teeth', TEETH0), ('tl3', TL3), ('msg', MSG0), ('tl3b', TL3B), ('bt4', REACT3), ('title', TITLE0), ('pov5', POV5), ('worry', WORRY0),
         ('rule', RULE0), ('stk', STK0), ('lis6', LIS6), ('stk2', STK2), ('bet', BET0), ('faced', FACED0), ('pov7', POV7), ('tl8', TL8), ('gulp', GULP0), ('bowl9', BOWL9), ('touch', TOUCH0), ('nope', NOPE0), ('lean', LEAN0), ('bowl11', BOWL11),
         ('cloud', CLOUD0), ('fist', FIST0), ('bt13', BT13), ('back', BACK0), ('gaze', GAZE0), ('shake', SHAKE0), ('gaze2', GAZE2), ('phone', PH0), ('bt15', BT15), ('daddy', DAD0), ('horizon', HOR0), ('shut', SHUT0), ('ins18', INS18),
         ('white', WHITE), ('scream', SCR0), ('armup', ARM0), ('hand', HAND0), ('luye', LY0), ('lyp', LYP0), ('brow', BROW0), ('stand', STAND0), ('grin', GRIN0), ('tl21', TL21), ('tlc', TLC0), ('last', LAST0)]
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
