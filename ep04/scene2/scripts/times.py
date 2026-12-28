# Ep04 scene 2 ("十家": script rows 1-24) shared timeline.  seconds.   (pipeline copied from ep03/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene2/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“"”').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
# ---- Monday: the street, the napkin (rows 1-2)
STREET0 = 0.0                                  # 1: morning street; CARD 三天后 · 星期一
DAY1 = 0.25
L['01'] = 1.25                                 # 雷总的钱没到。六十天，没有了。
NAP0 = L['01'] + wt('01', '六十') - 0.2         # ...cut to the napkin in her hand (30天 struck, 60天)
X60 = L['01'] + wt('01', '没有') - 0.05         # 60天 crossed out
L['02'] = end('01') + 0.4                      # 2: 还有十九天。减去你的屁股，十八。
W19 = L['02'] + wt('02', '十九') + 0.05         # she writes 19天
X19 = L['02'] + wt('02', '减去') + 0.1          # crosses it out
W18 = L['02'] + wt('02', '十八') - 0.05         # writes 18天, then a tiny 医院
WYY = W18 + 0.45
CNT0 = WYY + 0.35                              # corner counter 钱够：18天 appears and stays all scene
# ---- montage: 第1家 第2家 第3家 (row 3): three panels slide in, each stamped
MONT0 = max(end('02') + 0.7, CNT0 + 0.7)
PAN = [MONT0, MONT0 + 1.0, MONT0 + 2.0]        # panel in
STM = [MONT0 + 0.4, MONT0 + 1.4, MONT0 + 2.4]   # stamp down (each duller)
# ---- Tuesday: 郑教练's office (rows 4-11)
ZW0 = MONT0 + 5.0                             # 4: CARD 星期二 · 第4家.  counter 17.  wide: the office
L['04'] = ZW0 + 0.95                           # 我知道你们是谁。 / 今天早上有人送来这个，还打了个电话。
ZCAP0 = L['04'] + wt('04', '今天') - 0.18       # ...the cap, lifted by the brim with two fingers
LH0 = end('04') + 0.3                          # 5: 那个帽子……不是免费的。 (Logan, serious)
L['05'] = LH0 + 0.3
ZC6_0 = end('05') + 0.35                       # 6: 我知道。所以我没戴。 (still holding it away from himself)
L['06'] = ZC6_0 + 0.25
ZT6_0 = L['06'] + wt('06', '你们') - 0.22       # 你们的灯呢？ (cap down, hand open)
LH7_0 = end('06') + 0.35                       # 7: 灯…… (Logan)
L['07'] = LH7_0 + 0.5
PK7_0 = L['07'] + wt('07', '坏') - 0.28         # ……坏了。 the flat puck on the desk, his left hand just off it
ZT8_0 = end('07') + 0.75                       # 8: 没有产品，还有Rex。
L['08'] = ZT8_0 + 0.3
PHOTO = L['08'] + wi('08', 4) - 0.1            # 小伙子，我有老婆孩子。 (the camera moves across to the family photo)
LB9_0 = end('08') + 0.35                       # 9: 等一下！我不要钱！我给你公司的……
L['09a'] = LB9_0 + 0.15
UM0 = end('09a') + 0.05                        # Ummm (郑教练 waits)
L['09b'] = UM0 + 0.3
LB9C_0 = max(end('09b') + 0.3, UM0 + 1.05)     # 屁股！百分之十的
L['09c'] = LB9C_0 + 0.12
SE9_0 = L['09c'] + wt('09c', '屁股', 1) - 0.06  # ……屁股！ (丝雨 shuts her eyes)
STARE0 = max(end('09c') + 0.55, SE9_0 + 1.2)   # silence. 郑教练 looks.
L['10'] = STARE0 + 1.1                        # 10: ……是“股份”吧。
CARDGF = L['10'] + wt('10', '股份') - 0.05      # CARD 股份 ✓ / 屁股 ✗
LB10_0 = end('10') + 0.3                       # Logan, frozen, hands still on the desk
ZT11_0 = LB10_0 + 1.1                          # 11: 你的股份，你的屁股，我都不要。
L['11'] = ZT11_0 + 0.25
CARDGF_END = L['11'] + wt('11', '屁股') + 0.5
SLIDE0 = L['11'] + wt('11', '对不起') - 0.45    # 对不起。 the puck slides back across the desk to Logan's left hand
SLIDE1 = SLIDE0 + 0.55                         # it stops at his fingers
# ---- outside (row 12)
PV0 = max(end('11') + 0.85, SLIDE1 + 1.5)      # 12: on the pavement.  stamp 第4家 ✗
STAMP4 = PV0 + 0.3
L['12'] = PV0 + 0.85                           # 连屁股都没人要。
CARDMRY = L['12'] + wt('12', '没') - 0.1        # CARD 没人要
# ---- 第7家 (rows 13-16)
G0 = max(CARDMRY + 2.55, STAMP4 + 2.6)         # 13: 滚。
L['13'] = G0 + 0.8
GL0 = end('13') + 0.65                         # 14: 滚？“肩滚”的滚？……好！
L['14'] = GL0 + 0.3
RA0 = end('14') + 0.2                          # 15: before: crouched at the mat edge, left hand and left shoulder going down
RB0 = RA0 + 0.85                               # after: up on the left knee past the owner, arms out.  thump.
GP0 = RB0 + 1.8                                # 16: 我是叫你滚出去！
L['16'] = GP0 + 0.2
CARDGUN = L['16'] + wt('16', '滚') - 0.05       # CARD 滚！ ✓ / 滚 = do a roll ✗
STAMP7 = L['16'] + speech_end('16') + 0.1
# ---- Wednesday: the van (rows 17-19)
VAN0 = max(STAMP7 + 2.55, CARDGUN + 2.7)       # 17: CARD 星期三.  counter 16.  seed shells; tilt up to 胖哥
L['17'] = VAN0 + 0.85                          # 您好，这里是GFC。我们给您送了一顶免费的帽子。
SC18_0 = end('17') + 0.3                       # 18: the laminated card (code): 那个美国人来了，请说“不”。
L['18'] = SC18_0 + 0.25
SH18_0 = L['18'] + wt('18', '不然') - 0.12      # 不然，您的拳馆会着火。 (瘦哥: carton 帽子 ×10, the tenth tick)
TICK10 = L['18'] + wt('18', '着火') + 0.1
CARDZH = L['18'] + wt('18', '着火') - 0.05      # CARD 着火
PG18_0 = L['18'] + wt('18', '祝') - 0.12        # 祝您生活愉快！ (胖哥, beaming)
SH19_0 = end('18') + 0.3                       # 19: “着火”要说慢一点。客户听不清。
L['19'] = SH19_0 + 0.3
CARDZH_END = L['19'] + wt('19', '客户') - 0.1
MK0 = end('19') + 0.3                          # 胖哥 marks his card (code): a pen note beside the line
MKW = MK0 + 0.3
# ---- 第10家 (rows 20-23)
HE0 = MK0 + 1.3                               # 20: door bell.  the tiny gym, 何奶奶 on the ring apron, the cap on the stool
BELL = HE0 + 0.15
HC0 = HE0 + 2.15                                # 21: 孩子，走吧。
L['21'] = HC0 + 0.3
HCAP = L['21'] + wt('21', '那个') - 0.25        # 那个人，我惹不起。 (the camera goes to the cap on the stool)
CARDRE = L['21'] + wt('21', '惹') - 0.1         # CARD 惹不起
PO0 = max(end('21') + 0.55, CARDRE + 1.3)      # 22: the poster on her wall.  hold.
PO_TXT = PO0 + 0.5
LBOW0 = PO0 + 3.3                              # 23: 听懂了。这次是真的。
L['23'] = LBOW0 + 0.45
CNT2 = L['23'] + wt('23', '这次') - 0.1         # counter 假装听懂: 4 / 真的听懂: 2  (1 -> 2)
DUSK0 = max(end('23') + 1.0, CNT2 + 2.6)       # 24: their backs at dusk.  one slow stamp.
STAMP10 = DUSK0 + 0.9
CARDTEN = DUSK0 + 1.6
T_END = CARDTEN + 2.7                          # hard cut

SHOTS = [('street', STREET0), ('nap', NAP0), ('mont', MONT0), ('zw', ZW0), ('zcap', ZCAP0), ('lh', LH0), ('zc6', ZC6_0), ('zt6', ZT6_0), ('lh7', LH7_0), ('pk7', PK7_0),
         ('zt8', ZT8_0), ('lb9', LB9_0), ('um', UM0), ('lb9c', LB9C_0), ('se9', SE9_0), ('stare', STARE0), ('lb10', LB10_0), ('zt11', ZT11_0), ('slide', SLIDE0),
         ('pv', PV0), ('g', G0), ('gl', GL0), ('ra', RA0), ('rb', RB0), ('gp', GP0), ('van', VAN0), ('sc18', SC18_0), ('sh18', SH18_0), ('pg18', PG18_0),
         ('sh19', SH19_0), ('mk', MK0), ('he', HE0), ('hc', HC0), ('po', PO0), ('lbow', LBOW0), ('dusk', DUSK0)]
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
