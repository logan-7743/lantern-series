# Ep04 scene 1 ("打针", the hospital: script rows 1-19 + title slam) shared timeline.  seconds.   (pipeline copied from ep03/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene1/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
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
WIDE0 = 0.0                                   # 1: the treatment room, night.  Logan on the bed, 丝雨 on the orange chair, the doctor at the trolley
L['00'] = 0.55                                # the corridor loudspeaker calls a number
CARDF = 0.7                                   # CARD 星期五 · 深夜
CHIN0 = 4.0                                   # 2: one gloved finger under his chin
L['02'] = CHIN0 + 0.85
TWO0 = max(end('02') + 1.05, CHIN0 + 2.7)     # 3: 一个冠军……扇我耳光。  (tight on his face)
L['03'] = TWO0 + 0.35
PULL = L['03'] + wt('03', '两次') - 0.14       # 两次。 the camera snaps back: two fingers
SPARK = PULL + 0.45                           # a tiny gold sparkle: he used Ep 3's word correctly
FORM0 = max(end('03') + 0.55, PULL + 1.35)    # insert (code): the form 丝雨 filled in
TAPE0 = FORM0 + 3.0                           # 4: tape torn, blood wiped, the strip pressed across his nose
L['05'] = TAPE0 + 1.75                        # 5: 鼻子没断。 (over the tape)
PEN0 = L['05'] + wt('05', '肩膀') - 0.1        # 肩膀回家冰敷。 the pen taps his RIGHT shoulder; he flinches
TAP = PEN0 + 0.3
FING0 = max(end('05') + 0.55, PEN0 + 1.6)     # 6: 冰。一声。不是“病”。 (one finger up, to 丝雨)
L['06'] = FING0 + 0.4
DOCW0 = end('06') + 0.4                       # 7: ……你有病。 (writing, not looking up)
L['07'] = DOCW0 + 0.8
CARDY = L['07'] + 0.2                         # CARD 有病
DEFL0 = end('07') + 0.5                       # his finger is still up
DOCW2_0 = DEFL0 + 1.3                         # 8: 被钢管打的？ (she reads the form)
L['08'] = DOCW2_0 + 0.3
TRAY0 = L['08'] + wt('08', '那') - 0.12      # 那要打针。打屁股。 (her hand takes the syringe from the tray)
CARDY_END = TRAY0
WALL0 = end('08') + 0.3                       # 9: 打……屁股？！ he is against the wall, both hands behind him
L['09'] = WALL0 + 0.3
PUNCH = L['09'] + wt('09', '丝雨') - 0.08      # 丝雨！她要打我的屁股！ (punch in)
SYR0 = end('09') + 0.4                        # 10: 是打针。针，打在屁股上。 (she holds up the syringe)
L['10'] = SYR0 + 0.45
CARDD = L['10'] + 0.25                        # CARD 打针 ✓ / 打屁股 ✗
SIYU0 = max(end('10') + 0.5, CARDD + 2.75)    # 11: 今天打你的人够多了。
CARDD_END = SIYU0
L['11'] = SIYU0 + 0.45
YELP0 = end('11') + 0.6                       # 12: the needle.  his face in the paper pillow
JAB = YELP0 + 0.06
GLOV0 = YELP0 + 1.8                           # 13: 一个星期不能喝酒，不能吃辣， (she is already leaving, gloves coming off)
L['13'] = GLOV0 + 0.3
BLANK0 = L['13'] + wt('13', '不能', 2) - 0.1   # 不能打架。听懂了吗？ (his blank face)
THUMB0 = end('13') + 0.5                      # 14: 听懂了！ the camera drops back: thumbs up
L['14'] = THUMB0 + 0.4
COUNT = L['14'] + 0.55                        # counter 假装听懂: 4 / 真的听懂: 1
TICK = COUNT + 0.7                            # ...the 3 flips to 4
BUZZ = COUNT + 2.0                            # 15: her phone buzzes
PHC0 = COUNT + 2.8                            # insert (code): the comments
CMT = [PHC0 + 0.4 + 1.0 * i for i in range(4)]
DRAFT = CMT[3] + 1.15                         # 草稿箱 · 2个视频 · 未发布
OTS0 = DRAFT + 1.7                            # 16: 你的粉丝……很关心我。 (over her shoulder)
L['16'] = OTS0 + 0.5
S17_0 = end('16') + 0.5                       # 17: 那不叫关心。那叫看热闹。
L['17'] = S17_0 + 0.35
FLIP = L['17'] + wt('17', '那', 1) - 0.25    # the phone goes face-down again (the camera tilts down to her hand on it)
CARDG = L['17'] + wt('17', '那', 1) + 0.1    # CARD 关心 / 看热闹
CASH0 = max(end('17') + 0.6, CARDG + 2.75)    # 18: the cashier window
BEEP = CASH0 + 1.5
PAY0 = CASH0 + 2.5                            # insert (code): her phone.  雷总：合同先暂停。 then 支付成功 ¥680
PAID = PAY0 + 0.45
L['18'] = PAY0 + 1.0                          # (EN) Rex said nobody in this city will touch us.
POCKET = end('18') + 0.5                      # she pockets the phone
L['19'] = POCKET + 0.1                        # 19: 他说了不算。
HELM0 = end('19') + 0.12                      # helmet on, crooked
CARDS = HELM0 + 0.3                           # CARD 说了不算
TITLE0 = CARDS + 2.8                          # title slam: 第4集：《没人要》
T_END = TITLE0 + 3.2

SHOTS = [('wide', WIDE0), ('chin', CHIN0), ('two', TWO0), ('form', FORM0), ('tape', TAPE0), ('pen', PEN0), ('fing', FING0), ('docw', DOCW0), ('defl', DEFL0),
         ('docw2', DOCW2_0), ('tray', TRAY0), ('wall', WALL0), ('syr', SYR0), ('siyu', SIYU0), ('yelp', YELP0), ('glov', GLOV0), ('blank', BLANK0),
         ('thumb', THUMB0), ('phc', PHC0), ('ots', OTS0), ('s17', S17_0), ('cash', CASH0), ('pay', PAY0), ('helm', HELM0), ('title', TITLE0)]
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
