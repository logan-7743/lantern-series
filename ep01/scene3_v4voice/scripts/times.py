# Scene 3 v4 (Dec 27: rows 31 / 31c / 45c of ep01-script.md DRAFT v4; v3 timeline kept as times.py.bak_v3).  Was: Scene 3 v3 (ep01 beats 28-45a: spy van cutaway + Iron Fist HQ pitch) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
# Dialogue timings come from scene3/audio/lines2.json (TTS with long pauses tightened by prep_audio.py).
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3_v4voice/'
G0 = E + 'gen/'; G = E + 'scene3/gen/'   # v4voice test: drawings read from the original scene, never written
AU = S3 + 'audio/'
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
# ---------------- spy van cutaway (v2: the spies work for the shadow boss, they listen through the delivery robot's camera)
VAN0 = 0.0                                   # exterior: van parked across from the noodle shop, seed cracking
VINT0 = 1.5                                  # interior two-shot: monitors, one shows the robot feed
FEED0 = 2.5                                  # insert: the robot's red-eye camera feed of Logan asleep in his noodles
L['029'] = FEED0 + 1.1
SHOU0 = L['029'] + wt('029', '它') - 0.12     # punch-in on Thin Bro
L['030'] = end('029') + 0.2
PANG0 = L['030'] - 0.12                      # punch-in on Fat Bro
PHONE0 = end('030') + 0.15                   # insert: the phone on the console lights up, speakerphone
L['031'] = PHONE0 + 0.65
SKY0 = L['031'] + wt('031', 'I', 1) - 0.12    # cut to: the shadow boss in his skybox (card ??? 神秘老板)
VINT2_0 = end('031') + 0.15                  # two-shot: the spies look at each other
L['031a'] = VINT2_0 + 0.3
PANG2_0 = L['031a'] + wt('031a', '还是') - 0.12   # punch-in: ...or body weight?
L['031b'] = end('031a') + 0.25
SHOU2_0 = L['031b'] - 0.12
FILE0 = L['031b'] + wt('031b', '我') - 0.1    # insert: he writes 80kg
WRITE0 = L['031b'] + wt('031b', '八十') - 0.05
SIGH0 = end('031b') + 0.1                    # back to the skybox: long tired sigh, click + 权重/体重 card
# ---------------- act 2: outside Iron Fist, then the pitch
# v4 (Dec 27), new row 31c: after the sigh, cut back to the two spies (the existing look-at-each-other two-shot) while the boss says
# "I am surrounded by goddamn idiots." down the speakerphone; THEN the click, shown on the existing phone insert (screen flips to 通话结束),
# and the dead-line beeps (click + beeps used to sit on the sigh shot).
WCARD0 = SIGH0 + 0.12                        # 权重/体重 card: now pops right after the cut (was +0.6) so it is up 2.5 s on the skybox shot alone
VINT3_0 = SIGH0 + 2.65                       # sigh audio runs SIGH0+0.25 .. +1.75
L['031c'] = VINT3_0 + 0.3
HANGSHOT0 = end('031c') + 0.15               # insert: the phone on the console
HANG0 = HANGSHOT0 + 0.22                     # click: he hangs up
EXT0 = HANGSHOT0 + 1.05                      # card 第二天 over the steps outside Iron Fist
L['032a'] = EXT0 + 2.2
SIYU_ST0 = L['032a'] - 0.12
LCARD0 = L['032a'] + wt('032a', '我') - 0.1   # her photo card of Boss Lei (readable insert)
L['032b'] = end('032a') + 0.3
SIYU_ST2_0 = L['032b'] - 0.12
L['032c'] = end('032b') + 0.2
THUMBS0 = L['032c'] - 0.12
UNSURE0 = end('032c') + 0.35                 # she does not look reassured
HQ0 = UNSURE0 + 1.0                          # inside: the lobby wide, heavy-bag thuds
L['033'] = HQ0 + 1.25
LEI0 = L['033'] - 0.3
RISE0 = end('033') + 0.15                    # v3: Logan pushes up out of his chair
L['033a'] = RISE0 + 0.35                     # r4: 好，我们开始吧。 said IN the leaned-over pose (mouth flaps), not a half-second flash
PITCH0 = end('033a') + 0.1                   # cut: standing, clicker up
SLIDE1_0 = PITCH0 + 0.65                     # click: slide one, Lantern AI
L['037'] = SLIDE1_0 + 0.45                   # "Ummm..." over the slide
PITCH0b = L['037'] + wt('037', '我们') - 0.08
PITCH0c = L['037'] + wt('037', '我们需要') - 0.1   # punch-in: ...need a gang boss!
LECU0 = end('037') + 0.1                     # 38: dead silence, Lei slowly raises his eyes
L['039'] = LECU0 + 1.0
L['040'] = end('039') + 0.2
SHADY0 = L['040'] - 0.12
BOSS0 = L['040'] + wt('040', '您') - 0.1     # fantasy: 90s crime boss
L['041'] = end('040') + 0.2
SIYU41_0 = L['041'] - 0.12
L['041a'] = end('041') + 0.2
PITCH2_0 = L['041a'] - 0.12
LECU2_0 = end('041a') + 0.1
L['041b'] = LECU2_0 + 0.45
CAKE0 = end('041b') + 0.05                    # fantasy: laptop birthday cake
L['041c'] = CAKE0 + 0.9
SIYU41c_0 = L['041c'] - 0.1
L['042'] = end('041c') + 0.25
WATCH0 = L['042'] - 0.15                      # Lei taps his watch: no time for cake
L['043'] = end('042') + 0.2
PITCH3_0 = L['043'] - 0.12
DEV0 = L['043'] + wt('043', '灯') + 0.1       # device set down + plugged in, hologram blooms
ASST0 = max(DEV0 + 1.4, L['043'] + wt('043', '助') - 0.1)   # v3: the assistant walks in with a tall coffee; the light sweeps him
SCAN_ON, SCAN_DUR = 1.5, 1.1                  # r5: he walks in normal ~1.5 s, then the light sweeps him (wireframe ~1.5 s)
GHOST0 = ASST0 + SCAN_ON + 1.5                 # gold ghost steps ahead: slip key 1 (held longer = slower slip)
GSMEAR0 = GHOST0 + 0.8                         # ghost smear (4 frames)
GLAND0 = GSMEAR0 + 4 / 24                      # ghost key 2: cup upside down, predicted spot ringed; HUD
L['044a'] = GLAND0 + 2.85                      # r5: ghost end pose + HUD readable >= 2.5 s
FROWN0 = L['044a'] - 0.15                      # Lei frowning at the hologram: what does that mean?
L['044b'] = end('044a') + 0.25
FINGER0 = L['044b'] - 0.12                     # Logan, one finger up: wait for it...
REAL0 = end('044b') + 0.8                      # back on the assistant, the gold ring on the floor ahead of him
COUNT_STEP = 0.5
SLIP1_0 = REAL0 + 3 * COUNT_STEP               # 3-2-1 countdown, then squeak: real slip key 1 (hard cut)
SMEAR0 = SLIP1_0 + 0.5                         # smear (2 frames)
SLIP2_0 = SMEAR0 + 2 / 24                      # splash: lands upside down inside the ring
SBS0 = SLIP2_0 + 1.4                           # side by side: ghost vs real, matching
WOW0 = SBS0 + 2.9                              # Lei: anime happy-surprised gasp, sparkle burst
# v4 (Dec 27), new row 45c: after the gasp he says 卧槽。 on the same sparkly-eyed drawing (punch-in on the word) + CARD 卧槽 (up 2.6 s)
L['045c'] = WOW0 + 0.95
WOWC0 = L['045c'] - 0.08
L['045a'] = WOWC0 + 2.7 + 0.15
SIYU45_0 = L['045a'] - 0.15                   # Siyu whispers to her phone
FINAL0 = end('045a') + 0.1                    # hold: Lei staring at the hologram, gold light on his face
T_END = FINAL0 + 2.6

SHOTS = [('van', VAN0), ('vint', VINT0), ('feed', FEED0), ('shou', SHOU0), ('pang', PANG0), ('phone', PHONE0), ('sky', SKY0),
         ('vint2', VINT2_0), ('pang2', PANG2_0), ('shou2', SHOU2_0), ('file', FILE0), ('sigh', SIGH0), ('vint3', VINT3_0), ('hang', HANGSHOT0),
         ('ext', EXT0), ('siyust', SIYU_ST0), ('lcard', LCARD0), ('siyust2', SIYU_ST2_0), ('thumbs', THUMBS0), ('unsure', UNSURE0),
         ('hq', HQ0), ('lei', LEI0), ('rise', RISE0), ('pitch', PITCH0), ('slide1', SLIDE1_0), ('pitchb', PITCH0b), ('pitchc', PITCH0c),
         ('lecu', LECU0), ('shady', SHADY0), ('boss', BOSS0), ('siyu41', SIYU41_0), ('pitch2', PITCH2_0), ('lecu2', LECU2_0),
         ('cake', CAKE0), ('siyu41c', SIYU41c_0), ('watch', WATCH0), ('pitch3', PITCH3_0), ('dev', DEV0), ('asst', ASST0),
         ('frown', FROWN0), ('finger', FINGER0), ('real', REAL0), ('slip1', SLIP1_0), ('smear', SMEAR0), ('slip2', SLIP2_0),
         ('sbs', SBS0), ('wow', WOW0), ('wowc', WOWC0),
         ('siyu45', SIYU45_0), ('final', FINAL0)]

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
