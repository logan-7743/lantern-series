# Ep02 scene 1 (The morning run: script lines 1-20) shared timeline.  seconds.
# v3 pass (Dec 27): + lines 2a, 5a, 11a, 16a; lines 12 and 16 re-voiced; 'react' moved after Mum; new shots auntie2, side2, grin2, siyu16a, lpr.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S1 = E + 'scene1/'; G = S1 + 'gen/'; AU = S1 + 'audio/'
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
def speech_end(lid): w = J[lid]['words'][-1]; return w[0] + w[1]
def end(lid): return L[lid] + dur(lid)
L = {}
WIDE0 = 0.0                                   # 1: morning, asleep on the keyboard, alarm.  CARD 第二天早上
ALARM = 0.5
LIFT0 = 3.4                                   # 2: he lifts his head: black eye, key marks (alarm slapped off)
L['02a'] = LIFT0 + 1.25                       # 2a (EN): Son of a bitch.  (same drawing, after he slaps the alarm off)
ENV0 = end('02a') + 0.45                      # the sealed gold envelope.  HUD 未读：1
HUD0 = ENV0 + 0.45
CAPS0 = ENV0 + 3.1                            # 3 (EN): Nope.  (cap held over it)
L['03'] = CAPS0 + 0.75
COVER0 = L['03'] + wt('03', 'Run') - 0.12     # Run first.  cap dropped on the envelope, grabs his running shoes
STREET0 = end('03') + 1.0                     # 4: old street, wide.  CARD 新海 · 老街
AUNTIE0 = STREET0 + 3.4                       # 5: bun auntie waves a steamer lid
L['05'] = AUNTIE0 + 0.25
SIDE0 = end('05') + 0.1                       # he looks, tempted, keeps running
AUNT2_0 = SIDE0 + 1.3                         # 5a: Ooh, that eye!  (back on the auntie, closer)
L['05a'] = AUNT2_0 + 0.2
SIDE2_0 = L['05a'] + wt('05a', '被') - 0.15    # ...Wife hit you, huh?  (over Logan looking back as he runs)
KID0 = end('05a') + 0.35                      # 6: Mum, look! A foreigner!
L['06'] = KID0 + 0.25
GRIN0 = end('06') + 0.25                      # 7: Hi! Yep, I'm a foreigner
L['07'] = GRIN0 + 0.3
SPARK0 = end('07') + 0.25                     # 8: Whoa, he speaks Chinese (sparkle eyes)
L['08'] = SPARK0 + 0.35
KID9_0 = end('08') + 0.3                      # 9: Mister, what happened to your eye?
L['09'] = KID9_0 + 0.2
TOUCH0 = end('09') + 0.2                      # 10: Ummm... my eye is very the-colour-black
L['10'] = TOUCH0 + 0.3
SPARK2_0 = end('10') + 0.35                   # 11: Wrong! It's 青了! Panda eye!  (cards)
L['11'] = SPARK2_0 + 0.2
CARDQ = L['11'] + wt('11', '青') - 0.1
CARDP = L['11'] + wt('11', '熊猫') - 0.05
GRIN2_0 = end('11') + 0.35                    # 11a: Right! Chest hair! I have really big chest hair!  (the grin drawing from line 7)
L['11a'] = GRIN2_0 + 0.3
CARDX = L['11a'] + wt('11a', '胸') - 0.08      # CARD 熊猫 / 胸毛 replaces the two cards from line 11
MUM0 = end('11a') + 0.3                       # 12: Mum drags him off.  CARD 变态
L['12'] = MUM0 + 0.3
CARDB = L['12'] + wt('12', '变态') - 0.08
KIDBYE0 = L['12'] + speech_end('12') + 0.25   # the kid's goodbye (caption only): 胸毛叔叔再见！
KIDBYE1 = KIDBYE0 + 1.3
REACT0 = max(KIDBYE1 + 0.05, CARDB + 2.5)     # Logan, flat
RING0 = REACT0 + 1.5                          # 13: phone rings: 丝雨
SIYU0 = RING0 + 2.0                           # 14: Shouren! Where are you?! Boss Lei called!
L['14'] = SIYU0 + 0.2
SPLIT0 = end('14') + 0.2                      # 15: he wants it installed today. Ten gyms!  (split screen)  CARD 装
L['15'] = SPLIT0 + 0.15
CARDZ = L['15'] + wt('15', '装') - 0.1
LP0 = end('15') + 0.5                         # 16: Today?! Ten?! (and a swear with two wrong tones)
L['16'] = LP0 + 0.2
TMD16 = L['16'] + wt('16', '他马得')
SIYU16A_0 = end('16') + 0.35                  # 16a: "他妈的", three syllables, two wrong tones.  CARD 他妈的
L['16a'] = SIYU16A_0 + 0.3
CARDT = L['16a'] + 0.1
LPR0 = end('16a') + 0.3                       # Logan takes it (silent reaction, breaks up two Siyu lines on one drawing)
SIYU17_0 = LPR0 + 1.2                         # 17: He said: the sooner the better.  CARD 越快越好
L['17'] = SIYU17_0 + 0.2
CARDY = L['17'] + 0.35                       # (a beat before she says it, so the card gets its 2.5 s)
LP18_0 = end('17') + 1.25                      # 18: OK! I'll be right there!
L['18'] = LP18_0 + 0.25
SIYU19_0 = end('18') + 0.3                    # 19: last time you said "right away" you fell asleep
L['19'] = SIYU19_0 + 0.3
PAY0 = end('19') + 0.6                        # 20: he scans the auntie's QR code himself
DING = PAY0 + 1.1                             # 支付成功 ¥3
BAO0 = DING + 2.5                             # bun in his mouth, proud, sprints out
T_END = BAO0 + 2.3                            # hard cut

SHOTS = [('wide', WIDE0), ('lift', LIFT0), ('env', ENV0), ('caps', CAPS0), ('cover', COVER0), ('street', STREET0), ('auntie', AUNTIE0),
         ('side', SIDE0), ('auntie2', AUNT2_0), ('side2', SIDE2_0), ('kid', KID0), ('grin', GRIN0), ('spark', SPARK0), ('kid9', KID9_0), ('touch', TOUCH0), ('spark2', SPARK2_0),
         ('grin2', GRIN2_0), ('mum', MUM0), ('react', REACT0), ('ring', RING0), ('siyu', SIYU0), ('split', SPLIT0), ('lp', LP0), ('siyu16a', SIYU16A_0), ('lpr', LPR0), ('siyu17', SIYU17_0), ('lp18', LP18_0),
         ('siyu19', SIYU19_0), ('pay', PAY0), ('bao', BAO0)]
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
    print('cards: Q', round(CARDX - CARDQ, 2), 'P', round(CARDX - CARDP, 2), 'X', round(MUM0 - CARDX, 2), 'B', round(REACT0 - CARDB, 2), 'T', round(LPR0 - CARDT, 2), 'Y', round(LP18_0 - CARDY, 2), 'Z', round(LP0 - CARDZ, 2))
