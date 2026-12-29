# Ep05 scene 5 ("耳光哥": script rows 1-21 + end card) shared timeline.  seconds.   (pipeline copied from ep04/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene5/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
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
# ---- row 1: the toilet block.  flush, the door, applause; the flag goes back to the guide
DOOR0 = 0.0
FLUSH = 0.15; APPL = 1.0
FLAG0 = 2.9                                    # insert: his LEFT hand and the guide's hand both on the pole
# ---- row 2: 等一下。我见过你。……耳光哥！
LP0 = FLAG0 + 1.9
L['02a'] = LP0 + 0.3
PH0 = end('02a') + 0.1                         # insert (code): his phone: the thumbnail of 丝雨's video, 播放 61.2万
LP2_0 = PH0 + 2.0
L['02b'] = LP2_0 + 0.12
# ---- row 3: 陆野！八百万粉丝！我们合作吧！
THREE0 = end('02b') + 0.3                      # wide: she has stepped in between them, phone up
L['03'] = THREE0 + 0.3
SPOV0 = L['03'] + wi('03', 1) - 0.12           # his POV: tag 刘丝雨 · 预测：要合作 · 100%
REC_ON = THREE0 + 0.15                         # the REC dot (on from here to the end of the scene)
TAG3 = SPOV0 + 0.2
CARD_HZ = L['03'] + wi('03', 3) - 0.1          # CARD 合作
# ---- row 4: 先赔我的灯。六千八。
LB0 = end('03') + 0.4                          # his POV: 陆野 jerks a thumb over his shoulder
L['04'] = LB0 + 0.3
CARD_PEI = L['04'] + wi('04', 1) - 0.05        # CARD 赔
RING0 = L['04'] + wi('04', 5) - 0.18           # his POV, closer: the assistant holding up the broken ring light; the HUD does the sum in red
SUM1 = RING0 + 0.25; SUM2 = RING0 + 0.95       # ¥6,800 ... 钱够：5天 → −5天？
# ---- row 5: 我的灯没坏……哦。那个灯。
TOUCH0 = max(end('04') + 0.9, SUM2 + 1.65)
L['05'] = TOUCH0 + 0.25
RING2_0 = L['05'] + wi('05', 5) - 0.3          # 哦。 (he sees the ring)
TOUCH2_0 = L['05'] + wi('05', 6) - 0.25        # 那个灯。
CARD_DENG = TOUCH2_0 + 0.1                     # CARD 灯
# ---- row 6: 我们没钱。不过，你可以打他。我来拍。
SIX0 = end('05') + 0.45
L['06'] = SIX0 + 0.3
SIXH0 = L['06'] + wi('06', 4) - 0.1            # her open hand, offering him, on 你可以打他
SIX2_0 = L['06'] + wi('06', 8) - 0.15          # 我来拍。
SIXL0 = end('06') + 0.15                       # Logan's face
# ---- row 7: 合作不行。Rex的名单上有他。
TWO0 = SIXL0 + 0.95
L['07'] = TWO0 + 0.3
CARD_MD = L['07'] + wi('07', 2) - 0.1          # CARD 名单 · 黑名单
# ---- row 8: 不过打他，Rex喜欢。   + 丝雨 already nodding
PT0 = end('07') + 0.4
L['08'] = PT0 + 0.3
NOD0 = end('08') + 0.1
# ---- row 9 (EN): Next week. My gym. I kiss your ass.
PT2_0 = NOD0 + 0.95
L['09'] = PT2_0 + 0.2
KISS = L['09'] + wi('09', 5) - 0.06            # snap push-in on "kiss"
# ---- row 10 (EN): Kick. You kick my ass. You don't kiss it.
LC0 = end('09') + 0.45
L['10'] = LC0 + 0.35
CARD_KK = L['10'] + wi('10', 1) - 0.15         # CARD kick my ass ✓ / kiss my ass ✗
# ---- row 11: 都一样。你敢来吗？
PT3_0 = max(end('10') + 0.4, CARD_KK + 2.0)
L['11'] = PT3_0 + 0.25
# ---- row 12: 我干！   + the last of the yellow caps stop
FIST0 = end('11') + 0.3
L['12'] = FIST0 + 0.3
CAPS0 = max(end('12') + 0.25, FIST0 + 1.15)
SCRATCH = L['12'] + 0.45                       # the music stops dead
# ---- row 13: 是"敢"。三声。"干"是脏话。
SHUT0 = CAPS0 + 1.6
L['13'] = SHUT0 + 0.35
CARD_GAN = L['13'] + wi('13', 1) - 0.1         # CARD 敢 ✓ / 干 ✗ · 脏话
FIST2_0 = L['13'] + wi('13', 3) - 0.15         # Logan, fist still up, on "干"是脏话
# ---- row 14: 要得。我明天去峨眉山。山上的猴子，比我还凶。
W14_0 = max(end('13') + 0.45, CARD_GAN + 2.7)
L['14'] = W14_0 + 0.3
SLAP0 = L['14'] + wi('14', 6) - 0.1            # insert on 山上的猴子: his open hand lands on Logan's RIGHT shoulder
SLAP = SLAP0 + 0.12
DIP0 = SLAP0 + 1.15                            # Logan: knees dipping, eyes watering, smile fixed
# ---- row 15: ……要得。
L['15'] = max(end('14') + 0.55, DIP0 + 1.3)
SPARK15 = L['15'] + 0.3
CARD_YD = L['15'] + 0.15                       # CARD 要得
WALK0 = end('15') + 0.65                       # 陆野 and the assistant walk off with the broken light
# ---- row 16: 老板，灯没坏。在他的眼镜上。
SPY0 = max(WALK0 + 1.9, CARD_YD + 2.6)
L['16'] = SPY0 + 0.45
# ---- row 17 (EN, out of the phone): Then get me the glasses. I don't care if his face is still in 'em.
CALL0 = end('16') + 0.35                       # insert (code): 通话中 · 老板
L['17'] = CALL0 + 0.35
WRITE0 = L['17'] + wi('17', 5) - 0.2           # 瘦哥 writing it down
# ---- row 18: 老板，他的胸毛，我们还没找到。
PANG0 = end('17') + 0.35
L['18'] = PANG0 + 0.3
HANG0 = end('18') + 0.2                        # 通话结束
# ---- row 19: the noticeboard at the gate (his POV)
BA0 = HANG0 + 1.25                             # close on the poster: 明日发车 · 峨眉山一日游 · ¥98
BB0 = BA0 + 1.6                                # the whole board: the monkey sign
PING19 = BB0 + 0.35; OUTL = BB0 + 0.55         # the HUD outlines 眼镜 ...
Q19 = BB0 + 1.2                                # ... 预测：？？？ (red, glitch)
MSG0 = BB0 + 2.0                               # 妈妈: Dad says that $900 fare is good through Sunday. No pressure.
# ---- row 20: 猴子！素材！
SB0 = MSG0 + 2.5
L['20'] = SB0 + 0.3
# ---- row 21 (EN): ...I hate content.
LC2_0 = end('20') + 0.45
L['21'] = LC2_0 + 0.5
PUSH0 = end('21') + 0.3                        # he pushes the glasses up with one finger; the module catches the light
GLINT = PUSH0 + 0.35
BLACK0 = PUSH0 + 1.35                          # cut to black
ENDC0 = BLACK0 + 0.5                           # end card: the episode's gold words
NW = 40
TITLE0 = ENDC0 + 0.25 + NW * 0.075 + 1.5       # 未完待续…… 第6集：《四川》（下）
T_END = TITLE0 + 3.2

SHOTS = [('door', DOOR0), ('flag', FLAG0), ('lp', LP0), ('ph', PH0), ('lp2', LP2_0), ('three', THREE0), ('spov', SPOV0), ('lb', LB0), ('ring', RING0),
         ('touch', TOUCH0), ('ring2', RING2_0), ('touch2', TOUCH2_0), ('six', SIX0), ('sixh', SIXH0), ('six2', SIX2_0), ('sixl', SIXL0), ('two', TWO0), ('pt', PT0),
         ('nod', NOD0), ('pt2', PT2_0), ('lc', LC0), ('pt3', PT3_0), ('fist', FIST0), ('caps', CAPS0), ('shut', SHUT0), ('fist2', FIST2_0),
         ('w14', W14_0), ('slap', SLAP0), ('dip', DIP0), ('walk', WALK0), ('spy', SPY0), ('call', CALL0), ('write', WRITE0), ('pang', PANG0),
         ('hang', HANG0), ('ba', BA0), ('bb', BB0), ('sb', SB0), ('lc2', LC2_0), ('push', PUSH0), ('black', BLACK0), ('endc', ENDC0), ('title', TITLE0)]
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
