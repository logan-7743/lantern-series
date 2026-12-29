# Ep04 scene 3 ("九 / 酒", the noodle shop at night: script rows 1-21) shared timeline.  seconds.   (pipeline copied from ep03/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
EST0 = 0.0                                    # 1: the noodle shop, night.  The owner sets down two bowls and the fork.  CARD 星期三 · 晚上
DAY0, DAY1 = 0.45, 3.3
BOWLS = 0.9
OLOOK0 = 3.5                                  # ...he looks at Logan's face (the Ep 2 drawing of him holding eye contact)
EGG0 = OLOOK0 + 1.9                           # ...at the phone lying face-down beside the vinegar bottle, and adds a free egg to each bowl
EGGP = EGG0 + 1.25                            # the egg goes in
BUZZ = EGG0 + 2.55                            # 2: a phone buzzes
MSG0 = EGG0 + 3.0                             # insert (code): the pink phone, a message from 新房东
BUB1 = MSG0 + 0.45
BUB2 = MSG0 + 4.3                             # the second bubble: P.S. Nobody gives the hat back. — R
LPH0 = MSG0 + 7.0                             # 3 (EN): He tripled my rent. Over a HAT.
L['03'] = LPH0 + 0.45
CARDR = L['03'] + wt('03', 'rent') - 0.1      # CARD 房租 / 房东
NAP0 = max(end('03') + 0.8, CARDR + 2.7)      # 4: the napkin.  十六天，变成九天。
CARDR_END = NAP0
L['04'] = NAP0 + 0.7
STRIKE = L['04'] + 0.15                       # she crosses out 16天...
NINE = L['04'] + wt('04', '九') - 0.25         # ...and writes 9天
SPIN = NINE + 0.35                            # corner counter: 钱够：16天 -> 9天
ARM0 = max(end('04') + 1.0, SPIN + 1.5)       # 5: 老板！酒！
L['05'] = ARM0 + 0.3
PUZ0 = end('05') + 0.35                       # 6: 对，九天。……他怎么知道？
L['06'] = PUZ0 + 0.35
S7_0 = end('06') + 0.5                        # 7: 酒。喝的酒。
L['07'] = S7_0 + 0.35
BOT0 = L['07'] + wt('07', '这次') - 0.18       # ...这次不是你的错，音一样。  (the owner's hand sets down the green bottle and two cups)
CARDJ = BOT0 + 0.45                           # CARD 九 = nine / 酒 = alcohol · 白酒
L8_0 = max(end('07') + 0.6, CARDJ + 2.9)      # 8: 医生说……不能喝酒？
CARDJ_END = L8_0
L['08'] = L8_0 + 0.4
POUR0 = end('08') + 0.45                      # 9: 她说了。你说“听懂了”。 (pouring his cup to the brim)
L['09'] = POUR0 + 0.35
CNT4 = L['09'] + wt('09', '听') - 0.05       # the counter flashes once: 假装听懂: 4
CLINK0 = max(end('09') + 0.6, CNT4 + 1.7)     # 10: 干杯。 (the two cups touch)
CNT4_END = CLINK0
L['10'] = CLINK0 + 0.3
CLINKT = L['10'] + 0.3
CARDG = L['10'] + 0.1                         # CARD 干杯
RED0 = end('10') + 0.45                       # ...after: Logan red to the hairline, steam; she is already pouring again
L11_0 = max(RED0 + 3.2, CARDG + 2.9)          # 11: 十家拳馆。没人要我们。
CARDG_END = L11_0
L['11'] = L11_0 + 0.5
S12_0 = end('11') + 0.6                       # 12: 我也掉了两千个粉丝。
L['12'] = S12_0 + 0.3
FLIP0 = L['12'] + wt('12', '因为') - 0.2       # 因为我没发你挨打的视频。 (she flips the phone over; insert, code: 粉丝 · 本周 −2,000)
L13_0 = end('12') + 1.0                       # 13: 那你发吧。
L['13'] = L13_0 + 0.4
DR0 = end('13') + 0.5                         # 14: 我只拍到你挨打。没拍到你赢。 (insert, code: 草稿箱 · 2个视频 · 未发布)
L['14'] = DR0 + 0.6
S15_0 = end('14') + 0.75                      # 15: 我相信你赢了。
L['15'] = S15_0 + 0.3
DRINK0 = L['15'] + wt('15', '可是') - 0.2      # 可是“相信”没有播放量。 (the phone goes face-down again; she drinks)
CARDX = L['15'] + wt('15', '相信', 1) - 0.1    # CARD 相信
SICK0 = max(end('15') + 1.3, CARDX + 2.7)     # 16: 丝雨……我想脱……
CARDX_END = SICK0
L['16'] = SICK0 + 0.6
COAT0 = end('16') + 0.45                      # 17: ……在这儿？！ (she pulls her coat shut)
L['17'] = COAT0 + 0.3
SLURP0 = end('17') + 0.45                     # ...at the next table the slurping customer has stopped mid-slurp (same drawing, the camera whips over)
OB0 = SLURP0 + 1.7                            # 18: 是“吐”。四声。 (the owner, a red bucket at arm's length)
L['18'] = OB0 + 0.5
CARDT = L['18'] + wt('18', '吐') + 0.1        # CARD 吐 ✓ / 脱 ✗
BW0 = max(end('18') + 0.9, CARDT + 2.7)       # 19: (retching, off screen) only the top of his head shows above the rim
CARDT_END = BW0
RETCH = BW0 + 0.35
SR19 = BW0 + 2.9                              # ...丝雨, watching
BW2_0 = SR19 + 1.3                            # 20 (EN): …Maybe I should just go home.  (the bucket again; his voice from inside it)
L['20'] = BW2_0 + 0.7
S21_0 = end('20') + 0.75                      # 21: 回家？……哪个家？ (close on her)
L['21'] = S21_0 + 0.55
BLACK0 = end('21') + 1.0                      # hard cut
T_END = BLACK0 + 0.3

SHOTS = [('est', EST0), ('olook', OLOOK0), ('egg', EGG0), ('msg', MSG0), ('lph', LPH0), ('nap', NAP0), ('arm', ARM0), ('puz', PUZ0), ('s7', S7_0), ('bot', BOT0),
         ('l8', L8_0), ('pour', POUR0), ('clink', CLINK0), ('red', RED0), ('l11', L11_0), ('s12', S12_0), ('flip', FLIP0), ('l13', L13_0), ('dr', DR0),
         ('s15', S15_0), ('drink', DRINK0), ('sick', SICK0), ('coat', COAT0), ('slurp', SLURP0), ('ob', OB0), ('bw', BW0), ('sr19', SR19), ('bw2', BW2_0),
         ('s21', S21_0), ('black', BLACK0)]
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
