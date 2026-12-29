# Ep05 scene 2 ("微辣": script rows 1-21) shared timeline.  seconds.   (pipeline copied from ep04/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S2 = E + 'scene2/'; G = S2 + 'gen/'; AU = S2 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
EST0 = 0.0                                    # 1: the restaurant, full; Logan bent like a folding chair; 丝雨 sets the tripod down.  CARD 星期五 · 晚上 · 成都
SIGN = 0.25                                   # 辣不死火锅 over the hatch (in the drawing's space, from the first frame)
REC_ON = 2.15                                 # the tripod is down: REC from here to the end of the scene
BOSS0 = 3.3                                   # 2: 蒋老板, arms wide: 耳光哥！来了！吃啥子？
L['02'] = BOSS0 + 0.3
HURT0 = end('02') + 0.4                       # 3: 傻子？他叫我傻子？ (to 丝雨, still half bent)
L['03'] = HURT0 + 0.35
SIYU4_0 = end('03') + 0.4                     # 4: 是“啥子”。四川话的“什么”。 (eyes over the menu)
L['04'] = SIYU4_0 + 0.3
CARDS = L['04'] + wi('04', 1) - 0.12          # CARD 啥子 ✓ / 傻子 ✗
LOG4_0 = L['04'] + wi('04', 7) - 0.12         # ...不过他也没说错。 lands on Logan
LEAN_A0 = end('04') + 0.55                    # 5: 我要不辣的。 (seated, one finger up)
CARDS_END = LEAN_A0
L['05'] = LEAN_A0 + 0.35
LEAN_B0 = end('05') + 0.3                     # 6: 没得不辣。最少，微辣。 (the boss leans over him; three tables watch)
L['06'] = LEAN_B0 + 0.35
MENU0 = end('06') + 0.5                       # 7: his POV: the menu; the HUD agrees
L['07'] = MENU0 + 0.5
HUD7 = L['07'] + 0.15; HUD7B = L['07'] + wi('07', 2) - 0.1; HUD7C = L['07'] + wi('07', 3) - 0.05     # 微 wēi = tiny, micro / 微辣 = 一点点辣 / 安全 ✓
PINCH0 = end('07') + 0.3                      # his face, pleased: finger and thumb a centimetre apart
POT0 = PINCH0 + 1.35                          # 8: 咚！ the pot lands
RED0 = POT0 + 1.5                             # the gold on his lenses goes red.  CARD 微辣 = "mild" · 在四川 = a lie
CARDL = RED0 + 0.25
PHONE0 = RED0 + 3.0                           # 9: her phone: the contract
L['09'] = PHONE0 + 0.45
HL9 = L['09'] + wi('09', 5) - 0.05            # 特辣 lights up in the title
TIP0 = max(end('09') + 0.75, PHONE0 + 2.9)    # the boss tips a whole bowl of dried chillies in; Logan's palms come up
L['10'] = TIP0 + 0.6                          # 10: 医生说……不能吃辣！ (over the pouring)
HAND0 = end('10') + 0.45                      # 11: insert: chopsticks into his LEFT hand
L['11'] = HAND0 + 0.3
CARDZ = HAND0 + 0.75                          # CARD 正好 zhènghǎo = exactly, just right
COUNT0 = max(end('11') + 0.45, CARDZ + 2.6)   # 12: 汤要喝完，不准喝水，不准哭。
L['12'] = COUNT0 + 0.3
CARDB = L['12'] + wi('12', 4) - 0.1           # CARD 不准 bù zhǔn = not allowed
BLANK0 = L['12'] + wi('12', 6) - 0.12         # ...不准哭。听懂没得？ on Logan's blank face
THUMB0 = max(end('12') + 0.4, CARDB + 2.6)    # 13: 听懂了！
L['13'] = THUMB0 + 0.3
TICK = end('13') + 0.15                       # 假装听懂: 4 -> 5
FOOD0 = TICK + 1.55                           # 14: his POV: three foods, three tags, three pings
TAG = [FOOD0 + 0.45, FOOD0 + 1.65, FOOD0 + 2.85]
LUMP0 = FOOD0 + 5.3                           # 15 (EN): Lantern. I did NOT need to know that.
L['15'] = LUMP0 + 0.4
EAT0 = end('15') + 0.45                       # 16: in it goes, eyes shut
REDF0 = EAT0 + 1.3                            # ...scarlet, crying, lenses fogged
FOG0 = REDF0 + 2.5                            # 17: his POV through fog; only the HUD is sharp
L['17'] = FOG0 + 0.45
HUD17 = FOG0 + 0.3
DRINK0 = max(end('17') + 0.5, HUD17 + 2.5)    # the nearest small bowl, all of it
GLUG = DRINK0 + 0.2
L['18'] = DRINK0 + 1.3                        # 18: 那是油碟！ ...
LAUGH0 = L['18'] + wi('18', 4) - 0.12         # ...蘸的，不是喝的！ (bent double)
CARDY = LAUGH0 + 0.15                         # CARD 油碟 · 蘸 ✓ / 喝 ✗ (on the boss: on the drinking drawing it would cover the bowl)
FILM0 = max(end('18') + 0.5, CARDY + 2.9)     # 19: 你哭了。 (filming him, thumb up)
L['19'] = FILM0 + 0.3
STRIKE0 = L['19'] + wi('19', 3) - 0.15        # insert: the contract line struck through in red
STRIKE_T = STRIKE0 + 0.45
FILM2_0 = L['19'] + wi('19', 5) - 0.12        # 巴适！
CARDBS = FILM2_0 + 0.2                        # CARD 巴适 bāshì = lovely, just right (Sichuan)
WRIST0 = max(end('19') + 0.45, CARDBS + 2.6)  # 20: 别擦。眼泪就是播放量。
L['20'] = WRIST0 + 0.45
STOM0 = end('20') + 0.55                      # 21: his hand flat on his stomach
GURGLE = STOM0 + 0.25
POV21_0 = STOM0 + 1.9                         # his POV: the pot, and one new line
HUD21 = POV21_0 + 0.3
T_END = HUD21 + 2.75                          # hard cut

SHOTS = [('est', EST0), ('boss', BOSS0), ('hurt', HURT0), ('siyu4', SIYU4_0), ('log4', LOG4_0), ('leana', LEAN_A0), ('leanb', LEAN_B0), ('menu', MENU0),
         ('pinch', PINCH0), ('pot', POT0), ('red', RED0), ('phone', PHONE0), ('tip', TIP0), ('hand', HAND0), ('count', COUNT0), ('blank', BLANK0),
         ('thumb', THUMB0), ('food', FOOD0), ('lump', LUMP0), ('eat', EAT0), ('redf', REDF0), ('fog', FOG0), ('drink', DRINK0), ('laugh', LAUGH0),
         ('film', FILM0), ('strike', STRIKE0), ('film2', FILM2_0), ('wrist', WRIST0), ('stom', STOM0), ('pov21', POV21_0)]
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
