# Ep05 scene 1 ("无座", the slow train: script rows 1-19 + title) shared timeline.  seconds.   (pipeline copied from ep04/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene1/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wi(lid, i): return J[lid]['words'][i][0]          # start of the i-th word boundary
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
EST0 = 0.0                                    # 1: the packed carriage, wide. Logan asleep on his feet in the aisle, 丝雨 at the window.  CARD 星期四 · 晚上 · 新海 → 成都 · 22小时
DAY0 = 0.45; REC_ON = 2.3
SIYU2_0 = 4.0                                 # 2: 丝雨 to her phone (REC on)
L['02'] = SIYU2_0 + 0.35
SLEEP0 = L['02'] + wi('02', 5) - 0.1          # 他需要休息: Logan, asleep standing up
JOLT = L['02'] + wi('02', 8) - 0.3            # the train jolts
SIYU2B_0 = JOLT + 0.2                         # 我需要素材 (back on her)
ASK0 = end('02') + 0.5                        # 3: 丝雨，我的座位在哪儿？ (awake, ticket held out in his LEFT hand).  REC off from here
L['03'] = ASK0 + 0.4
TICK0 = end('03') + 0.45                      # 4: insert (code): the ticket.  你的票是无座。
L['04'] = TICK0 + 0.55
RING = L['04'] + wi('04', 4) - 0.05           # 无座 is ringed on the ticket as she says it
POV0 = end('04') + 0.55                       # his POV: the ticket in his hand; HUD 支出：火车票 ×2 · ¥690; the corner ticks 钱够 8 -> 7
SPEND = POV0 + 0.55; DEC = POV0 + 1.75
SEAT0 = POV0 + 3.5                            # 5: already moved: three rows down, over seat 5.  五座？好！五号！
L['05'] = SEAT0 + 0.6
TAP = L['05'] + wi('05', 3) + 0.1             # he taps the shoulder with the ticket on the second 五
EYE0 = end('05') + 0.3                        # the large man opens one eye
TROL0 = EYE0 + 1.5                            # 6: the trolley
L['06'] = TROL0 + 0.45
L['07'] = end('06') + 0.5                     # 7: 票。 (still on her) ...
READS0 = L['07'] + 0.55                       # ... she reads it in his hand: 无座。“没有”的“无”。
CARDW = L['07'] + wi('07', 1) + 0.25          # CARD 无座 ✓ / 五座 ✗
EYE2_0 = L['07'] + wi('07', 6) - 0.15         # 你没有座位。 the large man closes his eye again
SHUT = EYE2_0 + 0.6
WHEEL0 = max(end('07') + 0.55, CARDW + 3.0)   # 8: insert: the wheel on the toe of his RIGHT sneaker.  站着。腿收一下。
CARDW_END = WHEEL0
L['08'] = WHEEL0 + 0.25
FLAT0 = end('08') + 0.3                       # flattened against a seat on one foot as the trolley goes by
CARDZ = FLAT0 + 0.5                           # CARD 站 zhàn = to stand / 坐 zuò = to sit
HOP0 = FLAT0 + 3.2                            # 9: wide: the trolley moves off, he hops back; nobody looks up
REST0 = HOP0 + 2.4                            # 10: 你说我需要休息！
L['10'] = REST0 + 0.4
MAND0 = end('10') + 0.45                      # 11: 站着也能睡。马就是这样。 (she peels a mandarin)
L['11'] = MAND0 + 0.6
FARM0 = end('11') + 0.5                       # 12: 我不是在农场长大的！
L['12'] = FARM0 + 0.35
SPARK = L['12'] + speech_end('12') - 0.1
BUZZ = end('12') + 0.35                       # 13: her phone buzzes ...
PHONE0 = BUZZ + 0.7                           # ... insert (code): the video, the numbers, the comments
STATS = PHONE0 + 0.7; COMM = [PHONE0 + 1.5 + i * 0.6 for i in range(4)]
CHEEK0 = COMM[3] + 1.9                        # 14: “耳光哥”……是我吗？
L['14'] = CHEEK0 + 0.5
L['15'] = end('14') + 0.5                     # 15: 是你。 (over his face) ...
MSG0 = L['15'] + wi('15', 2) - 0.2            # ... insert (code): the sponsor's message.  有名字，就有赞助。包吃包住。
CARDS = MSG0 + 1.2                            # CARD 耳光哥 · 赞助 · 包吃包住
SPOV0 = max(end('15') + 0.7, CARDS + 3.0)     # 16: his POV down the aisle: the end door, and behind its glass ...
PING = SPOV0 + 0.6; BOX = SPOV0 + 0.75; TAGS = SPOV0 + 1.25
SPY0 = SPOV0 + 3.6                            # 17: normal view through the glass.  别挥手。我们在跟踪。
L['17'] = SPY0 + 0.55
CARDR = SPY0 + 0.35                           # CARD 软卧 / 硬座 / 无座 + 跟踪
CURT = end('17') + 0.3                        # the little curtain is drawn (0.45 s)
BECK0 = max(CURT + 1.1, CARDR + 3.2)          # 18: 过来。赞助商不要胶布。
L['18'] = BECK0 + 0.5
TAPE0 = end('18') + 0.2                       # extreme close-up: thumb and forefinger on the end of the tape (after her line: the caption must not sit on the tape)
RIP = TAPE0 + 1.3                                 # ... and off it comes
YELL0 = RIP + 0.3                             # 19 (EN): Son of a BITCH!  the whole carriage finally looks up
L['19'] = YELL0 + 0.12
TITLE0 = end('19') + 0.9                      # title slam 第5集：《四川》（上）
T_END = TITLE0 + 3.6

SHOTS = [('est', EST0), ('siyu2', SIYU2_0), ('sleep', SLEEP0), ('siyu2b', SIYU2B_0), ('ask', ASK0), ('tick', TICK0), ('pov', POV0), ('seat', SEAT0), ('eye', EYE0),
         ('trol', TROL0), ('reads', READS0), ('eye2', EYE2_0), ('wheel', WHEEL0), ('flat', FLAT0), ('hop', HOP0), ('rest', REST0), ('mand', MAND0), ('farm', FARM0),
         ('phone', PHONE0), ('cheek', CHEEK0), ('msg', MSG0), ('spov', SPOV0), ('spy', SPY0), ('beck', BECK0), ('tape', TAPE0), ('rip', RIP), ('yell', YELL0)]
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
