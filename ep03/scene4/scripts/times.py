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
WIND0 = end('01') + 0.6                       # 2: Da Shan winds up the biggest slap yet.  v2: the fight music starts here and every beat below is its own drawing
EYES0 = WIND0 + 1.7                           # Logan's eyes, watching the arm
PALM0 = EYES0 + 1.0                           # the palm comes
DUCK0 = PALM0 + 0.9                           # v2: LEVEL CHANGE: he drops under the arm (ins_duck)
DRAG0 = DUCK0 + 0.9                           # 3: arm drag (candidate C)
DEYES0 = DRAG0 + 1.7                          # v2: Da Shan's eyes snap wide
CLIMB0 = DEYES0 + 0.75                        # v2: from behind: Logan climbing onto the back (back take candidate C)
BACK0 = CLIMB0 + 1.2                          # 4: back take, seatbelt + hooks (candidate D).   CARD 拿背 / Back Take
CARDB = BACK0 + 0.25
HOOK0 = BACK0 + 1.7                           # v2: insert: both heels dug inside the thighs
GRIP0 = HOOK0 + 1.1                           # v2: insert: the giant hand tearing at the clasped hands (grip fight)
CARDB_END = GRIP0                             # the card stays up 2.55 s, across the cut to the hooks
STAG0 = GRIP0 + 1.1                           # v2: he staggers, tearing at the grip (back take candidate B)
FEET0 = STAG0 + 1.3                           # v2: his feet start to run backwards
RUN0 = FEET0 + 0.7                            # v2: side-on: running backwards at the pillar
SLAM0 = RUN0 + 1.0                            # 5: THUD: impact frames, then Logan against the cracked pillar, still attached
GRIT0 = SLAM0 + 1.7                           # v2: Logan's gritted teeth, blood on them: he has not let go
FIGHT0 = GRIT0 + 1.2                          # 6a v2: hand fight: forearm on the collarbone, chin tucked, two hands on one arm
SLIDE0 = FIGHT0 + 1.8                         # 6b v2: forehead pulled back, the wrist slides under the chin
LOCK0 = SLIDE0 + 1.4                          # 6c: LOCKED (candidate C, wide: hooks, grip, his two hands pulling).   CARD 裸绞 / Rear Naked Choke
CARDR = LOCK0 + 0.25
RNC0 = LOCK0 + 1.5                            # 6d: front close (candidate G): the elbow under the chin
RNCS0 = RNC0 + 1.8                            # 6e: side (candidate H): the palm behind the head
CARDR_END = RNCS0                             # the card is up 3.05 s, across the cut
FACE0 = RNCS0 + 1.5                           # 7: I... don't... ta-   (Da Shan's face going purple, eyes rolling)
L['07'] = FACE0 + 0.4
HANDS0 = L['07'] + wt('07', '不') - 0.2        # v2: his two hands on the sleeve, slowing (a different part of the lock drawing)
FACE2 = L['07'] + wt('07', '认') - 0.2         # back to the face, closer: the eyes go
LCL0 = end('07') + 0.5                        # 8: Tap out? This time I actually got it.   (Logan's face behind Da Shan's ear)
L['08'] = LCL0 + 0.45
CNT0 = LCL0 + 0.25                            # corner counter: 假装听懂: 3
CNT1 = L['08'] + speech_end('08') + 0.25      # ... then a second line under it: 真的听懂: 1
SQZ0 = max(end('08') + 0.7, CNT1 + 0.8)       # the squeeze, front (candidate G, his face graded purple)
SQZ2 = SQZ0 + 1.1                             # the squeeze, side (candidate H)
EYER0 = SQZ2 + 1.0                            # his eyes roll up and the picture closes in
KNEES0 = max(EYER0 + 0.9, CNT1 + 2.7)         # 9: Da Shan on his knees, eyes shut, Logan still on his back
CNT_END = EYER0 if EYER0 >= CNT1 + 2.5 else KNEES0
DOWN0 = KNEES0 + 2.2                          # a tree falling: Da Shan face-down asleep, Logan on his back beside him, chest heaving
WIDE0 = DOWN0 + 3.4                           # 10: wide: one giant asleep, A Gun on car A, one pipe, one scale, one flattened puck (snoring)
T_END = WIDE0 + 4.2                           # hard cut

SHOTS = [('disc', DISC0), ('phone', PHONE0), ('wipe', WIPE0), ('stance', STANCE0), ('wind', WIND0), ('eyes', EYES0), ('palm', PALM0), ('duck', DUCK0), ('drag', DRAG0),
         ('deyes', DEYES0), ('climb', CLIMB0), ('back', BACK0), ('hook', HOOK0), ('grip', GRIP0), ('stag', STAG0), ('feet', FEET0), ('run', RUN0), ('slam', SLAM0),
         ('grit', GRIT0), ('fight', FIGHT0), ('slide', SLIDE0), ('lock', LOCK0), ('rnc', RNC0), ('rncs', RNCS0), ('face', FACE0), ('hands', HANDS0), ('face2', FACE2),
         ('lcl', LCL0), ('sqz', SQZ0), ('sqz2', SQZ2), ('eyer', EYER0), ('knees', KNEES0), ('down', DOWN0), ('wide', WIDE0)]
FIGHT_SHOTS = [n for n, _ in SHOTS[4:-1]]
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
    print('fight', round(WIND0, 2), 'to', round(WIDE0, 2), ':', len(FIGHT_SHOTS), 'shots, average', round((WIDE0 - WIND0) / len(FIGHT_SHOTS), 2), 's')
    print('card nabei', round(CARDB_END - CARDB, 2), 'luojiao', round(CARDR_END - CARDR, 2), 'row2', round(CNT_END - CNT1, 2))
