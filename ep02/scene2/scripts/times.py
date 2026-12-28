# Ep02 scene 2 ("Ten gyms, one day + the noodle shop again": script lines 1-21) shared timeline.  seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S2 = E + 'scene2/'; G = S2 + 'gen/'; AU = S2 + 'audio/'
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
# ---- 1: montage, three stamped stills (stamps faster and faster) + CARD 十家店 · 一天
M1_0 = 0.0;  STAMP1 = M1_0 + 0.85
M5_0 = 3.5;  STAMP5 = M5_0 + 0.6
M10_0 = 6.7; STAMP10 = M10_0 + 0.4; CARD10 = M10_0 + 1.25
# ---- 2: night, the noodle shop again: he drops onto the stool, she props her phone on the vinegar bottle
ARR0 = 10.9; SIT = ARR0 + 0.5
# ---- 3: two bowls, then, without a word, a fork.  eye contact
OFORK0 = ARR0 + 3.5; BOWLS = OFORK0 + 0.12; FORKDOWN = OFORK0 + 1.35
TROPHY0 = OFORK0 + 3.3                        # 4: Boss! You remember me!
L['04'] = TROPHY0 + 0.4
OFLAT0 = end('04') + 0.3                      # 5: Couldn't forget.  CARD 忘不了
L['05'] = OFLAT0 + 0.5
CARDW = L['05'] - 0.05
# ---- v3 pass (Dec 27): script rows 5a / 5b / 5c
XIA0 = CARDW + 2.75                           # 5a: Boss! Your "down there" is delicious!  (he means 你下的面)
L['05a'] = XIA0 + 0.4
HUSH0 = end('05a') + 0.12                     # 5b: the whole stall goes silent (ambience + music cut dead); the owner holds eye contact
HUSH1 = HUSH0 + 2.1
FIX0 = HUSH1                                  # 5c: ...it's 你下的面. (without looking up)  CARD 你下的面 / 你下面
L['05c'] = FIX0 + 0.55
CARDF = L['05c'] + wt('05c', '你') - 0.1
FROZE0 = L['05c'] + wt('05c', '差') - 0.12    # one word off. A long way off.  (he is still frozen mid-cheer; the card stays up)
CLINK0 = max(end('05c') + 0.5, CARDF + 2.9)   # 6: Ten gyms, one day. We did it.  (spoon clinks fork)
L['06'] = CLINK0 + 0.3
CLINK = L['06'] + wt('06', '我们') + 0.75
SLUMP0 = end('06') + 0.45                     # 7: my leg... my eye... my everything... hurts
L['07'] = SLUMP0 + 0.3
SLUMPB0 = L['07'] + wt('07', '都') - 0.08     # punch-in on 都疼
TALK0 = end('07') + 0.4                       # 8: Boss Lei is very happy.
L['08'] = TALK0 + 0.25
NAP0 = L['08'] + wt('08', '现在') - 0.1       # the napkin from Ep 1: 30天 struck out, 60天 written in.  CARD 够
STRIKE = L['08'] + wt('08', '钱') - 0.05
SIXTY = L['08'] + wt('08', '两个月') - 0.05
CARDG = L['08'] + wt('08', '够') - 0.25
RICH0 = CARDG + 2.8                           # 9 (EN): Sixty days. We're rich.
L['09'] = RICH0 + 0.4
SL2_0 = end('09') + 0.45                      # 10: Siyu... last night
L['10'] = SL2_0 + 0.25
EAT0 = L['10'] + wt('10', '有人') - 0.1       # ...someone left a... (she keeps eating, not looking up)
RECT0 = L['10'] + wt('10', 'Ummm') - 0.2      # ...Ummm... letter... bag?  (draws a rectangle in the air with the fork)
RECT_A = L['10'] + 5.05; RECT_B = L['10'] + 6.55          # the air-rectangle is traced between these
EAT2_0 = end('10') + 0.4                      # 11: An envelope.  (without looking up)  CARD 信封 / 信袋子
L['11'] = EAT2_0 + 0.4
CARDX = L['11'] - 0.05
YES0 = end('11') + 0.35                       # 12: Yes! An envelope. Gold.
L['12'] = YES0 + 0.25
ENVF0 = L['12'] + wt('12', '上面') - 0.1      # flash insert: the sealed gold envelope (GFC seal)
CHOKE0 = end('12') + 0.35                     # 13: GFC?!  (chokes on a noodle)
L['13'] = CHOKE0 + 0.75
CARDWC = L['13'] - 0.05                       # v3: CARD 卧槽 (stays up over the start of the phone grab)
GRAB0 = L['13'] + wt('13', '全球') - 0.1      # ...Global Fighting Championship?! Did you OPEN it?!  (phone grabbed)
SMALL0 = end('13') + 0.3                      # 14: No. I'm... scared.  CARD 害怕
L['14'] = SMALL0 + 0.45
CARDH = L['14'] + 1.0
SMALLB0 = L['14'] + wt('14', '害怕') - 0.06   # punch-in on 害怕
FLY0 = CARDH + 2.6                            # 15: you're not scared of a flying triangle (flash: Ep 1 fight)
L['15'] = FLY0 + 0.1
GRAB2_0 = L['15'] + wt('15', '怕', 0) - 0.12 if False else L['15'] + 1.5       # ...but scared of an ENVELOPE?!
SMALL2_0 = end('15') + 0.3                    # 16: ...Yes.
L['16'] = SMALL2_0 + 0.75
POINT0 = end('16') + 0.45                     # 17: go home and open it right away!
L['17'] = POINT0 + 0.2
NODC0 = L['17'] + wt('17', '然后') - 0.08     # cutaway: his eyelids are already going
POINT2_0 = L['17'] + wt('17', '听') - 0.1     # Got it?
NOD0 = end('17') + 0.25                       # 18: Got... it...
L['18'] = NOD0 + 0.5
PLANT0 = end('18') + 0.2                      # face-plant into the noodles, cap and all.  COUNTER 假装听懂: 3
SPLASH = PLANT0 + 0.1
COUNT0 = PLANT0 + 0.6
YELL0 = COUNT0 + 2.9                         # 19: you're asleep in the noodles AGAIN!  CARD 又 / 再
L['19'] = YELL0 + 0.25
CARDY = L['19'] + 0.05
PANIC0 = CARDY + 2.9                          # 20: should I call an ambulance?  (phone already held out, as in Ep 1)
L['20'] = PANIC0 + 0.3
FILM0 = end('20') + 0.35                      # 21: no need. Same as last time.
L['21'] = FILM0 + 0.3
TOWEL0 = end('21') + 0.3                      # the owner nods and slides a folded towel under his cheek
LIVE0 = TOWEL0 + 2.6                          # v3, 21a: her phone against the vinegar bottle, live; hearts float up
L['21a'] = LIVE0 + 0.45
HEARTS = L['21a'] + wt('21a', '点') + 0.1      # "smash that like": the hearts flood
T_END = end('21a') + 0.75                     # hard cut
_ht = []; _t = LIVE0 + 0.25
while _t < T_END:                             # heart launch times: a slow trickle, then a flood after "点个赞" (shared by render.py and audio.py)
    _ht.append(round(_t, 3)); _t += 0.42 if _t < HEARTS else 0.075
HEART_T = _ht

SHOTS = [('m1', M1_0), ('m5', M5_0), ('m10', M10_0), ('arrive', ARR0), ('ofork', OFORK0), ('trophy', TROPHY0), ('oflat', OFLAT0), ('xia', XIA0), ('hush', HUSH0), ('fix', FIX0), ('froze', FROZE0), ('clink', CLINK0),
         ('slump', SLUMP0), ('slumpb', SLUMPB0), ('talk', TALK0), ('nap', NAP0), ('rich', RICH0), ('sl2', SL2_0), ('eat', EAT0), ('rect', RECT0),
         ('eat2', EAT2_0), ('yes', YES0), ('envf', ENVF0), ('choke', CHOKE0), ('grab', GRAB0), ('small', SMALL0), ('smallb', SMALLB0), ('fly', FLY0),
         ('grab2', GRAB2_0), ('small2', SMALL2_0), ('point', POINT0), ('nodc', NODC0), ('point2', POINT2_0), ('nod', NOD0), ('plant', PLANT0),
         ('yell', YELL0), ('panic', PANIC0), ('film', FILM0), ('towel', TOWEL0), ('live', LIVE0)]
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
