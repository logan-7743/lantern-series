# Scene 4 (ep01 beats 48-58c: "prove it in the cage") shared timeline for render.py / audio.py / subs.py.  All times in seconds.
# Dialogue timings come from scene4/audio/lines2.json (TTS with long pauses tightened by prep_audio.py).
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S4 = E + 'scene4/'
G0 = E + 'gen/'; G = S4 + 'gen/'
AU = S4 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24

def wt(lid, word, nth=0):
    """clip-relative start of the nth word token starting with `word`."""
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
# ---------------- the meeting room, right after the Lantern demo
UP0 = 0.0                                     # Lei springs to his feet
L['048'] = UP0 + 0.3
CIRC0 = end('048') + 0.25                     # two-shot: Lei circles in and inspects the nerd
L['049'] = CIRC0 + 0.35
POV0 = L['049'] + wt('049', '一个') - 0.08     # his eyes: the glasses
POV2_0 = L['049'] + wt('049', '要') - 0.08     # ...the corduroy jacket
GRAN0 = L['049'] + wt('049', '就') - 0.1       # v4: "my grandmother could make you cry" over Logan (closed mouth)
FOLDQ0 = L['049'] + wt('049', '你', 2) - 0.1   # "what do you know about MMA?" (v4: third 你 of the line)
LAUGH0 = end('049') + 0.1                     # coaches in the doorway burst out laughing
L['049x'] = LAUGH0 + 0.12
L['049y'] = LAUGH0 + 0.5
ECU0 = end('049y') + 0.15                     # ECU sneer: inside ashi vs outside ashi?
L['049a'] = ECU0 + 0.3
ECU2_0 = L['049a'] + wt('049a', '和') - 0.06   # punch-in
CALM0 = end('049a') + 0.35                    # Logan, calm: the gold diagram starts drawing itself beside him
L['049b'] = CALM0 + 0.45
CALMB0 = L['049b'] + wt('049b', 'foot') - 0.08     # punch-in on Logan as the foot lands on the hip
DIAG0 = L['049b'] + wt('049b', 'Outside') - 0.1   # full diagram: inside vs outside ashi
JAW0 = L['049b'] + wt('049b', 'That') - 0.08       # the coaches' jaws drop
CALM2_0 = L['049b'] + wt('049b', 'Illegal') - 0.08 # punch-in on Logan
FOLD0 = end('049b') + 0.2                     # Lei: nicely said... but anyone can talk
L['049c'] = FOLD0 + 0.3
FOLDB0 = L['049c'] + wt('049c', '可是') - 0.1  # v4: punch-in on 可是嘴炮..., the 嘴炮 card pops with it
ZUIPAO_T = FOLDB0 + 0.04
CALM3_0 = max(end('049c') + 0.15, ZUIPAO_T + 2.6)                  # Logan: I train every day (first perfect sentence: gold sparkle)
L['050'] = CALM3_0 + 0.3
SLOOK0 = L['050'] + wt('050', '柔术') - 0.1    # Siyu glances up, surprised
CALM4_0 = L['050'] + wt('050', '还有') - 0.08
FOLD2_0 = end('050') + 0.3                    # Lei: I don't read slide decks. Prove it.
L['051'] = FOLD2_0 + 0.25
POINT0 = L['051'] + wt('051', '明天') - 0.12   # he points through the glass at the cage
L['053'] = end('051') + 0.25
BSTARE0 = L['053'] + wt('053', '三') - 0.25   # (v4: 0.15 s earlier so the card gets 2.5 s before the threat cut)
THREAT0 = L['053'] + wt('053', '撑', 1) - 0.12  # v4: "if you don't, call your own ambulance" on Lei's ECU
    # Biao stops hitting the bag and turns to stare (card)
# ---------------- outside on the steps
EXT0 = end('053') + 0.4                       # establishing beat (user note: the cut to the steps was abrupt): the two walk out, golden hour
SST0 = EXT0 + 1.9
L['055'] = SST0 + 0.25
LST0 = end('055') + 0.15
L['056'] = LST0 + 0.25
SST2_0 = end('056') + 0.15
L['057'] = SST2_0 + 0.2
# ---------------- 第三天: the Iron Fist cage, packed
L['057b'] = end('057') + 0.2                  # v4: "if he makes you cry, even more people watch" (starts on Siyu)
LST2_0 = L['057b'] + wt('057b', '看') - 0.15   # v4: cut to Logan's face
PACKED0 = end('057b') + 0.55                   # card 第三天 over the packed cage
CNERD0 = PACKED0 + 2.7                        # Logan in the cage, glasses + jacket, steely
L['058'] = CNERD0 + 0.35
HAND0 = L['058'] + wt('058', 'Or') - 0.62      # insert: glasses handed to Siyu without looking
TOSS0 = L['058'] + wt('058', 'Or') + 0.2       # the jacket comes off
FAIR0 = L['058'] + wt('058', 'county') - 0.08  # insert: the county-fair snapshot
REVEAL0 = end('058') + 0.35                   # the sleeper-build reveal
LBROW0 = REVEAL0 + 1.8                        # Lei raises an eyebrow (cold-open framing)
BFREEZE0 = LBROW0 + 1.0                       # Biao stops bouncing for one frame
LPOINT0 = BFREEZE0 + 1.15                     # trash talk: 打开!
L['058a'] = LPOINT0 + 0.3
LPOINT2_0 = L['058a'] + wt('058a', '干') - 0.1   # punch-in on 干你! (v4)
QUIET0 = L['058a'] + speech_end('058a') + 0.05  # v4: the whole gym goes quiet
BCONF0 = end('058a') + 0.6                    # v4: ...you're going to WHAT?!
L['058b'] = BCONF0 + 0.5
SCAGE0 = end('058b') + 0.45                    # Siyu: he says he'll beat you. ...probably.
L['058c'] = SCAGE0 + 0.3
SCAGE2_0 = L['058c'] + wt('058c', '应该') - 0.15  # punch-in: ...probably.
T_END = end('058c') + 1.3

SHOTS = [('up', UP0), ('circ', CIRC0), ('pov', POV0), ('pov2', POV2_0), ('gran', GRAN0), ('foldq', FOLDQ0), ('laugh', LAUGH0), ('ecu', ECU0), ('ecu2', ECU2_0),
         ('calm', CALM0), ('calmb', CALMB0), ('diag', DIAG0), ('jaw', JAW0), ('calm2', CALM2_0), ('fold', FOLD0), ('foldb', FOLDB0), ('calm3', CALM3_0), ('slook', SLOOK0),
         ('calm4', CALM4_0), ('fold2', FOLD2_0), ('point', POINT0), ('bstare', BSTARE0), ('threat', THREAT0),
         ('ext', EXT0), ('sst', SST0), ('lst', LST0), ('sst2', SST2_0), ('lst2', LST2_0),
         ('packed', PACKED0), ('cnerd', CNERD0), ('hand', HAND0), ('toss', TOSS0), ('fair', FAIR0), ('reveal', REVEAL0), ('lbrow', LBROW0),
         ('bfreeze', BFREEZE0), ('lpoint', LPOINT0), ('lpoint2', LPOINT2_0), ('bconf', BCONF0), ('scage', SCAGE0), ('scage2', SCAGE2_0)]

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
