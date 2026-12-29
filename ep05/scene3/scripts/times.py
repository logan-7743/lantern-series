# Ep05 scene 3 ("滚滚", the panda base: script rows 1-21) shared timeline.  seconds.   (pipeline copied from ep04/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
EST0 = 0.0                                    # 1: wide from the visitor path: the yard, the panda asleep on the platform, the crowd at the rail.  CARD 星期六 · 早上 · 熊猫基地
POV0 = 3.5                                    # 2: his POV over the railing: scan, gold outline, 大熊猫 · 一只 · 预测：睡觉 · 99%, status corner
SCAN = POV0 + 0.25; TAG2 = POV0 + 1.0
TWO0 = POV0 + 3.9                             # 3: two-shot at the rail; her phone has come round to his face
L['03'] = TWO0 + 0.4
COND0 = end('03') + 0.4                       # 4: 我练了一个星期。熊猫。熊，猫！ (one finger conducting)
L['04'] = COND0 + 0.35
PUNCH4 = L['04'] + wi('04', 5) - 0.1          # snap push-in on 熊，猫！
SPARK4 = L['04'] + speech_end('04') - 0.05    # the tiny gold sparkle: both right
SI5_0 = end('04') + 0.55                      # 5: ……说对了。没意思。 (on her)
L['05'] = SI5_0 + 0.5
CARD5 = L['05'] + wi('05', 2) - 0.1           # CARD 没意思 méi yìsi = boring, no fun
KM0 = CARD5 + 2.7                             # 6: the keeper, megaphone at her mouth (the megaphone is heard a beat before the cut)
L['06'] = KM0 - 0.85
CARD6 = KM0 + 0.25                            # CARD 饲养员 sìyǎngyuán = keeper
WAVE0 = max(end('06') + 0.4, CARD6 + 2.6)     # 7: 你好！我想摸你的胸毛！ (leaning over the rail, waving his left hand)
L['07'] = WAVE0 + 0.3
KPOV0 = end('07') + 0.5                       # 8: his POV: she has lowered the megaphone and is looking at him
HEARD = KPOV0 + 0.9                           # the ping, one second too late; HUD: 你说了："胸毛" ✗
FRZ0 = KPOV0 + 2.2                            # Logan, still waving, the smile going
KPOV2_0 = FRZ0 + 1.25                         # POV again: the CARD in HUD gold, and the tag beside her
CARD8 = KPOV2_0 + 0.15; TAG8 = KPOV2_0 + 1.3
KM9_0 = max(CARD8 + 2.9, TAG8 + 1.7)          # 9: megaphone up again
L['09'] = KM9_0 + 0.3
CROWD0 = L['09'] + wt('09', '的') - 0.08      # wide: every head along the rail turns to him, a gap opens
KID0 = end('09') + 1.35                       # 10: 妈妈！是胸毛叔叔！
L['10'] = KID0 + 0.3
L['11'] = end('10') + 0.3                     # 11: the mother (from behind), hauling him back
PAN11 = L['11'] - 0.2
POINT0 = end('11') + 0.4                      # 12: 不是！我说的是它！那……Ummm……头熊猫！
L['12'] = POINT0 + 0.3
INS12 = L['12'] + wt('12', '那') - 0.2         # ...the thing he is pointing at (it has not moved)
BACK12 = L['12'] + wt('12', '头') - 0.18
SPARK12 = L['12'] + speech_end('12') - 0.05
KID13_0 = end('12') + 0.45                    # 13: 是"一只"熊猫！"一头"是牛！
L['13'] = KID13_0 + 0.3
CARD13 = L['13'] + 0.35                       # CARD 一只熊猫 ✓ / 一头熊猫 ✗
LOG14_0 = max(end('13') + 0.4, CARD13 + 2.8)  # 14: 我叔叔有农场。牛，我会说。
L['14'] = LOG14_0 + 0.4
KP15_0 = end('14') + 0.45                     # 15: 它叫滚滚。别吵，它在上班。 (the bamboo is on the heap, the megaphone at her hip)
L['15'] = KP15_0 + 0.4
SLEEP15 = L['15'] + wt('15', '它', 1) - 0.1    # ...and the panda, at work
LOG16_0 = end('15') + 1.0                     # 16: 滚？她又叫我滚？
L['16'] = LOG16_0 + 0.3
COLLAR0 = end('16') + 0.25                    # 17: already moved: he was leaving; she has him by the collar
L['17'] = COLLAR0 + 0.55
GUN17 = L['17'] + wt('17', '滚滚') - 0.2       # on its name: cut to the thing itself, asleep on the platform (the card needs the room)
CARD17 = GUN17 + 0.15                         # CARD 滚滚 Gǔngun / 滚！
EYES0 = max(end('17') + 0.5, CARD17 + 2.6)    # 18: the panda's eyes open, half way
SIT0 = EYES0 + 1.5                            # 咔嚓！ his POV: sitting up, the stalk snapped in its jaws, looking at him
HUD18 = SIT0 + 0.8                            # 咬合力：很大 · 建议：别摸
KP19_0 = HUD18 + 3.0                          # 19: 它一天吃十四个小时，拉四十次。比你有用。
L['19'] = KP19_0 + 0.3
BACK0 = L['19'] + wt('19', '拉') - 0.12        # wide, from behind: it has turned its back
LUMP = BACK0 + 0.75                           # one green lump
SI20_0 = max(end('19') + 0.6, LUMP + 1.9)     # 20: 吃了睡，睡了拉，两千万粉丝。我也想当熊猫。
L['20'] = SI20_0 + 0.3
SIGN0 = L['20'] + wt('20', '两') - 0.15        # insert: the sign on the path, 滚滚 · 粉丝 2,000万
GUR0 = max(end('20') + 0.6, SIGN0 + 2.9)      # 21: the gurgle; close on Logan
GURGLE = GUR0 + 0.25
BELLY0 = GUR0 + 2.3                           # his POV: his own stomach, tagged: 肚子 · 预测：十分钟 · 87%
TAG21 = BELLY0 + 0.35
T_END = TAG21 + 2.75                          # hard cut

SHOTS = [('est', EST0), ('pov', POV0), ('two', TWO0), ('cond', COND0), ('cond2', PUNCH4), ('si5', SI5_0), ('km', KM0), ('wave', WAVE0), ('kpov', KPOV0),
         ('frz', FRZ0), ('kpov2', KPOV2_0), ('km9', KM9_0), ('crowd', CROWD0), ('kid', KID0), ('point', POINT0), ('ins12', INS12), ('point2', BACK12),
         ('kid13', KID13_0), ('log14', LOG14_0), ('kp15', KP15_0), ('sleep15', SLEEP15), ('log16', LOG16_0), ('collar', COLLAR0), ('gun17', GUN17), ('eyes', EYES0),
         ('sit', SIT0), ('kp19', KP19_0), ('back', BACK0), ('si20', SI20_0), ('sign', SIGN0), ('gur', GUR0), ('belly', BELLY0)]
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
