# Scene 2 (ep01 beats 17-27: the noodle shop) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
# Dialogue timings come from scene2/audio/lines2.json (TTS with long pauses tightened by prep_audio.py).
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S2 = E + 'scene2/'
G0 = E + 'gen/'; G = S2 + 'gen/'
AU = S2 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24

def wt(lid, word, nth=0):
    """clip-relative start of the nth word token starting with `word`."""
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return w[0] + w[1]
def end(lid): return L[lid] + dur(lid)

L = {}
# round 4: set up the jet lag before the food (16x-16z)
CARD0 = 0.0                                  # Logan drags his carry-on to the tiny stool + huge yawn, 第一天·晚上 card
L['016x'] = 0.85
SIYA0 = end('016x') + 0.15                   # Siyu: "你还好吗？"
L['016y1'] = SIYA0 + 0.15
JET0 = end('016y1') + 0.1                    # Logan, wrecked: "我……坐了十四个小时飞机……没睡觉……"
L['016y2'] = JET0 + 0.2
JET2 = L['016y2'] + wt('016y2', '没') - 0.15  # punch-in on "没睡觉"
WIDE0 = end('016y2') + 0.1                   # wide (empty table): Siyu: "倒时差。吃完就好了。" + 倒时差 card
L['016z'] = WIDE0 + 0.35
OWN0 = end('016z') + 0.3                     # owner walks out and sets the bowls down
SLAM = OWN0 + 0.22
L['017a'] = OWN0 + 0.45
SIYU0 = end('017a') + 0.1
L['017b'] = SIYU0 + 0.15
TIRED0 = L['017b'] + wt('017b', '吃') - 0.15  # she angles the phone at him: weak wave
FORK0 = end('017b') + 0.45
L['017b1'] = FORK0 + 0.2
# v4 (Dec 27): 17b1 is now "Ummm……老板，请吻……你有叉子吗？" (请问 said as 请吻) + the 请问 ✓ / 请吻 ✗ card, which pops on 吻 and stays up 2.6 s
CARD_KISS = L['017b1'] + wt('017b1', '吻') + 0.02
OFF0 = max(end('017b1') + 0.1, CARD_KISS + 2.6)
L['017b2'] = OFF0 + 0.15                     # v4: "吻？！不吻！叉子也没有！(slurp) 你怎么不要个奶瓶？"
VEIN = L['017b2'] + wt('017b2', '吻', 1) - 0.15                       # vein pops on "不吻！"
SLURP = L['017b2'] + wt('017b2', '没有') + 0.5                         # background customer slurps in the pause after "叉子也没有！"
REACT0 = L['017b2'] + wt('017b2', '你') - 0.04                         # cut to Logan's face for the baby-bottle half (owner off screen)
FIST0 = end('017b2') + 0.3                   # struggle montage
SCIS0 = FIST0 + 1.25
FLICK = SCIS0 + 0.9                         # noodle flicks off, chili oil hits his glasses
SCORE0 = SCIS0 + 1.6                        # Siyu's phone: 美国人 vs 筷子 0:1
SPOON0 = SCORE0 + 2.6                       # v2: hold the 0:3 score card long enough to read
DROP = SPOON0 + 0.5
THANK0 = SPOON0 + 1.05
L['017b3'] = THANK0 + 0.2
SINK0 = end('017b3') + 0.2
L['017c'] = SINK0 + 0.25
PLANT17 = end('017c') - 0.15                 # v3: "...睡觉……" -> cut: his face falls into the bowl (steam puff + broth splash)
SPL17 = PLANT17 + 0.25
SIYU6_0 = PLANT17 + 1.45                      # v5: Siyu: "守仁！" (her face)
L['017d1'] = SIYU6_0 + 0.12
FLICK2 = L['017d1'] + wt('017d1', '你') - 0.15      # 17d: "你醒醒！你记得我们只有三十天吗？" over the poke shot: he is still FACE-DOWN in the bowl
POKES = [L['017d1'] + wt('017d1', '醒', 0) - 0.03, L['017d1'] + wt('017d1', '醒', 1) - 0.03, L['017d1'] + wt('017d1', '三十天') - 0.03]
WIPE0 = end('017d1') + 0.08                         # jolts up right after the last poke: glasses off, wiping the fog off on his shirt
JOLT = WIPE0
L['017d2'] = WIPE0 + 0.25
L['018'] = end('017d2') + 0.12
NAP0 = L['018'] - 0.1
L['019'] = end('018') + 0.2
SIYU2_0 = L['019'] - 0.15
PHONE0 = L['019'] + wt('019', '铁拳') - 0.12
MAG0 = end('019') + 0.05
L['020'] = MAG0 + 0.25
L['021'] = end('020') + 0.2
NERD0 = L['021'] - 0.15
DEV0 = L['021'] + wt('021', '给') - 0.1      # puck plugged in, hologram rises
PULL0 = L['021'] + wt('021', '它', 1) - 0.1   # hologram scans the owner pulling noodles
L['021a'] = end('021') + 0.15
L['022'] = end('021a') + 0.2
NERD2_0 = L['022'] - 0.15
PLUCK = L['022'] + wt('022', 'plus') - 0.05  # Siyu plucks the chopsticks
L['023'] = L['022'] + speech_end('022') - 0.08   # overlaps the tail of "a little bit of-"
SIYU3_0 = L['023'] - 0.12
L['024'] = end('023') + 0.15
EMPTY0 = L['024'] - 0.15
FLARE0 = L['024'] + wt('024', '未来') + 0.25   # hologram flares gold
PLAY0 = FLARE0 + 0.85                          # Siyu's pupils become play buttons
L['024a'] = PLAY0 + 0.35                       # v3: "哇……家人们一定会喜欢的！这个要上热搜！" (egg cut removed)
L['025'] = end('024a') + 0.2
SIYU4_0 = L['025'] - 0.12
L['026'] = end('025') + 0.15
GRIN0 = L['026'] - 0.12
DRAIN0 = L['026'] + wt('026', '我') - 0.12
L['026a'] = end('026') + 0.15
PANIC0 = L['026a'] - 0.1
L['026b'] = end('026a') + 0.15
SIYU5_0 = L['026b'] - 0.1
PLANT0 = L['026b'] + wt('026b', '他', 1) - 0.1
SPLASH = PLANT0 + 0.12
ASLEEP0 = end('026b') + 0.9
ROBOT0 = ASLEEP0 + 2.1
BEEP = ROBOT0 + 1.1
T_END = ROBOT0 + 2.7

SHOTS = [('yawn', CARD0), ('siya', SIYA0), ('jet', JET0), ('jet2', JET2), ('wide', WIDE0), ('owner', OWN0), ('siyu', SIYU0), ('tired', TIRED0), ('fork', FORK0), ('offend', OFF0), ('react', REACT0), ('fist', FIST0),
         ('scis', SCIS0), ('score', SCORE0), ('spoon', SPOON0), ('thank', THANK0), ('sink', SINK0), ('plant17', PLANT17), ('siyu6', SIYU6_0), ('flick2', FLICK2), ('wipe', WIPE0), ('nap', NAP0),
         ('siyu2', SIYU2_0), ('phone', PHONE0), ('mag', MAG0), ('nerd', NERD0), ('dev', DEV0), ('pull', PULL0), ('nerd2', NERD2_0),
         ('pluck', PLUCK), ('siyu3', SIYU3_0), ('empty', EMPTY0), ('flare', FLARE0), ('play', PLAY0), ('siyu4', SIYU4_0),
         ('grin', GRIN0), ('drain', DRAIN0), ('panic', PANIC0), ('siyu5', SIYU5_0), ('plant', PLANT0), ('asleep', ASLEEP0), ('robot', ROBOT0)]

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
