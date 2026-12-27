# Scene 3 v2 (ep01 beats 28-45a: spy van cutaway + Iron Fist HQ pitch) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
# Dialogue timings come from scene3/audio/lines2.json (TTS with long pauses tightened by prep_audio.py).
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'
G0 = E + 'gen/'; G = S3 + 'gen/'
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
EXT0 = SIGH0 + 2.6                           # card 第二天 over the steps outside Iron Fist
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
L['037'] = end('033') + 0.3
PITCH0 = L['037'] - 0.15
SLIDE1_0 = L['037'] + wt('037', '雷') - 0.08  # click: slide one, Lantern AI
PITCH0b = L['037'] + wt('037', '我们需要') - 0.1
GUARD0 = end('037') + 0.1                    # dead silence; guard frozen with his coffee at his lips
LECU0 = GUARD0 + 1.2                         # Lei slowly raises his eyes
L['039'] = LECU0 + 0.55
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
SCAN0 = end('043') + 0.45                     # the light sweeps over Lei: wireframe + ghost reach + HUD
REACH0 = SCAN0 + 2.0                          # insert: the real hand reaches... and stops halfway
STARE0 = REACH0 + 1.0                         # ECU: he stares at the ghost
L['045'] = STARE0 + 0.5
FEINT0 = end('045') + 0.15                    # deliberately reaches LEFT; HUD already ahead
CUP0 = FEINT0 + 1.3                           # he picks up the tea anyway (coaches gasp)
GDROP0 = CUP0 + 1.0                          # the guard, still frozen at his lips...
FLOOR0 = GDROP0 + 0.5                        # ...finally drops his coffee
L['045a'] = FLOOR0 + 1.15
SIYU45_0 = L['045a'] - 0.15                   # Siyu whispers to her phone
FINAL0 = end('045a') + 0.1                    # hold: Lei staring at the hologram, gold light on his face
T_END = FINAL0 + 2.6

SHOTS = [('van', VAN0), ('vint', VINT0), ('feed', FEED0), ('shou', SHOU0), ('pang', PANG0), ('phone', PHONE0), ('sky', SKY0),
         ('vint2', VINT2_0), ('pang2', PANG2_0), ('shou2', SHOU2_0), ('file', FILE0), ('sigh', SIGH0),
         ('ext', EXT0), ('siyust', SIYU_ST0), ('lcard', LCARD0), ('siyust2', SIYU_ST2_0), ('thumbs', THUMBS0), ('unsure', UNSURE0),
         ('hq', HQ0), ('lei', LEI0), ('pitch', PITCH0), ('slide1', SLIDE1_0), ('pitchb', PITCH0b), ('guard', GUARD0),
         ('lecu', LECU0), ('shady', SHADY0), ('boss', BOSS0), ('siyu41', SIYU41_0), ('pitch2', PITCH2_0), ('lecu2', LECU2_0),
         ('cake', CAKE0), ('siyu41c', SIYU41c_0), ('watch', WATCH0), ('pitch3', PITCH3_0), ('dev', DEV0), ('scan', SCAN0),
         ('reach', REACH0), ('stare', STARE0), ('feint', FEINT0), ('cup', CUP0), ('gdrop', GDROP0), ('floor', FLOOR0),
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
