# Scene 5 (ep01 beats 59-89: THE FIGHT) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
# Dialogue timings come from scene5/audio/lines2.json (TTS with long pauses tightened by prep_audio.py).
# Format: fast cutting on action (0.25-1.2 s), longer holds only on gags / dialogue; every action is 3-4 drawn keys (hold, snap, hold).
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene5_hdvoice/zh_gap/v2/'
G0 = E + 'gen/'; G = E + 'scene5/gen/'   # hdvoice test: drawings read from the original scene, never written
AU = S5 + 'audio/'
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
def fr(x): return round(x * FPS) / FPS      # snap cut points to frames

L = {}
S = []          # (name, start)
def shot(name, t): S.append((name, fr(t))); return fr(t)
# ---------------- the bell
t = shot('bell', 0.0)                         # overhead wide, bell
t = shot('leigo', 1.5); L['060'] = t + 0.12   # Lei: 开始!
# ---------------- calf kicks: chamber -> impact -> x-ray -> chamber/impact x2 -> buckle -> chibi
t = shot('kch', end('060') + 0.15)
K1 = shot('kimp', t + 0.5)
t = shot('xray', K1 + 0.42)
t = shot('kch2', t + 0.7)
K2 = shot('kimp2', t + 0.25)
t = shot('kch3', K2 + 0.33)
K3 = shot('kimp3', t + 0.25)
t = shot('kbuck', K3 + 0.33)
t = shot('limp', t + 1.0); L['063'] = t + 0.2     # inner voice: calf kicks. goddamn calf kicks.  (v4)
t = shot('limp2', L['063'] + wt('063', 'I') - 0.1)  # punch-in: I hate the modern game.
# ---------------- Lantern: Siyu scans Biao, the gold ghost of the right straight
t = shot('siyu1', end('063') + 0.2); L['064'] = t + 0.15
t = shot('siyu2', L['064'] + wt('064', '安') - 0.12)      # punch-in, shouting: Logan!
t = shot('scan', L['064'] + wt('064', '他') - 0.1)        # lantern view: Biao + gold ghost of the right straight + HUD
t = shot('shell', end('064') + 0.05); L['065'] = t + 0.15  # Logan: 好! Philly-shell freeze + card
R0 = shot('roll', t + 1.55)                    # the right straight rolls off his shoulder
t = shot('pivot', R0 + 0.55)
HK = shot('hook', t + 0.33)                    # check hook: IMPACT
t = shot('leiyes', HK + 0.85); L['067'] = t + 0.1   # Lei erupts, popcorn flies
t = shot('leipop', L['067'] + wt('067', '这个') - 0.1)
t = shot('siyu3', end('067') + 0.1); L['070'] = t + 0.12   # where's Philly?
t = shot('ltalk', end('070') + 0.05); L['071'] = t + 0.1   # 不重要—
JB = shot('jab', L['071'] + wt('071', '重要') + 0.3)         # ...eats a jab mid-word.  BLACK EYE from here on
# ---------------- 抱腿 -> 抱退: the slow dance
t = shot('scan2', JB + 0.75); L['072'] = t + 0.1     # lantern HUD: grab the legs 89%
t = shot('siyu4', L['072'] + wt('072', '抱') - 0.1)
t = shot('lconf', end('072') + 0.05); L['073'] = t + 0.15
DN = shot('dance', end('073') + 0.1)            # bear hug + backward shuffle, waltz sting
t = shot('leidance', DN + 2.3); L['074'] = t + 0.25
t = shot('danceb', end('074') + 0.1)
t = shot('yell', t + 0.75); L['075'] = t + 0.08        # DOUBLE LEG, YOU DUMBASS!  (v4)
t = shot('dclose', end('075') + 0.05); L['076'] = t + 0.1  # You speak ENGLISH?!
t = shot('siyu5', end('076') + 0.1); L['077'] = t + 0.15   # I'm in marketing. card 腿/退
t = shot('siyu5b', L['077'] + wt('077', '我', 1) - 0.1)
# ---------------- double leg, TWO drawings only (user note): in the double-leg position -> impact -> both on the ground, Logan on top
t = shot('shoot', end('077') + 0.35)            # Logan in front of Biao, head at his hip, arms behind both knees; gold aura
LF = t
FM = shot('farm', t + 0.8)                      # 4-frame cornfield flash
SLM = shot('slam', FM + 4 / FPS)                # impact frame + speed lines (no bodies drawn)
SL = shot('top', SLM + 0.17); L['079'] = SL + 0.45     # Biao on his back, Logan on top: the IOWA HARVEST!
t = shot('top2', L['079'] + wt('079', 'IOWA') - 0.1)
# ---------------- the knee -> the flying triangle
t = shot('leiknee', end('079') + 0.15); L['080'] = t + 0.1
t = shot('knee', end('080') + 0.05)             # slow motion
t = shot('step', t + 0.7)
FZ = shot('freeze', t + 0.75)                   # HERO freeze, card 飞身三角绞
t = shot('glitch', FZ + 2.2)                    # lantern can't predict him
t = shot('leifly', t + 1.4); L['082'] = t + 0.1     # popcorn explodes
# ---------------- locked: crash, tap, 认输 -> 认识
CR = shot('crash', end('082') + 0.1)            # crash to the mat: impact frame, dust + speed lines, no bodies drawn
TH = shot('trihero', CR + 0.42)                  # hero hold: the locked triangle (trihero_A2), slow push-in, 1.7 s
HO = shot('holo', TH + 1.7); L['084'] = HO + 0.8   # the LOCK as a Lantern hologram from the 3D reference (never drawn as an image)
t = shot('tapc', L['084'] + wt('084', '我', 1) - 0.05)          # insert: his glove slapping the mat
t = shot('shake', end('084') + 0.05); L['085'] = t + 0.12       # Logan, calm, on his back: 认识？你认识我？
t = shot('shake2', L['085'] + wt('085', '你好') - 0.1)           # ... offers a handshake: 你好，我叫安守仁！
t = shot('becu2', end('085') + 0.05); L['086'] = t + 0.08       # 不是认识！
t = shot('tapc2', L['086'] + wt('086', '是') - 0.05)             # 是认输！ (tapping)
t = shot('becu3', L['086'] + wt('086', '认', 2) - 0.08)          # 认——
t = shot('tapc3', L['086'] + wt('086', '输') - 0.08)             # 输——！ frantic taps
t = shot('siyu6', end('086') + 0.05); L['087'] = t + 0.08
t = shot('release', end('087') + 0.1)           # card 认输 / 认识
t = shot('hug', t + 2.3); L['089'] = t + 0.25
t = shot('hug2', L['089'] + wt('089', 'Back') - 0.1)
T_END = fr(end('089') + 1.0)

SHOTS = S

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
