# Scene 6 (ep01 beats 90-99d: aftermath, pharmacy tag, van + Rex cliffhanger, title, learner end card) shared timeline.  seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S6 = E + 'scene6/'; G0 = E + 'gen/'; G = S6 + 'gen/'; G3 = E + 'scene3/gen/'; G4 = E + 'scene4/gen/'
AU = S6 + 'audio/'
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
# ---------------- aftermath (cage-side, right after the fight)
LAUGH0 = 0.0                                 # cage-side, crowd roaring: Lei throws his head back
HA0 = LAUGH0 + 0.25                          # synthesised belly laugh (not TTS text: TTS reads 哈哈哈哈 as syllables)
HA_D = 1.05
L['090'] = HA0 + HA_D + 0.1                 # v4: 这个美国人，有种！ (the laugh before it is unchanged)
CARD_YZ0 = HA0 + 0.7                        # v4: 有种 card, top right over the cage; up 2.5 s, gone on the cut to the slap
SLAP0 = max(end('090') + 0.05, CARD_YZ0 + 2.5)   # the back slap: Logan staggers
HAND0 = SLAP0 + 1.15
L['091'] = HAND0 + 0.25                      # contract, I'll sign. Ten gyms.  (card 合同)
L['091a'] = end('091') + 0.25
SHAKE0 = L['091a'] - 0.12                    # both hands, way too long: ...I love you!
BLUSH0 = end('091a') + 0.1                   # Lei freezes, tiny blush
# r5: the off-screen coffee-drop insert is cut; straight from the blush to Siyu's save
L['091c'] = BLUSH0 + 1.75
SIYU0 = L['091c'] - 0.15                     # Siyu: he means 非常感谢您 (card)
LIMP0 = end('091c') + 0.3                    # outside at dusk, limping down the steps
L['093'] = LIMP0 + 1.0
LIMPC0 = L['093'] - 0.12                     # closer on him: did we land the client?
L['094'] = end('093') + 0.25
PHONE0 = L['094'] - 0.15                     # her phone: the viral video, views spinning, tags
L['095'] = end('094') + 0.65                 # v4: +0.3 so the third tag (#老外差点勒死人) is up 2.5 s
SMILE0 = L['095'] - 0.15                     # marketing department: very satisfied
# ---------------- tag 1: the pharmacy
PHARM0 = end('095') + 0.7
L['100'] = PHARM0 + 0.55
L['101'] = end('100') + 0.35
AYI0 = L['101'] - 0.15                        # card 冰/病
L['102'] = end('101') + 0.35
ICE0 = L['102'] - 0.15                        # counter 假装听懂: 2
# ---------------- tag 2: the van
VAN0 = end('102') + 1.0
FILE0 = VAN0 + 1.2                            # 安守仁：弱点
L['097'] = FILE0 + 0.45
PANG3_0 = L['097'] + wt('097', '弱点', 2) - 0.12   # v4: 弱点三：脑子。 on 胖哥 himself (the dossier shot would run 5.7 s otherwise)
L['098'] = end('097') + 0.3
VINT0 = L['098'] - 0.15
L['099'] = end('098') + 0.2
PANG0 = L['099'] - 0.12
FILE2_0 = L['099'] + wt('099', '七十八') - 0.05  # 80kg struck out -> 78kg (lost two kilos in the fight)
PANG2_0 = L['099'] + wt('099', '今天') - 0.1
# ---------------- the skybox: the face reveal
REX0 = end('099') + 0.6                       # phone rings; wall of screens: the viral video, then frozen on the hologram
REXF0 = REX0 + 3.0
L['099b'] = REXF0 + 0.55
REXW0 = L['099b'] + wt('099b', 'Get') - 0.12     # v4: back to the frozen wall for "Get me his address."
REXF2_0 = L['099b'] + wt('099b', 'And') - 0.12   # v4: his face again: "And send him a hat. People will take anything if it's free."
# ---------------- 2 a.m.: the apartment, the envelope
APT0 = end('099b') + 0.55
BELL = APT0 + 1.5
MAT0 = APT0 + 2.6                             # nobody there: a gold GFC envelope and a cheap cap on the mat
DOOR0 = MAT0 + 1.7                            # he looks down the dark hallway
BLACK0 = DOOR0 + 2.6                          # hard cut to black
TITLE0 = BLACK0 + 0.7                         # 未完待续…… 第2集：《八千八》
ENDC0 = TITLE0 + 3.2                          # learner recap end card
T_END = ENDC0 + 5.5

SHOTS = [('laugh', LAUGH0), ('slap', SLAP0), ('hand', HAND0), ('shake', SHAKE0), ('blush', BLUSH0),
         ('siyu', SIYU0), ('limp', LIMP0), ('limpc', LIMPC0), ('phone', PHONE0), ('smile', SMILE0),
         ('pharm', PHARM0), ('ayi', AYI0), ('ice', ICE0),
         ('van', VAN0), ('file', FILE0), ('pang3', PANG3_0), ('vint', VINT0), ('pang', PANG0), ('file2', FILE2_0), ('pang2', PANG2_0),
         ('rex', REX0), ('rexf', REXF0), ('rexw', REXW0), ('rexf2', REXF2_0),
         ('apt', APT0), ('mat', MAT0), ('door', DOOR0), ('black', BLACK0), ('title', TITLE0), ('endc', ENDC0)]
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
