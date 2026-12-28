# Ep03 scene 2 ("Rounds one and two": script rows 1-18) shared timeline.  seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S2 = E + 'scene2/'; G = S2 + 'gen/'; AU = S2 + 'audio/'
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
SETUP0 = 0.0                                  # 1: the puck on car B's hood, the phone against the tyre; the hologram blooms
BLOOM = SETUP0 + 0.9
FOUR0 = SETUP0 + 3.3                          # the sweep turns the four of them into gold wireframes.  HUD 目标：4
SWEEP = FOUR0 + 0.7
HUD4 = FOUR0 + 1.25
BACK0 = FOUR0 + 4.1                           # 2: I can see! ...It's sideways.  (her desk, from behind; the laptop shows the garage turned 90 degrees)
L['02'] = BACK0 + 0.45
CARDK = L['02'] + 0.05                        # CARD 看得见
L['02b'] = end('02') + 0.95
REC0 = max(end('02b') + 0.7, CARDK + 2.8)     # 3: Fam, my partner is about to get beaten up. Hit follow first.  (she taps record; REC on)
TAPREC = REC0 + 0.3
L['03'] = REC0 + 0.6
CHARGE0 = end('03') + 0.45                    # 4: Fat Bro charges, arms wide.  HUD 预测：绊倒 · 自己的秤 · 98%
HUDP = CHARGE0 + 0.2
DOWN0 = CHARGE0 + 3.0                         # 5: CLANG.  already-moved cut: Logan one step aside, hands in his pocket; Fat Bro face-down past the scale
SCALE0 = DOWN0 + 2.3                          # the scale's display settles on 149.5 kg (code)
SETTLE = SCALE0 + 1.0
NOTE0 = SCALE0 + 3.0                          # 6: Noted: Fat Bro, one hundred forty-nine and a half kilos.
L['06'] = NOTE0 + 1.3
STEP0 = end('06') + 0.45                      # 7: Move, you waste of space.  CARD 阿棍 · "The Stick"   CARD 废物
CARDG = STEP0 + 0.25
L['07'] = STEP0 + 0.75
CARDF = L['07'] + wt('07', '废物') - 0.05
SCAN0 = max(end('07') + 0.6, CARDF + 2.6)     # 8: gold ghost ahead of him: the pipe straight down from overhead.  HUD 下一招：上面 · 钢管 · 0.8秒
HUDN = SCAN0 + 0.35
SHOUT0 = SCAN0 + 3.1                          # 9: Lantern says: above! ABOVE!
L['09'] = SHOUT0 + 0.25
PHONE0 = end('09') + 0.3                      # 10: Shangmian... noodles? Noodles AGAIN?!  (he looks at the phone, not up)   CARD 上面 / 面
L['10'] = PHONE0 + 0.45
CARDS = L['10'] + wt('10', '面', 0) - 0.05
SWING0 = max(end('10') + 0.25, CARDS + 2.6)   # the pipe comes down (the real one)
HIT0 = SWING0 + 0.42                          # 11: CLANG. impact frame
KNEE0 = HIT0 + 0.25                           # down on one knee, teeth bared
SHUT0 = KNEE0 + 2.5                           # 12 (EN, inner): Above. Shang is up.
L['12'] = SHUT0 + 0.35
GHOST2_0 = L['12'] + wt('12', 'I', 1) - 0.2      # 13: the same gold ghost again: overhead swing ("I KNEW that one.")
DL0 = max(end('12') + 0.15, GHOST2_0 + 1.3)   # already under it: double leg, entry frame
FARM0 = DL0 + 1.45                            # cornfield flash (4 frames)
SLAM0 = FARM0 + 0.17                          # 14: BOOM (impact frame, no bodies)
HOOD0 = SLAM0 + 0.33                          # A Gun on his back across car A's hood; windscreen webbed; alarm + hazard lights from here on
ALARM0 = HOOD0 + 0.35
STAND0 = HOOD0 + 3.6                          # 15 (EN): Iowa Harvest. Parking edition.
L['15'] = STAND0 + 0.6
COUNT0 = end('15') + 0.55                     # 16: Yes! One down! No, two!
L['16'] = COUNT0 + 0.3
SHADOW0 = end('16') + 0.3                     # And...  (over Logan: a shadow falls across him)
L['16b'] = SHADOW0 + 0.45
BIG0 = SHADOW0 + 2.3                          # 17: Da Shan steps into the blinking light and claps chalk onto his palms
CLAP = BIG0 + 0.9
HUDS = BIG0 + 1.3
LOW0 = max(BIG0 + 4.0, HUDS + 2.7)            # 18: My turn.  CARD 轮到
L['18'] = LOW0 + 0.75
CARDL = L['18'] + 0.0
T_END = max(end('18') + 1.0, CARDL + 2.6)     # hard cut
BLINK = 0.42                                  # hazard lights: 0.42 s on, 0.42 s off, from ALARM0
def haz_on(t): return t >= ALARM0 and int((t - ALARM0) / BLINK) % 2 == 0

SHOTS = [('setup', SETUP0), ('four', FOUR0), ('back', BACK0), ('rec', REC0), ('charge', CHARGE0), ('down', DOWN0), ('scale', SCALE0), ('note', NOTE0),
         ('step', STEP0), ('scan', SCAN0), ('shout', SHOUT0), ('phone', PHONE0), ('swing', SWING0), ('hit', HIT0), ('knee', KNEE0), ('shut', SHUT0),
         ('ghost2', GHOST2_0), ('dl', DL0), ('farm', FARM0), ('slam', SLAM0), ('hood', HOOD0), ('stand', STAND0), ('count', COUNT0), ('shadow', SHADOW0),
         ('big', BIG0), ('low', LOW0)]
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
