# Scene 3 (ep01 beats 28-47: spy van cutaway + Iron Fist HQ pitch) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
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
# ---------------- spy van cutaway
VAN0 = 0.0                                   # exterior: van, seed cracking, a shell flicks out of the window
VINT0 = 1.9                                  # interior two-shot: crunch, shells
L['029'] = VINT0 + 0.85
SHOU0 = L['029'] - 0.12                      # punch-in on Thin Bro
L['030'] = end('029') + 0.2
PANG0 = L['030'] - 0.12                      # punch-in on Fat Bro
ZPH0 = end('030') + 0.15                     # Zhou in his glass office on the phone (+ name card)
L['031'] = ZPH0 + 0.3
SPLIT0 = end('031') + 0.15                   # split screen: van | Zhou
L['031a'] = SPLIT0 + 0.35
LOOK = L['031a'] - 0.2                       # spies glance at each other
L['031b'] = end('031a') + 0.35
SHOU2_0 = L['031b'] - 0.12
FILE0 = L['031b'] + wt('031b', '我', 0) - 0.1   # insert: he writes 80kg
WRITE0 = L['031b'] + wt('031b', '八十') - 0.05
SPLIT2_0 = end('031b') + 0.1                 # split: confident spies | Zhou face in hands + weights card
# ---------------- act 2: Iron Fist HQ
HQ0 = SPLIT2_0 + 1.95                         # card 第二天 + heavy-bag thuds
L['033'] = HQ0 + 2.3
LEI0 = L['033'] - 0.3
L['034'] = end('033') + 0.25
ZS0 = L['034'] - 0.15
SLIDE0 = L['034'] + wt('034', '叫') - 0.05   # his slide: same lantern logo + "Pro"
TWITCH0 = end('034') + 0.05                  # Siyu's eye twitches
L['035'] = TWITCH0 + 0.75
CHIBI0 = L['035'] - 0.1                      # inner-Logan chibi over the knockoff slide
L['036'] = end('035') + 0.25
SIYU36_0 = L['036'] - 0.15
L['037'] = end('036') + 0.2
PITCH0 = L['037'] - 0.15
SLIDE1_0 = L['037'] + wt('037', '雷') - 0.08  # click: slide one, Lantern AI
PITCH0b = L['037'] + wt('037', '我们需要') - 0.1
GUARD0 = end('037') + 0.1                    # silence; guard freezes mid-sip
LECU0 = GUARD0 + 1.0                         # Lei slowly raises his eyes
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
L['042'] = end('041c') + 0.2
ZS2_0 = L['042'] - 0.12
L['043'] = end('042') + 0.2
PITCH3_0 = L['043'] - 0.12
DEV0 = L['043'] + wt('043', '灯') - 0.35      # device set down + plugged in, hologram blooms
SCAN0 = end('043') + 0.35                     # the light sweeps over Lei: wireframe + ghost reach + HUD
REACH0 = SCAN0 + 2.0                          # insert: the real hand reaches... and stops halfway
STARE0 = REACH0 + 1.0                         # ECU: he stares at the ghost
L['045'] = STARE0 + 0.5
FEINT0 = end('045') + 0.15                    # deliberately reaches LEFT; HUD already ahead
CUP0 = FEINT0 + 1.3                           # he picks up the tea anyway (gasp)
GDROP0 = CUP0 + 1.0                          # guard drops his coffee
FLOOR0 = GDROP0 + 0.35
L['046'] = FLOOR0 + 1.05
ZS3_0 = L['046'] - 0.12
FRIDGE0 = L['046'] + wt('046', '看看') - 0.1   # Dengdeng Pro: wobbly wireframe -> refrigerator
PANIC0 = FRIDGE0 + 1.95                        # laptop slammed shut
L['047'] = PANIC0 + 0.3
ZOOM0 = end('047') + 0.05                     # Siyu's phone zooms in on his face
T_END = ZOOM0 + 1.75

SHOTS = [('van', VAN0), ('vint', VINT0), ('shou', SHOU0), ('pang', PANG0), ('zph', ZPH0), ('split', SPLIT0), ('shou2', SHOU2_0),
         ('file', FILE0), ('split2', SPLIT2_0), ('hq', HQ0), ('lei', LEI0), ('zs', ZS0), ('slide', SLIDE0), ('twitch', TWITCH0),
         ('chibi', CHIBI0), ('siyu36', SIYU36_0), ('pitch', PITCH0), ('slide1', SLIDE1_0), ('pitchb', PITCH0b), ('guard', GUARD0),
         ('lecu', LECU0), ('shady', SHADY0), ('boss', BOSS0), ('siyu41', SIYU41_0), ('pitch2', PITCH2_0), ('lecu2', LECU2_0),
         ('cake', CAKE0), ('siyu41c', SIYU41c_0), ('zs2', ZS2_0), ('pitch3', PITCH3_0), ('dev', DEV0), ('scan', SCAN0),
         ('reach', REACH0), ('stare', STARE0), ('feint', FEINT0), ('cup', CUP0), ('gdrop', GDROP0), ('floor', FLOOR0),
         ('zs3', ZS3_0), ('fridge', FRIDGE0), ('panic', PANIC0), ('zoom', ZOOM0)]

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
