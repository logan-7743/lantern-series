# Ep03 scene 1 ("Friday": script rows 1-18) shared timeline.  seconds.   (pipeline copied from ep02/scene3)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene1/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
RAMP0 = 0.0                                   # 1: the garage ramp; Logan walks down, phone up on a video call, cap in his other hand   CARD 星期五 · 晚上
CARDF = 0.45
L['02'] = 2.35                                # 2: It's Friday. (heard from the phone, still on the ramp) ...
PH02_0 = L['02'] + wt('02', '他') - 0.14      # ...If he shows up, you say two words.  (insert: the phone, her face)
PROUD0 = end('02') + 0.3                      # 3: Not for sale. Fourth tone.  (proud)
L['03'] = PROUD0 + 0.35
PH04_0 = end('03') + 0.45                     # 4: Right. Don't say "not buying".  (phone, deadpan)
L['04'] = PH04_0 + 0.2
LOVE0 = L['04'] + wt('04', '也') - 0.14       # And don't say "I love you".  (Logan, caught out)
HEAD0 = end('04') + 1.0                       # 5: dark garage; headlights snap on
LIGHTS = HEAD0 - 0.45                         # the light hits Logan first (end of the previous shot), then the cut to the car
WIN0 = HEAD0 + 2.1                            # the rear window slides down: Rex, sunglasses, grin
GLASS_DN = WIN0 + 0.15                        # glass starts down (0.85 s)
L['06'] = WIN0 + 1.25                         # 6 (EN): Friday, kid.
LREACT0 = L['06'] + wt('06', "Here's") - 0.18 # Here's what I'm gonna do for you.  (Logan in the headlights)
CHQ0 = L['06'] + wt('06', 'Nine') - 0.32      # Nine thousand nine hundred ninety-nine.  (the cheque, drawn in code)
UP0 = L['06'] + wt('06', 'I', 1) - 0.22          # I went up.  (Rex, closer)
NO0 = end('06') + 0.6                         # 7: Not for sale.  (clean, first try)   tiny gold sparkle
L['07'] = NO0 + 0.5
SPARK = L['07'] + speech_end('07') + 0.05
CAPOUT0 = end('07') + 0.85                    # 8 (EN): And here's your free hat back.  (the cap held out at the window)
L['08'] = CAPOUT0 + 0.4
LAP0 = end('08') + 0.5                        # 9: the cap in Rex's lap; he looks down at it; the grin is gone
THUMP = LAP0 + 0.12
RC0 = LAP0 + 2.4                              # 10 (EN): ...Nobody gives the hat back.  (close on Rex)
L['10'] = RC0 + 0.4
L['11'] = end('10') + 0.6                    # 11 (EN): Okay. Boys?
LAMP0 = L['11'] + wt('11', 'Get') - 0.18      # Get me the lamp.  (Logan)
BRK0 = L['11'] + wt('11', 'And') - 0.2        # And break something he needs.  (Rex; the window slides up over his face)
GLASS_UP = L['11'] + speech_end('11') + 0.2   # glass starts up (0.9 s)
FOUR0 = GLASS_UP + 1.75                       # 12: the car is gone; four figures in the dark
CARDD = FOUR0 + 1.0                           # CARD 大山 · GFC 掌掴联赛 · 冠军
PH13_0 = max(FOUR0 + 3.9, CARDD + 2.8)        # 13: Shouren? Who are they?  (phone)
L['13'] = PH13_0 + 0.2
FOUR2_0 = L['13'] + wt('13', '那个') - 0.25   # ...Why is that man holding a scale?  (the four again, closing on the scale)   CARD 秤
CARDC = FOUR2_0 + 0.35
FAT0 = max(end('13') + 0.5, CARDC + 2.6)      # 14: The boss wants your weights.  (dead serious)
L['14'] = FAT0 + 0.4
SCALE0 = L['14'] + wt('14', '上秤') - 0.42     # Get on the scale.  (the scale set down on the concrete)
CLACK = SCALE0 + 0.12
GL0 = end('14') + 0.9                         # 15: glasses off, folded, held out to the side without looking. Nobody is there. Hold.
GL_HOLD = GL0 + 1.5
TAKE0 = GL0 + 3.7                             # 16: I'll hold those for you.  (the thin one takes them in both hands)
L['16'] = TAKE0 + 0.5
LOOK0 = end('16') + 0.6                       # 17: ...Thanks.  (Logan finally looks)
L['17'] = LOOK0 + 0.8
NOD0 = end('17') + 0.55                       # 18: You're welcome.  (a small polite nod)
L['18'] = NOD0 + 0.35
NOD = L['18'] + speech_end('18') + 0.05
TITLE0 = end('18') + 0.75                     # title slam: 第3集：《星期五》
T_END = TITLE0 + 3.2

SHOTS = [('ramp', RAMP0), ('ph02', PH02_0), ('proud', PROUD0), ('ph04', PH04_0), ('love', LOVE0), ('head', HEAD0), ('win', WIN0), ('lreact', LREACT0),
         ('chq', CHQ0), ('up', UP0), ('no', NO0), ('capout', CAPOUT0), ('lap', LAP0), ('rclose', RC0), ('lamp', LAMP0), ('brk', BRK0), ('four', FOUR0),
         ('ph13', PH13_0), ('four2', FOUR2_0), ('fat', FAT0), ('scale', SCALE0), ('gl', GL0), ('take', TAKE0), ('look', LOOK0), ('nod', NOD0), ('title', TITLE0)]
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
