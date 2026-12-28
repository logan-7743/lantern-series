# Ep03 scene 5 ("After": script rows 1-20 + end card) shared timeline.  seconds.   (pipeline copied from ep02/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene5/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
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
WIDE0 = 0.0                                   # 1: the garage, still. dripping. Logan against car C's wheel; the two spies standing over 大山
LOG0 = 3.5                                    # close: Logan, no glasses, both handprints, dried blood
GIVE0 = LOG0 + 2.3                            # 2: close on the glasses, folded, on two open palms (clear of the caption band)
GIVE1 = GIVE0 + 1.3                           # ...瘦哥 hands them back in both hands, a small bow
L['02'] = GIVE1 + 0.3
CARDG = L['02'] + wt('02', '眼镜') - 0.05      # CARD 眼镜 yǎnjìng (4th tone) = glasses / 眼睛 yǎnjing = eyes   (stays up through row 3)
ON0 = end('02') + 0.95                        # 3: he puts them on.  谢谢。我的眼睛…
L['03a'] = ON0 + 0.55
UM0 = end('03a') + 0.12                       # …Ummm…  (瘦哥 waits, eyebrows up)
L['03b'] = UM0 + 0.3
ON2_0 = max(end('03b') + 0.3, UM0 + 1.15)                      # …眼镜。 (he caught it himself)
L['03c'] = ON2_0 + 0.25
PROUD = L['03c'] + speech_end('03c') + 0.05
CARDG_END = PROUD + 0.75
THUMB0 = max(end('03c') + 0.6, CARDG_END - 0.3)   # 4: 对了。 (thumbs up)
L['04'] = THUMB0 + 0.3
GRAB0 = end('04') + 0.4                       # 5: 快跑！ (胖哥 has him by the collar)
L['05'] = GRAB0 + 0.12
RUN0 = end('05') + 0.35                       # ...and they are gone up the ramp, leaving 大山 and 阿棍
RING_T = RUN0 + 1.75                          # 6: a phone starts ringing
POCK0 = RUN0 + 2.5                            # ...in 大山's tracksuit pocket; Logan's left hand fishes it out
PHR0 = POCK0 + 2.3                            # insert (code): the screen says 老板
ANS = PHR0 + 1.7                              # he answers on speaker (same shot, the screen changes)
L['07'] = ANS + 0.55                          # 7 (EN): Did you get the lamp?
L8_0 = end('07') + 0.45                       # 8 (EN): Your guy crushed it. With two fingers.
L['08'] = L8_0 + 0.35
ASLEEP0 = L['08'] + wt('08', 'Also') - 0.18   # Also, he's asleep.  (大山, face-down, snoring)
PH9_0 = end('08') + 0.75                      # 9 (EN): ...Kid, I own forty slap champions.  (the phone)
L['09a'] = PH9_0 + 0.5
REX0 = end('09a') + 0.3                       # Here's what I'm gonna do for you. Nothing.  (Rex in the back of the moving car, the grey cap beside him)
L['09b'] = REX0 + 1.55                        # (the shot opens on the grey cap on the seat and tilts up to him)
LIS0 = end('09b') + 0.45                      # And starting tonight, neither will anybody else in this city.  (back on Logan)
L['09c'] = LIS0 + 0.35
CLICK = L['09c'] + speech_end('09c') + 0.4    # click
HUNG0 = CLICK - 0.05                          # the phone: call ended
SCOOT0 = HUNG0 + 1.5                          # 10: 丝雨 comes down the ramp on a shared e-scooter, filming.  REC dot
L['11'] = SCOOT0 + 1.75                       # 11: 家人们，他还——
POV0 = L['11'] + wt('11', '他') - 0.04         # what her camera sees: the blood
SEE0 = max(end('11') + 0.55, POV0 + 1.25)                       # she lowers the phone
REC_OUT = SEE0 + 1.0                          # the REC dot goes out (first time in the series); it stays out
TIS0 = REC_OUT + 2.0                          # 12: ...你还好吗？ (kneeling, a tissue under his nose)
L['12'] = TIS0 + 0.7
LT0 = end('12') + 0.65                        # 13: 丝雨…
L['13'] = LT0 + 0.3
PUCK0 = L['13'] + wt('13', '灯') - 0.22        # …灯…死了。 (the flat disc in his open LEFT palm)
S14_0 = end('13') + 0.65                      # 14: 东西不说“死了”。说“坏了”。
L['14'] = S14_0 + 0.3
CARDH = L['14'] + wt('14', '说', 1) - 0.1      # CARD 坏了 ✓ / 死了 ✗
LT15_0 = CARDH                                # ...说“坏了”。 lands on Logan (listening); then 15: 灯坏了。
L['15'] = end('14') + 0.55
WD15_0 = L['15'] + wt('15', '我们') - 0.22     # 我们…完蛋了。 (the two of them; his mouth is behind the tissue)
CARDH_END = WD15_0
L['16'] = end('15') + 0.6                     # 16: …这次你用对了。 (same shot, slow push toward her)
BZ0 = L['16'] + speech_end('16') + 0.3        # her phone buzzes on her knee
BUZZ = BZ0 + 0.08
MSG0 = BZ0 + 1.15                             # insert (code): the message from 雷总
BUB = MSG0 + 0.4
CARDZ = MSG0 + 1.3                            # CARD 暂停 zàntíng = to pause, put on hold
P17_0 = max(MSG0 + 4.2, CARDZ + 2.8)          # 17: the flat puck in his left hand...
G17_0 = P17_0 + 1.9                           # ...the glasses, off again, in his right.
GLINT = G17_0 + 1.35                          # a small gold glint crosses one lens
ST0 = G17_0 + 3.4                             # 18: 先去医院。然后吃面。 (his LEFT arm over her shoulders; they are standing)
L['18'] = ST0 + 0.55
GRIN0 = end('18') + 0.4                       # 19: ...下面？
L['19'] = GRIN0 + 0.75
BACK0 = end('19') + 0.55                      # 20: 闭嘴。 (their backs, going up the ramp)
L['20'] = BACK0 + 0.5
BLACK0 = max(end('20') + 1.6, BACK0 + 3.0)    # cut to black
ENDC0 = BLACK0 + 0.8                          # end card: the episode's gold words
TITLE0 = ENDC0 + 6.0                          # 第4集：《没人要》
T_END = TITLE0 + 3.6

SHOTS = [('wide', WIDE0), ('log', LOG0), ('gh', GIVE0), ('give', GIVE1), ('on', ON0), ('um', UM0), ('on2', ON2_0), ('thumb', THUMB0), ('grab', GRAB0), ('run', RUN0),
         ('pock', POCK0), ('phr', PHR0), ('l8', L8_0), ('asleep', ASLEEP0), ('ph9', PH9_0), ('rex', REX0), ('lis', LIS0), ('hung', HUNG0),
         ('scoot', SCOOT0), ('pov', POV0), ('see', SEE0), ('tis', TIS0), ('lt', LT0), ('puck', PUCK0), ('s14', S14_0), ('lt15', LT15_0), ('wd15', WD15_0), ('bz', BZ0),
         ('msg', MSG0), ('p17', P17_0), ('g17', G17_0), ('st', ST0), ('grin', GRIN0), ('back', BACK0), ('black', BLACK0), ('endc', ENDC0), ('title', TITLE0)]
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
