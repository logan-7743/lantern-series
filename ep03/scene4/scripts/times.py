# Ep03 scene 4 ("Just wrestling": script rows 1-10) shared timeline.  seconds.  (pipeline copied from ep02/scene3)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene4/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
DISC0 = 0.0                                   # 1 (EN, inner): No lamp.   (insert: the crushed puck on the concrete, dead)
L['01'] = DISC0 + 0.85
PHONE0 = L['01'] + wt('01', 'No', 1) - 0.3    # No Siyu.   (insert: the smashed phone by car B's tyre)
WIPE0 = L['01'] + wt('01', 'No', 2) - 0.3     # No glasses. ...Okay.   (he wipes the blood off his mouth with the back of his hand; bare face)
STANCE0 = L['01'] + wt('01', 'Just') - 0.3    # Just wrestling, then.   (he stands: knees bent, hands open and low, right shoulder low)
WIND0 = end('01') + 1.0                       # 2: Da Shan winds up the biggest slap yet (slow-motion wind; no HUD anywhere)
EYES0 = WIND0 + 2.9                           # Logan's eyes, watching the arm (same stance drawing, close; the wind-up sits between)
PALM0 = EYES0 + 1.5                           # the palm starts to come
DRAG0 = PALM0 + 1.15                          # 3: arm drag, entry frame (whoosh; the palm hits nothing)
BACK0 = DRAG0 + 2.6                           # 4: on his back: seatbelt grip, both hooks in.   CARD 拿背 / Back Take
CARDB = BACK0 + 0.35
RUN0 = BACK0 + 2.7                            # Da Shan starts to run backwards (same shot: heavy steps, the frame shakes)
SLAM0 = BACK0 + 3.7                           # 5: THUD: impact frame (2 frames), then Logan against the cracked pillar, still attached
RNC0 = SLAM0 + 3.3                            # 6: rear naked choke, locked.   CARD 裸绞 / Rear Naked Choke
CARDR = RNC0 + 0.4
FACE0 = RNC0 + 3.8                            # 7: I... don't... ta-   (Da Shan's face going purple, eyes rolling)
L['07'] = FACE0 + 0.55
LCL0 = end('07') + 0.6                        # 8: Tap out? This time I actually got it.   (Logan's face behind Da Shan's ear, calm)
L['08'] = LCL0 + 0.5
CNT0 = LCL0 + 0.25                            # corner counter: 假装听懂: 3
CNT1 = L['08'] + speech_end('08') + 0.25      # ... then a second line under it: 真的听懂: 1   (music comes back in here)
SQZ0 = max(end('08') + 0.9, CNT1 + 0.8)       # the squeeze: the locked choke again, closer on the two heads
KNEES0 = SQZ0 + 2.3                           # 9: Da Shan on his knees, eyes shut, Logan still on his back
CNT_END = max(CNT1 + 2.6, KNEES0)             # the counter stays up over the cut to the squeeze and leaves at the cut to the knees (new line up >= 2.5 s)
DOWN0 = KNEES0 + 2.9                          # a tree falling: Da Shan face-down asleep, Logan on his back beside him, chest heaving
WIDE0 = DOWN0 + 3.9                           # 10: wide: one giant asleep, A Gun on car A, one pipe, one scale, one flattened puck (snoring)
T_END = WIDE0 + 4.2                           # hard cut

SHOTS = [('disc', DISC0), ('phone', PHONE0), ('wipe', WIPE0), ('stance', STANCE0), ('wind', WIND0), ('eyes', EYES0), ('palm', PALM0), ('drag', DRAG0),
         ('back', BACK0), ('slam', SLAM0), ('rnc', RNC0), ('face', FACE0), ('lcl', LCL0), ('sqz', SQZ0), ('knees', KNEES0), ('down', DOWN0), ('wide', WIDE0)]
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
